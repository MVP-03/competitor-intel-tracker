import pytest


@pytest.fixture
def sample_competitor():
    return {
        'name': 'CompetitorX', 'slug': 'competitor-x',
        'signals': {
            'pricing_change': 0.8, 'product_update': 0.6,
            'funding_event': 0.5,  'hiring_spike': 0.3,
            'review_sentiment': 0.4,
        }
    }


@pytest.fixture
def low_threat_competitor():
    return {
        'name': 'SmallPlayer', 'slug': 'small-player',
        'signals': {k: 0.0 for k in ('pricing_change','product_update','funding_event','hiring_spike','review_sentiment')}
    }
