# Google Ads performance improvement plan — GD Math

**Prepared:** November 26, 2026  
**Account:** GD Math  
**Purpose:** Improve qualified app installs and paid subscriptions while protecting spend and fixing measurement gaps.

## Executive recommendation

Prioritize measurement and conversion quality before making another budget increase. Demand Gen is generating substantial traffic, but the latest inspected reports show no attributed First Open conversions for it. The app campaigns also have an overlap warning, and Search-1 has had no delivery. Optimize toward **completed paid subscriptions and subscription value** once that event is correctly measured; until then, keep First Open, subscription-page opens, and purchases separate.

No target cost per paid subscriber, ROAS goal, or approved spend cap has been provided. Therefore this plan recommends no specific budget increase or reduction amount.

## Current account snapshot

- **Demand Gen:** Nov 1–26 Campaigns-table view: 309,477 impressions, 15,087 clicks, ₹28,738.81 cost, and 0 reported conversions. Derived CTR is about 4.87% and average CPC about ₹1.90.
- **Demand Gen on Nov 26:** latest inspected ad-row view showed 50,784 impressions, 1,283 clicks, ₹8,660.67 cost, and 0 conversions. Values varied slightly between UI summary and table while reporting refreshed.
- **Demand Gen budget:** increased from ₹2,500/day to ₹15,000/day on Nov 25. Its campaign-specific goal is now **GD Math – First Open**.
- **Other campaigns, Nov 1–25:** GDM AP1 cost ₹1,267.87; PurchaseTargeting ₹35; Search-1 ₹0. GDM AP1 and PurchaseTargeting were flagged for overlapping app-campaign traffic; GDM AP1 was also limited by budget.
- **Search-1:** no delivery in the inspected view. Examples of broad-match keywords included “online math,” “math worksheet,” “math tuition,” “Sudoku,” “CBSE math,” “fun math apps,” and “math app.”
- **Measurement:** account auto-tagging is on; Demand Gen links to Google Play; the imported First Open conversion action is Active and Primary. The goal change was made Nov 25, so reports ending Nov 24 do not test the new setup.
- **Billing:** Google Ads showed a “Balance exhausted” warning despite an available-funds figure. A ₹60,000 credit is restricted to Demand Gen and is marked to expire Nov 27, 2026. Billing and promotion views showed a small remaining-credit discrepancy; verify billing before relying on available funds.

These are snapshot figures, not a reconciled final November report. See `google-ads-november-2026-report.md` for date ranges and discrepancies.

## Recommended actions, in order

### 1. Make measurement trustworthy

1. Allow 48–72 hours after the Nov 25 goal change, then check Demand Gen by **conversion action** for `Downloads – First open` / First Open. Use a consistent date range and the same campaign/account filters in each view.
2. In GA4, inspect `first_open` by the **first-user/app-attribution campaign or source**, for dates after Nov 25. Do not treat a session-campaign event count as a user-level install cohort.
3. Verify that the Android app/Firebase project linked to Google Ads is the correct app and package, and that Play Install Referrer attribution is working. Auto-tagging and a Play Store destination are positive checks, but do not alone prove end-to-end attribution.
4. Implement and validate a distinct **completed purchase/paid subscription** event with value and currency. Keep it separate from `first_open` and `SubscriptionOpened` (which represents reaching/opening the subscription page, not payment).
5. Reconcile conversions and costs across Campaigns, Change History, Billing, and exports before comparing results. Use identical dates, account time zone, campaign scope, and conversion-action definition.

**Decision gate:** Do not scale based on clicks or First Opens alone. Once purchase measurement is validated, calculate paid-subscriber CPA and ROAS by campaign.

### 2. Control Demand Gen while attribution is unresolved

- Do not increase its ₹15,000/day budget further until campaign-attributed First Opens and downstream quality are verified.
- Keep spend within an owner-approved limit. Given the reported zero conversions and high Nov 26 spend, consider constraining further spend until measurement is checked; the appropriate cap requires the owner’s spend limit and target acquisition cost.
- Do not spend merely to consume the expiring promotional credit. Confirm the promotion’s terms, current remaining amount, expiry, and billing status; the red balance warning should be resolved or explained.
- Once tracking works, run a controlled creative test: vary the opening hook, product demonstration, audience/problem framing, and call to action. Use distinct creative concepts rather than small edits to the same video, and compare installs and paid outcomes—not CTR alone.
- If the primary goal is app-install acquisition, evaluate a dedicated **App campaign for installs** as a separate, measured test. Do not switch campaign type solely to fix reporting; Demand Gen can continue only if its install attribution and economics are acceptable.

### 3. Reduce app-campaign overlap and budget fragmentation

- Compare GDM AP1 and PurchaseTargeting on the same post-install outcomes: First Opens, paid subscriptions, subscriber value, and retention—not just their very low reported cost per conversion.
- Confirm each campaign’s conversion goal and bidding strategy. Give the campaigns genuinely distinct roles (for example, prospecting vs. a validated high-intent/remarketing segment) or test consolidation if they are targeting the same users and optimizing to the same event.
- Avoid splitting a small budget across near-duplicate app campaigns. Keep any restructure as a controlled experiment and preserve a comparison period.
- Use audience exclusions/remarketing only where the audience is large enough, consented, and appropriate; exclude existing subscribers from acquisition messaging where supported.

### 4. Repair Search-1 delivery and improve intent

- Check campaign/ad-group status, billing eligibility, bid strategy, location, ad assets, and final destination to determine why it has no impressions or spend.
- Review actual Search terms before adding keywords. Replace irrelevant broad matches with a smaller set of high-intent phrase/exact terms; add negatives for unrelated intent (for example, worksheet or tuition queries if those do not match the product’s offer).
- Keep only terms that describe the app and its value proposition. Evaluate qualified installs and paid outcomes before expanding broad match.

### 5. Improve creative and landing experience

- Make the ad immediately explain what the math app does, who it is for, and what a user can do after installing.
- Test short, mobile-first demonstrations with a clear opening, real app screens, readable captions, and one clear CTA. Include variants in relevant orientations/lengths for available placements.
- Ensure the Play Store listing continues the promise made in the ad: same audience, benefits, screenshots, and subscription/free-trial terms. Review store listing conversion rate separately from ad click-through rate.
- Check asset-level performance periodically; replace fatigued or low-performing concepts based on install and subscriber quality, not impressions alone.

## Weekly scorecard

Use one consistent reporting window and record these by campaign:

| Funnel stage | Metric | Interpretation |
|---|---|---|
| Delivery | Impressions, reach, frequency | Scale and repeated exposure |
| Engagement | Clicks, CTR, average CPC | Creative/traffic response; not proof of installs |
| Install | Attributed `first_open`, cost per First Open | Google Ads-attributed first launches |
| Activation | New users completing a meaningful first in-app action | Early product quality |
| Subscription intent | Unique users reaching subscription page (`SubscriptionOpened`) | Interest only; not a paid conversion |
| Revenue | Unique completed paid subscriptions, revenue, value/currency | Business outcome |
| Efficiency | Paid-subscriber CPA, ROAS, refund/cancel rate | Determines whether to scale |

Report both conversion counts and unique users where possible. Do not divide event counts from one report by conversion counts from another to infer a funnel rate.

## Decisions needed from the owner

Before changing budgets or setting bid targets, specify:

1. Maximum acceptable cost per paid subscriber (or target ROAS).
2. Maximum daily/monthly spend across all campaigns.
3. Whether the immediate priority is installs, trial starts, or completed paid subscriptions.
4. Whether the ₹15,000/day Demand Gen budget is an approved limit while the attribution check is pending.

## Bottom line

The fastest path to better performance is **reliable purchase measurement → campaign-level install/quality comparison → controlled creative and targeting tests → scale only when paid-subscriber economics meet the owner’s target**. At present, avoid further Demand Gen budget increases and do not optimize toward page opens as if they were paid subscriptions.
