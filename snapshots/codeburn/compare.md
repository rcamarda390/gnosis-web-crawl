# Compare

Side-by-side model comparison across performance and efficiency metrics.

![codeburn compare output](https://codeburn.app/compare-screenshot.png)

## Usage

```
codeburn compare                 # interactive model picker (default: all)
codeburn compare -p week         # last 7 days
codeburn compare -p today        # today only
codeburn compare --provider claude
```

Or press `c` in the dashboard. Arrow keys switch periods, `b` to return.

## Performance Metrics

| Metric | What it measures |
| --- | --- |
| One-shot rate | Edits that succeed without retries |
| Retry rate | Average retries per edit turn |
| Self-correction | Turns where the model corrected its own mistake |

## Efficiency Metrics

| Metric | What it measures |
| --- | --- |
| Cost per call | Average cost per API call |
| Cost per edit | Average cost per edit turn |
| Output tokens/call | Average output tokens per call |
| Cache hit rate | Proportion of input from cache |

## Cohorts

The desktop Compare section has two modes: Classic and Cohorts. Cohorts compares models over an explicit set of observations. One observation is an edit turn whose calls all used one model. That model owns the turn, and only its own calls' cost counts. A turn that mixes models is set aside with its cost, and shown rather than dropped. A sample row opens the session it came from.

```
codeburn compare --format cohort-json --from 2026-09-01 --to 2026-09-30
codeburn compare --format cohort-json --category coding
```

`--category` keeps one task category, and `--project-id` (repeatable) keeps exact projects.

## Compare Periods

**Compare periods** in the desktop app puts two date ranges side by side and says what moved: a lead sentence, three tiles with their change, both ranges day by day, and the biggest movers. Totals, a normalized view and what is counted sit below. Every row opens the sessions behind it.

```
codeburn compare-periods --from-a 2026-08-01 --to-a 2026-08-31 \
  --from-b 2026-09-01 --to-b 2026-09-30
```

The result is B minus A: B is the period analyzed, A is the reference. It prints JSON.`--format sessions` with `--dimension project` or`model` and `--key` lists the sessions behind one row.

## Additional Comparisons

- Per-category one-shot rates
- Delegation rate
- Planning rate
- Average tools per turn
- Fast mode usage
