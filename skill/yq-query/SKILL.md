---
name: yq-query
description: >
  Query YAML data files in this project using the yq CLI tool.
  Use when user asks to list, filter, or count entries from any YAML file
  (levels.yaml, problems.yaml, objects.yaml, etc.) by field values such as
  skillAge, branch, status, type, tags, or any other field.
  Triggers: list levels, filter levels, find levels, yq, YAML query, how many levels,
  which levels, levels in branch, levels for age, developed levels, status filter.
---

# yq Query Skill — Project YAML Files

Use `yq` (installed globally) to query YAML files under `data/yamlFiles/`.

## YAML File Locations

```
data/yamlFiles/levels.yaml    — level definitions (primary)
data/yamlFiles/problems.yaml  — problem definitions
data/yamlFiles/objects.yaml   — object definitions
data/yamlFiles/assets.yaml    — asset definitions
data/yamlFiles/configs.yaml   — config definitions
data/yamlFiles/lists.yaml     — list definitions
data/yamlFiles/tables.yaml    — table definitions
data/yamlFiles/limits.yaml    — limit definitions
data/yamlFiles/extensions.yaml — extension definitions
```

All files are **arrays of objects** at root level (`- id: ...`).

## levels.yaml Schema (key fields)

| Field      | Type   | Example values                                       |
|------------|--------|------------------------------------------------------|
| `id`       | string | `"calculateReachTime1"`                              |
| `status`   | string | `"developed"`, `"designed"`, `"configured"`, `"created"`, `"planned"`, `"explained"`, `"considered"`, `"deferred"`, `"postponed"`, `"blocked"`, `"devTested"`, `"devTestFailed"`, `"deviceTested"`, `"deviceTestFailed"`, `"duplicated"`, `"superseded"` |
| `skillAge` | int    | `2`–`10`                                             |
| `branch`   | string | `"Time"`, `"Arithmetic"`, `"Numbers"`, `"Algebra"`, `"Geometry"`, `"Measurements"`, `"Money"`, `"Data Handling"`, `"Objects"`, `"Memory"` |
| `sequence` | int    | ordering within branch+age                           |
| `type`     | string | `"match"`, `"sort"`, `"fill"`, `"dataHandling"`, …  |
| `title`    | string | human-readable title                                 |
| `tags`     | string | pipe-separated tags e.g. `"match\|master\|v1"`       |

## Core yq Patterns

### List IDs filtered by multiple fields
```bash
yq '.[] | select(.skillAge == 9 and .branch == "Time" and .status == "developed") | .id' data/yamlFiles/levels.yaml
```

### List IDs + titles
```bash
yq '.[] | select(.skillAge == 9 and .branch == "Time") | [.id, .title] | join(" — ")' data/yamlFiles/levels.yaml
```

### Count matching entries
```bash
yq '[.[] | select(.skillAge == 9 and .branch == "Time" and .status == "developed")] | length' data/yamlFiles/levels.yaml
```

### List all unique values for a field
```bash
yq '.[].branch' data/yamlFiles/levels.yaml | sort -u
yq '.[].status' data/yamlFiles/levels.yaml | sort -u
yq '.[].skillAge' data/yamlFiles/levels.yaml | sort -un
```

### Filter by status (single)
```bash
yq '.[] | select(.status == "developed") | .id' data/yamlFiles/levels.yaml
```

### Filter by multiple statuses (OR)
```bash
yq '.[] | select(.status == "developed" or .status == "deviceTested") | .id' data/yamlFiles/levels.yaml
```

### Output as plain list (strip quotes)
```bash
yq -r '.[] | select(.skillAge == 9 and .branch == "Time" and .status == "developed") | .id' data/yamlFiles/levels.yaml
```

### Show full entry
```bash
yq '.[] | select(.id == "calculateReachTime1")' data/yamlFiles/levels.yaml
```

### Count levels per branch for a given age
```bash
yq '[.[] | select(.skillAge == 9)] | group_by(.branch) | .[] | [.[0].branch, length] | join(": ")' data/yamlFiles/levels.yaml
```

## Rules

1. **Always run from the workspace root** (`/home/kpk/dev/gd-math-config`) so relative paths work.
2. **Field names are camelCase** — `skillAge` not `age`, `skillAge` not `skill_age`.
3. **Branch values are Title Case** — `"Time"` not `"time"`, `"Data Handling"` not `"data handling"`.
4. **Status values are camelCase** — `"developed"` not `"Developed"`.
5. **Use `-r` flag** to strip surrounding quotes from string output when piping to other tools.
6. **Numeric comparisons use `==`** with no quotes — `.skillAge == 9` not `.skillAge == "9"`.

## Quick Reference Template

When user asks: *"list [status] levels in [branch] for age [N]"*

```bash
yq '.[] | select(.skillAge == N and .branch == "Branch" and .status == "status") | .id' data/yamlFiles/levels.yaml
```
