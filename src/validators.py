from typing import Dict, List

REQUIRED_SIGNAL_KEYS = ('pricing_change', 'product_update', 'funding_event',
                        'hiring_spike', 'review_sentiment')


def validate_competitor(comp: Dict) -> List[str]:
    errors = []
    if not comp.get('name'):
        errors.append('name is required')
    if not comp.get('slug'):
        errors.append('slug is required')
    signals = comp.get('signals', {})
    for key in REQUIRED_SIGNAL_KEYS:
        val = signals.get(key, 0)
        if not (0.0 <= float(val) <= 1.0):
            errors.append(f'signal {key} must be in [0, 1]')
    return errors
