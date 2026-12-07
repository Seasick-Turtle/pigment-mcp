"""MCP-3. Fill PAIRS from the Sharma et al. CIEDE2000 test data table."""

import pytest

PAIRS: list[tuple[tuple[float, float, float], tuple[float, float, float], float]] = [
    # ((L1, a1, b1), (L2, a2, b2), expected_delta_e),
]


@pytest.mark.skip(reason="MCP-3")
@pytest.mark.parametrize("lab1,lab2,expected", PAIRS)
def test_ciede2000_reference_pairs(lab1, lab2, expected): ...


@pytest.mark.skip(reason="MCP-3")
def test_hex_to_lab_white_is_100_0_0(): ...


@pytest.mark.skip(reason="MCP-3")
def test_bad_hex_raises(): ...
