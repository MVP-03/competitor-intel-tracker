from typing import List, Dict


def format_diff(changes: List[Dict]) -> str:
    if not changes:
        return '(no changes)'
    lines = []
    for c in changes:
        lines.append(f"  ~ {c['field']:<20} {str(c.get('old', '')):<20} → {c.get('new', '')}")
    return '\n'.join(lines)


def format_price_change_alert(competitor: str, changes: List[Dict]) -> str:
    header = f'[PRICE ALERT] {competitor}'
    body   = format_diff(changes)
    return f'{header}\n{body}'


def format_ranked_list(ranked: List[Dict]) -> str:
    lines = ['Ranked Competitors by Threat Score', '=' * 40]
    for i, comp in enumerate(ranked, 1):
        lines.append(
            f'{i:>2}. {comp["name"]:<20} '
            f'score={comp.get("threat_score", 0):>5.1f}  '
            f'[{comp.get("threat_category", "").upper()}]'
        )
    return '\n'.join(lines)
