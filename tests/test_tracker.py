import json
import os
import pytest
import tempfile
from src.tracker import (
    diff_snapshots, save_snapshot, load_snapshot, list_snapshots,
    compare_latest_two, price_change_summary,
)


@pytest.fixture
def tmp_dir():
    with tempfile.TemporaryDirectory() as d:
        yield d


def test_diff_snapshots_detects_single_change():
    old = {'starter_price': 49, 'pro_price': 99}
    new = {'starter_price': 59, 'pro_price': 99}
    changes = diff_snapshots(old, new)
    assert len(changes) == 1
    assert changes[0]['field'] == 'starter_price'
    assert changes[0]['old'] == 49
    assert changes[0]['new'] == 59


def test_diff_snapshots_no_change():
    data = {'price': 49, 'plan': 'starter'}
    assert diff_snapshots(data, data) == []


def test_diff_snapshots_new_key_detected():
    old = {'price': 49}
    new = {'price': 49, 'free_tier': True}
    changes = diff_snapshots(old, new)
    assert any(c['field'] == 'free_tier' for c in changes)
    assert any(c['old'] is None for c in changes)


def test_diff_snapshots_removed_key_detected():
    old = {'price': 49, 'legacy_plan': True}
    new = {'price': 49}
    changes = diff_snapshots(old, new)
    assert any(c['field'] == 'legacy_plan' and c['new'] is None for c in changes)


def test_save_and_load_snapshot(tmp_dir):
    data = {'starter_price': 49, 'pro_price': 99}
    save_snapshot(tmp_dir, 'outreach', data, snapshot_date='2026-06-01')
    loaded = load_snapshot(tmp_dir, 'outreach', '2026-06-01')
    assert loaded['data'] == data
    assert loaded['date'] == '2026-06-01'


def test_load_snapshot_missing_returns_none(tmp_dir):
    result = load_snapshot(tmp_dir, 'outreach', '2020-01-01')
    assert result is None


def test_list_snapshots_sorted(tmp_dir):
    save_snapshot(tmp_dir, 'apollo', {'price': 49}, snapshot_date='2026-06-10')
    save_snapshot(tmp_dir, 'apollo', {'price': 49}, snapshot_date='2026-06-01')
    files = list_snapshots(tmp_dir, 'apollo')
    assert len(files) == 2
    assert files[0] < files[1]


def test_list_snapshots_empty_dir(tmp_dir):
    result = list_snapshots(tmp_dir, 'nonexistent')
    assert result == []


def test_compare_latest_two_no_snapshots(tmp_dir):
    result = compare_latest_two(tmp_dir, 'outreach')
    assert result == []


def test_compare_latest_two_one_snapshot(tmp_dir):
    save_snapshot(tmp_dir, 'outreach', {'price': 49}, snapshot_date='2026-06-01')
    result = compare_latest_two(tmp_dir, 'outreach')
    assert result == []


def test_compare_latest_two_detects_price_increase(tmp_dir):
    save_snapshot(tmp_dir, 'outreach', {'starter_price': 49}, snapshot_date='2026-06-01')
    save_snapshot(tmp_dir, 'outreach', {'starter_price': 59}, snapshot_date='2026-06-15')
    changes = compare_latest_two(tmp_dir, 'outreach')
    assert len(changes) == 1
    assert changes[0]['old'] == 49
    assert changes[0]['new'] == 59


def test_price_change_summary_filters_price_fields(tmp_dir):
    competitors = [{'name': 'Outreach', 'slug': 'outreach'}]
    save_snapshot(tmp_dir, 'outreach', {'starter_price': 49, 'seats': 5}, snapshot_date='2026-06-01')
    save_snapshot(tmp_dir, 'outreach', {'starter_price': 59, 'seats': 5}, snapshot_date='2026-06-15')
    result = price_change_summary(competitors, tmp_dir)
    assert len(result) == 1
    assert result[0]['competitor'] == 'Outreach'
    assert len(result[0]['price_changes']) == 1


def test_price_change_summary_no_price_change(tmp_dir):
    competitors = [{'name': 'Apollo', 'slug': 'apollo'}]
    save_snapshot(tmp_dir, 'apollo', {'free_credits': 50}, snapshot_date='2026-06-01')
    save_snapshot(tmp_dir, 'apollo', {'free_credits': 100}, snapshot_date='2026-06-15')
    result = price_change_summary(competitors, tmp_dir)
    assert result == []
