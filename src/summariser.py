from typing import List, Dict
from .scorer import rank_competitors


def change_summary_text(changes: List[Dict]) -> str:
    if not changes:
        return 'No changes detected.'
    lines = []
    for c in changes:
        old = c.get('old', '—')
        new = c.get('new', '—')
        lines.append(f"  {c['field']}: {old} → {new}")
    return '\n'.join(lines)


def competitor_report(competitors_config: List[Dict], snapshots_dir: str) -> str:
    ranked = rank_competitors(competitors_config)
    lines  = ['Competitor Threat Report', '=' * 40]
    for comp in ranked:
        lines.append(
            f"{comp['name']:<20} score={comp['threat_score']:>5.1f}  "
            f"[{comp['threat_category'].upper()}]"
        )
    return '\n'.join(lines)
