import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from scorer import threat_score, categorise_threat, rank_competitors, alert_required

SIGNALS_HIGH = {'pricing_change': 1.0, 'product_update': 1.0, 'funding_event': 1.0, 'hiring_spike': 1.0, 'review_sentiment': 1.0}
SIGNALS_LOW  = {'pricing_change': 0.0, 'product_update': 0.0, 'funding_event': 0.0, 'hiring_spike': 0.0, 'review_sentiment': 0.0}


def test_threat_score_full():
    assert threat_score(SIGNALS_HIGH) == 100.0


def test_threat_score_zero():
    assert threat_score(SIGNALS_LOW) == 0.0


def test_categorise_high():
    assert categorise_threat(75.0) == 'high'


def test_categorise_medium():
    assert categorise_threat(50.0) == 'medium'


def test_categorise_low():
    assert categorise_threat(20.0) == 'low'


def test_rank_competitors_order():
    competitors = [
        {'name': 'A', 'slug': 'a', 'signals': SIGNALS_LOW},
        {'name': 'B', 'slug': 'b', 'signals': SIGNALS_HIGH},
    ]
    ranked = rank_competitors(competitors)
    assert ranked[0]['name'] == 'B'


def test_alert_required():
    comp = {'name': 'B', 'threat_score': 75.0}
    assert alert_required(comp) is True
    comp2 = {'name': 'A', 'threat_score': 30.0}
    assert alert_required(comp2) is False
