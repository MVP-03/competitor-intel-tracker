# competitor-intel-tracker

Saves point-in-time JSON snapshots of competitor pricing and feature data, diffs consecutive snapshots, and surfaces changes. Helps GTM and pricing teams catch competitor moves before they show up in lost deals.

## Usage

```bash
pytest tests/
python -c "from src.tracker import load_competitors; print(load_competitors('data/competitors.json'))"
```

## Workflow

1. After manually reviewing a competitor's pricing page, record what you see as a Python dict
2. Call `save_snapshot(snapshots_dir, slug, data)` — writes a dated JSON file to `data/snapshots/`
3. Call `compare_latest_two(snapshots_dir, slug)` — returns a list of changed fields between the two most recent snapshots
4. Call `price_change_summary(competitors, snapshots_dir)` — cross-competitor report of any pricing field changes

## Example

```python
from src.tracker import save_snapshot, compare_latest_two

save_snapshot('data/snapshots', 'apollo', {
    'basic_price_per_seat': 49,
    'professional_price_per_seat': 99,
    'free_credits_per_month': 50,
}, snapshot_date='2026-06-01')

# Six weeks later after Apollo raised prices:
save_snapshot('data/snapshots', 'apollo', {
    'basic_price_per_seat': 59,
    'professional_price_per_seat': 119,
    'free_credits_per_month': 50,
}, snapshot_date='2026-07-15')

print(compare_latest_two('data/snapshots', 'apollo'))
# [{'field': 'basic_price_per_seat', 'old': 49, 'new': 59},
#  {'field': 'professional_price_per_seat', 'old': 99, 'new': 119}]
```

## Motivation

We were learning about competitor pricing changes from lost deal notes, which means we found out 6–8 weeks late. This gives us a structured audit trail so pricing discussions in QBRs are based on actual observed data rather than sales team memory.
