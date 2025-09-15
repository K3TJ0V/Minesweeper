import pytest
from minesweeper import count_bombs


class Tile:
    def __init__(self, content):
        self.content = content

    def __eq__(self, other):
        if not isinstance(other, Tile):
            return False
        return self.content == other.content
    def __repr__(self):
        return f"Tile({repr(self.content)})"


case_1 = [[Tile(''), Tile(''), Tile('')],
          [Tile(''), Tile('🧨'), Tile('')],
          [Tile(''), Tile(''), Tile('')]]
case_1_cords = [[1, 1]]


case_2 = [[Tile('🧨'), Tile(''), Tile(''), Tile(''), Tile('')],
          [Tile(''), Tile('🧨'), Tile('🧨'), Tile(''), Tile('')],
          [Tile(''), Tile('🧨'), Tile('🧨'), Tile(''), Tile('')],
          [Tile(''), Tile(''), Tile(''), Tile(''), Tile('')],
          [Tile(''), Tile('🧨'), Tile(''), Tile(''), Tile('🧨')]]
case_2_cords = [[0, 0], [1, 1], [1, 2], [2, 1], [2 ,2], [4, 1], [4, 4]]


case_3 = [[Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile('🧨'), Tile(''), Tile(''), Tile(''), Tile('🧨')],
          [Tile(''), Tile('🧨'), Tile(''), Tile(''), Tile(''), Tile('🧨'), Tile(''), Tile('🧨'), Tile(''), Tile('')],
          [Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile('')],
          [Tile(''), Tile(''), Tile(''), Tile('🧨'), Tile('🧨'), Tile('🧨'), Tile(''), Tile(''), Tile(''), Tile('🧨')],
          [Tile(''), Tile(''), Tile(''), Tile('🧨'), Tile('🧨'), Tile('🧨'), Tile(''), Tile(''), Tile(''), Tile('')],
          [Tile(''), Tile(''), Tile(''), Tile('🧨'), Tile('🧨'), Tile('🧨'), Tile(''), Tile(''), Tile(''), Tile('🧨')],
          [Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile('')],
          [Tile(''), Tile('🧨'), Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile(''), Tile('🧨')],
          [Tile(''), Tile(''), Tile(''), Tile('🧨'), Tile('🧨'), Tile(''), Tile('🧨'), Tile(''), Tile('🧨'), Tile('🧨')],
          [Tile('🧨'), Tile(''), Tile(''), Tile(''), Tile(''), Tile('🧨'), Tile(''), Tile(''), Tile(''), Tile('🧨')]]
case_3_cords = [[0, 5],[0, 9],[1, 1],[1, 5],[1, 7],[3, 3],[3, 4],[3, 5],[4, 3],[4, 4],[4, 5],[5, 3],[5, 4],[5, 5],[3 ,9],[5, 9],[7, 1],[7, 9],[8, 3],[8, 4],[8, 6],[8, 8],[8, 9],[9, 0],[9, 5],[9, 9]]


case_1_result = [[Tile('1'), Tile('1'), Tile('1')],
                 [Tile('1'), Tile('🧨'), Tile('1')],
                 [Tile('1'), Tile('1'), Tile('1')]]

case_2_result = [[Tile('🧨'), Tile('3'), Tile('2'), Tile('1'), Tile('')],
                 [Tile('3'), Tile('🧨'), Tile('🧨'), Tile('2'), Tile('')],
                 [Tile('2'), Tile('🧨'), Tile('🧨'), Tile('2'), Tile('')],
                 [Tile('2'), Tile('3'), Tile('3'), Tile('2'), Tile('1')],
                 [Tile('1'), Tile('🧨'), Tile('1'), Tile('1'), Tile('🧨')]]

case_3_result = [[Tile('1'), Tile('1'), Tile('1'), Tile(''), Tile('2'), Tile('🧨'), Tile('3'), Tile('1'), Tile('2'), Tile('🧨')],
                 [Tile('1'), Tile('🧨'), Tile('1'), Tile(''), Tile('2'), Tile('🧨'), Tile('3'), Tile('🧨'), Tile('2'), Tile('1')],
                 [Tile('1'), Tile('1'), Tile('2'), Tile('2'), Tile('4'), Tile('3'), Tile('3'), Tile('1'), Tile('2'), Tile('1')],
                 [Tile(''), Tile(''), Tile('2'), Tile('🧨'), Tile('🧨'), Tile('🧨'), Tile('2'), Tile(''), Tile('1'), Tile('🧨')],
                 [Tile(''), Tile(''), Tile('3'), Tile('🧨'), Tile('🧨'), Tile('🧨'), Tile('3'), Tile(''), Tile('2'), Tile('2')],
                 [Tile(''), Tile(''), Tile('2'), Tile('🧨'), Tile('🧨'), Tile('🧨'), Tile('2'), Tile(''), Tile('1'), Tile('🧨')],
                 [Tile('1'), Tile('1'), Tile('2'), Tile('2'), Tile('3'), Tile('2'), Tile('1'), Tile(''), Tile('2'), Tile('2')],
                 [Tile('1'), Tile('🧨'), Tile('2'), Tile('2'), Tile('2'), Tile('2'), Tile('1'), Tile('2'), Tile('3'), Tile('🧨')],
                 [Tile('2'), Tile('2'), Tile('2'), Tile('🧨'), Tile('🧨'), Tile('3'), Tile('🧨'), Tile('2'), Tile('🧨'), Tile('🧨')],
                 [Tile('🧨'), Tile('1'), Tile('1'), Tile('2'), Tile('3'), Tile('🧨'), Tile('2'), Tile('2'), Tile('3'), Tile('🧨')]]


@pytest.mark.parametrize("game_map, bomb_cords, expected",[
    (case_1, case_1_cords, case_1_result),
    (case_2, case_2_cords, case_2_result),
    (case_3, case_3_cords, case_3_result)
])
def test_count_bombs_sets_correct_numbers(game_map, bomb_cords, expected):
    count_bombs(game_map, bomb_cords)
    assert game_map == expected
