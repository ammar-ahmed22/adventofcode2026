import pytest
from day2.day2 import compute_distance, point_distance, rearrange_for_max_distance


@pytest.mark.parametrize(
    "a, b, distance",
    [
        ("r", "r", 6),
        ("r", "o", 1),
        ("o", "r", 5)
    ]
)
def test_point_distance(a: str, b: str, distance: int):
    assert point_distance(a, b) == distance

@pytest.mark.parametrize(
    "instructions, distance",
    [
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35)
    ]
)
def test_compute_distance(instructions: str, distance: int):
    assert compute_distance(instructions) == distance

@pytest.mark.parametrize(
    "instructions, distance",
    [
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103)
    ]
)
def test_rearrange_for_max_distance(instructions: str, distance: int):
    assert rearrange_for_max_distance(instructions) == distance
