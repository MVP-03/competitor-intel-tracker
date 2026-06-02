import json
import os
from datetime import date


def load_competitors(path):
    with open(path) as f:
        return json.load(f)['competitors']


def snapshot_path(snapshots_dir, competitor_slug, snapshot_date):
    filename = f'{competitor_slug}_{snapshot_date}.json'
    return os.path.join(snapshots_dir, filename)


def save_snapshot(snapshots_dir, competitor_slug, data, snapshot_date=None):
    sd = snapshot_date or str(date.today())
    path = snapshot_path(snapshots_dir, competitor_slug, sd)
    os.makedirs(snapshots_dir, exist_ok=True)
    with open(path, 'w') as f:
        json.dump({'date': sd, 'data': data}, f, indent=2)
    return path


def load_snapshot(snapshots_dir, competitor_slug, snapshot_date):
    path = snapshot_path(snapshots_dir, competitor_slug, snapshot_date)
    if not os.path.exists(path):
        return None
    with open(path) as f:
        return json.load(f)


def list_snapshots(snapshots_dir, competitor_slug):
    if not os.path.exists(snapshots_dir):
        return []
    prefix = f'{competitor_slug}_'
    files = [f for f in os.listdir(snapshots_dir) if f.startswith(prefix) and f.endswith('.json')]
    return sorted(files)


def diff_snapshots(old_data, new_data):
    changes = []
    all_keys = set(old_data.keys()) | set(new_data.keys())
    for key in sorted(all_keys):
        old_val = old_data.get(key)
        new_val = new_data.get(key)
        if old_val != new_val:
            changes.append({'field': key, 'old': old_val, 'new': new_val})
    return changes


def compare_latest_two(snapshots_dir, competitor_slug):
    files = list_snapshots(snapshots_dir, competitor_slug)
    if len(files) < 2:
        return []

    def _load(fname):
        with open(os.path.join(snapshots_dir, fname)) as f:
            return json.load(f)

    older = _load(files[-2])
    newer = _load(files[-1])
    return diff_snapshots(older['data'], newer['data'])


def price_change_summary(competitors_config, snapshots_dir):
    summary = []
    for comp in competitors_config:
        slug = comp['slug']
        changes = compare_latest_two(snapshots_dir, slug)
        price_changes = [
            c for c in changes
            if 'price' in c['field'].lower() or 'plan' in c['field'].lower()
        ]
        if price_changes:
            summary.append({
                'competitor': comp['name'],
                'slug': slug,
                'price_changes': price_changes,
            })
    return summary
