from helpers import File
from typing import List, Tuple
from itertools import combinations


def is_tree(grid: List[str], p: Tuple[int, int]) -> bool:
    i, j = p
    return grid[i][j] == "#"

def is_inbound(grid: List[str], p: Tuple[int, int]) -> bool:
    i, j = p
    if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]):
        return False
    return True

def check_aligned_square(grid: List[str], second_square: Tuple[int, int], dist: int) -> bool:
    # traverse down by dist and check for tree (safely)
    i, j = second_square
    # j stays the same, i moves down dist
    if i + dist < len(grid):
        if not is_tree(grid, (i + dist, j)):
            return False
        # go left and check for tree (safely)
        if j - dist >= 0:
            if not is_tree(grid, (i + dist, j - dist)):
                return False
            return True
    return False

def find_rotated_square_points(grid: List[str], a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[Tuple[int, int], Tuple[int, int], Tuple[int, int], Tuple[int, int]] | None:
    # as a rule, we always rotate 90deg clockwise
    # first we need to find the delta x and delta y between a and b
    ay, ax = a
    by, bx = b
    dx = bx - ax
    dy = by - ay
    # go opposite sign of dx in the y dir from b and dy in x dir
    # first check will be, b + (dy, -dx) (i.e. add -dx to y component, add dy to x component)
    # second check will be, a + (dy, -dx)?
    c = (by - dx, bx + dy)
    d = (ay - dx, ax + dy)
    if is_inbound(grid, c) and is_tree(grid, c) and is_inbound(grid, d) and is_tree(grid, d):
        return (a, b, c ,d)
    return None

def count_grid_aligned_squares(grid: List[str]) -> int:
    # Go over each square one by one
    # whenever we hit a tree, move right till we hit the next tree, keeping track of distance
    # when hitting the next tree, traverse a square as if it would make a square (i.e. if distance was 2, we move down 2 from there and check for tree, if tree, continue, if not return early False, move left 2 if tree, return True because that is a square, if not, return False)

    count = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if is_tree(grid, (i, j)):
                # tree
                # find next tree
                if j < len(grid[i]) - 1:
                    for k in range(j + 1, len(grid[i])):
                        # next = grid[i][k]
                        if is_tree(grid, (i, k)):
                            dist = k - j # idk
                            if check_aligned_square(grid, (i, k), dist):
                                count += 1
    return count

def count_rotated_squares(grid: List[str]) -> int:
    # No longer requiring squares to be grid aligned, count all squares regardless of rotation
    # Optimization from original above
    # Find all tree locations first and then traverse over pairs
    trees = []
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if is_tree(grid, (i, j)):
                trees.append((i, j))

    count = 0
    # iterate over every pair, O(k^2), where k is the number of trees (k <= m * n)
    for a, b in combinations(trees, 2):
        # traverse rotated trees starting and check,
        # combinations preserves relative order so b comes after a always
        result = find_rotated_square_points(grid, a, b)
        # check if a < points c and d that were found in the square traversal to avoid double counting
        if result and a < result[2] and a < result[3]:
            count += 1

    return count

def main():
    input = File("./input.txt")
    grid_aligned_squares = count_grid_aligned_squares(input.lines())
    rotated_squares = count_rotated_squares(input.lines())
    print(f"grid aligned squares: {grid_aligned_squares}")
    print(f"rotated squares: {rotated_squares}")

if __name__ == "__main__":
    main()
