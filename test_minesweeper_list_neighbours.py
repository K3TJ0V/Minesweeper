from minesweeper import list_neighbours
import pytest

# 3x3 matrix
# target: i = 0, j = 0
expected_neighbours_1 = [[0, 1], [1, 0], [1, 1]]
# target: i = 1, j = 1
expected_neighbours_2 = [[0, 0], [0, 1], [0, 2], [1, 0], [1, 2], [2, 0], [2, 1], [2, 2]]

# 5x5 matrix
# target: i = 0, j = 2
expected_neighbours_3 = [[0, 1], [0, 3], [1, 1], [1, 2], [1, 3]]
# target: i = 3, j = 4
expected_neighbours_4 = [[2, 3], [2, 4], [3, 3], [4, 3], [4, 4]]


@pytest.mark.parametrize("i, j, rows, expected", [
    (0, 0, 3, expected_neighbours_1),
    (1, 1, 3, expected_neighbours_2),
    (0, 2, 5, expected_neighbours_3),
    (3, 4, 5, expected_neighbours_4)
])
def test_list_neighbours(i, j, rows, expected):
    assert list_neighbours(i, j, rows) == expected