from typing import List, Dict


SIGNAL_WEIGHTS = {
    'pricing_change':   0.35,
    'product_update':   0.25,
    'funding_event':    0.20,
    'hiring_spike':     0.10,
    'review_sentiment': 0.10,
}


def threat_score(signals: Dict[str, float]) -> float:
    total = 0.0
    for signal, weight in SIGNAL_WEIGHTS.items():
        total += signals.get(signal, 0.0) * weight
    return round(min(total * 100, 100), 1)


def categorise_threat(score: float) -> str:
    if score >= 70:
        return 'high'
    if score >= 40:
        return 'medium'
    return 'low'


def rank_competitors(competitors: List[Dict]) -> List[Dict]:
    scored = []
    for comp in competitors:
        signals = comp.get('signals', {})
        score = threat_score(signals)
        scored.append({
            **comp,
            'threat_score':    score,
            'threat_category': categorise_threat(score),
        })
    return sorted(scored, key=lambda x: x['threat_score'], reverse=True)


def alert_required(comp: Dict, score_threshold: float = 60.0) -> bool:
    return comp.get('threat_score', 0) >= score_threshold
