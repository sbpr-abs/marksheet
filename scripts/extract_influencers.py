#!/usr/bin/env python3
"""Extract influencer entities from marketing.yaml, grouped by Influencer Type tier.

Outputs a markdown document: marketing contents/influencers-by-tier.md
"""
from pathlib import Path
from collections import defaultdict

YAML = Path("/home/sbpr/dev/marketing/marketing contents/marketing.yaml")
OUT = Path("/home/sbpr/dev/marketing/marketing contents/influencers-by-tier.md")

TIER_ORDER = ["Nano", "Micro", "Mid", "Macro", "Mega"]
TIER_DESC = {
    "Nano": "Nano tier (< 5K followers)",
    "Micro": "Micro / Mini tier (5K - 50K followers)",
    "Mid": "Mid tier (50K - 200K followers)",
    "Macro": "Macro tier (200K - 1M followers)",
    "Mega": "Mega tier (> 1M followers)",
}


def extract_entities(lines, start_idx):
    """Parse entity blocks starting after 'Entities:' line until next top-level sheet."""
    entities = []
    current = None
    i = start_idx
    while i < len(lines):
        line = lines[i]
        # Stop at the next top-level sheet header (non-indented word ending with ':')
        if line and not line.startswith((" ", "\t", "-")) and line.rstrip().endswith(":") and ":" in line:
            # could be a sheet header like 'Test Sheet:'
            # but entity fields are indented; a top-level key ends the Entities block
            if not line.startswith("-"):
                break
        stripped = line.strip()
        if stripped.startswith("- ID:"):
            if current is not None:
                entities.append(current)
            current = {}
            # capture ID value
            val = stripped[len("- ID:"):].strip()
            current["ID"] = val
        elif current is not None and stripped and not stripped.startswith("- "):
            # key: value
            if ":" in stripped:
                k, _, v = stripped.partition(":")
                k = k.strip()
                v = v.strip()
                # skip duplicate/empty
                if k and k not in current:
                    current[k] = v
        i += 1
    if current is not None:
        entities.append(current)
    return entities


def fmt_followers(val):
    if not val:
        return ""
    try:
        n = int(str(val).replace(",", ""))
        if n >= 1_000_000:
            return f"{n/1_000_000:.2f}M"
        if n >= 1_000:
            return f"{n/1_000:.1f}K"
        return str(n)
    except (ValueError, TypeError):
        return str(val)


def main():
    lines = YAML.read_text().splitlines()
    # find Entities: line
    start = None
    for idx, ln in enumerate(lines):
        if ln.startswith("Entities:"):
            start = idx + 1
            break
    if start is None:
        raise SystemExit("Entities: section not found")

    entities = extract_entities(lines, start)

    # Keep only entities that have an Influencer Type
    by_tier = defaultdict(list)
    seen_handles = set()
    total = 0
    duplicates = 0
    for e in entities:
        tier = (e.get("Influencer Type") or "").strip()
        if not tier:
            continue
        tier = tier.capitalize()
        handle = (e.get("Handle") or "").strip()
        # dedupe by handle+platform within tier
        key = (handle.lower(), (e.get("Platform") or "").lower())
        if handle and key in seen_handles:
            duplicates += 1
            continue
        if handle:
            seen_handles.add(key)
        by_tier[tier].append(e)
        total += 1

    # Sort each tier by followers desc
    def follower_key(e):
        try:
            return int(str(e.get("MembershipCount/Follower Count", "0")).replace(",", ""))
        except ValueError:
            return 0

    for tier in by_tier:
        by_tier[tier].sort(key=follower_key, reverse=True)

    # Build markdown
    md = []
    md.append("# Influencers by Follower Tier")
    md.append("")
    md.append("Extracted from `marketing contents/marketing.yaml` (Entities sheet).")
    md.append("")
    md.append("## Summary")
    md.append("")
    md.append("| Tier | Follower range | Count |")
    md.append("|---|---|---|")
    for tier in TIER_ORDER:
        if tier in by_tier:
            md.append(f"| {tier} | {TIER_DESC[tier].split('(',1)[1].rstrip(')')} | {len(by_tier[tier])} |")
    md.append(f"| **Total** | | **{total}** |")
    md.append("")
    md.append(f"_Duplicate handles skipped within a tier: {duplicates}_")
    md.append("")

    for tier in TIER_ORDER:
        if tier not in by_tier:
            continue
        md.append(f"## {TIER_DESC[tier]}  ({len(by_tier[tier])} influencers)")
        md.append("")
        md.append("| # | Handle / Name | Platform | Followers | Niche / Genre | Geography | Email |")
        md.append("|---|---|---|---|---|---|---|")
        for i, e in enumerate(by_tier[tier], 1):
            handle = e.get("Handle", "") or e.get("Name", "") or ""
            platform = e.get("Platform", "")
            followers = fmt_followers(e.get("MembershipCount/Follower Count", ""))
            genre = e.get("Genere", "") or e.get("Genre", "") or e.get("Category", "") or ""
            geo = e.get("Geography", "") or e.get("Location", "") or ""
            email = e.get("Email", "") or ""
            # escape pipes
            def esc(s):
                return str(s).replace("|", "\\|").replace("\n", " ")
            md.append(f"| {i} | {esc(handle)} | {esc(platform)} | {esc(followers)} | {esc(genre)} | {esc(geo)} | {esc(email)} |")
        md.append("")

    OUT.write_text("\n".join(md))
    print(f"Wrote {OUT}")
    for tier in TIER_ORDER:
        if tier in by_tier:
            print(f"  {tier}: {len(by_tier[tier])}")
    print(f"  Total: {total} (duplicates skipped: {duplicates})")


if __name__ == "__main__":
    main()
