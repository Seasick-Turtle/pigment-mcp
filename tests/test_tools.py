import pytest


@pytest.fixture
def conn(tmp_path):
    """TODO(MCP-11): db.connect(tmp_path / 'test.db') seeded from data/seed_paints.csv"""
    pytest.skip("MCP-11")


def test_closest_to_own_hex_is_itself(conn): ...
def test_get_unknown_paint_error_is_actionable(conn): ...
def test_remove_below_zero_rejected(conn): ...
