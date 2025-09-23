PRICE_CHANGE_THRESHOLD_PCT = 10.0

THREAT_SCORE_ALERTS = {
    'high':   70.0,
    'medium': 40.0,
}

DEFAULT_SIGNAL_WEIGHTS = {
    'pricing_change':   0.35,
    'product_update':   0.25,
    'funding_event':    0.20,
    'hiring_spike':     0.10,
    'review_sentiment': 0.10,
}

SNAPSHOT_RETENTION_DAYS = 90
