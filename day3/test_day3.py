from typing import List
import pytest
from day3.day3 import count_grid_aligned_squares, count_rotated_squares
from helpers import Directory


def load_all_aligned_test_cases():
    squares_dir = Directory("./test_inputs/aligned_squares")
    cases = []
    for dir in squares_dir.dirs():
        squares = int(dir.path.name)
        for file in dir.files():
            grid = file.lines()
            cases.append((grid, squares))
    return cases

def build_aligned_squares_test_cases():
    cases = load_all_aligned_test_cases()
    for grid, squares in cases:
        yield (grid, squares)

@pytest.mark.parametrize(
    "grid, squares",
    build_aligned_squares_test_cases()
)
def test_count_grid_aligned_squares(grid: List[str], squares: int):
    assert count_grid_aligned_squares(grid) == squares


def load_all_rotated_test_cases():
    squares_dir = Directory("./test_inputs/rotated_squares")
    cases = []
    for dir in squares_dir.dirs():
        squares = int(dir.path.name)
        for file in dir.files():
            grid = file.lines()
            cases.append((grid, squares))
    return cases

def build_rotated_squares_test_cases():
    cases = load_all_rotated_test_cases()
    for grid, squares in cases:
        yield (grid, squares)

@pytest.mark.parametrize(
    "grid, squares",
    build_rotated_squares_test_cases()
)
def test_count_rotated_squares(grid: List[str], squares: int):
    assert count_rotated_squares(grid) == squares



