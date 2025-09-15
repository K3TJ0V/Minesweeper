import pytest
from minesweeper import dfs_uncover
import json


def setup_test_case(case, case_clicked_tile, case_game_map, case_result):
    try:
        with open("dfs_uncover_test_data.json", "r") as file:
            test_data = json.load(file)
            case_data = test_data.get(case)
            clicked_tile = case_data.get("clicked_tile").split()
            case_clicked_tile.clear()
            case_clicked_tile.extend(clicked_tile)
            for cords in case_data.get("numeric_tiles"):
                cords = cords.split()
                x = int(cords[0])
                y = int(cords[1])
                case_game_map[x][y] = Tile(False, "1")
                case_result[x][y].is_shown = True
            for cords in case_data.get("should_be_shown_empty"):
                cords = cords.split()
                x = int(cords[0])
                y = int(cords[1])
                case_result[x][y].is_shown = True
    except FileNotFoundError:
        print("file not found")


class Tile:
    def __init__(self, is_shown, content):
        self.is_shown = is_shown
        self.content = content
    def __eq__(self, other):
        if isinstance(other, Tile):
            return self.is_shown == other.is_shown
        else:
            return False
    def __repr__(self):
        return f"{repr(self.is_shown)}"


case1_clicked_tile = []
case1_game_map = [[Tile(False, '') for _ in range(5)] for _ in range(5)]
case1_result = [[Tile(False, '') for _ in range(5)] for _ in range(5)]
setup_test_case("case1", case1_clicked_tile, case1_game_map, case1_result)

case2_clicked_tile = []
case2_game_map = [[Tile(False, '') for _ in range(5)] for _ in range(5)]
case2_result = [[Tile(False, '') for _ in range(5)] for _ in range(5)]
setup_test_case("case2", case2_clicked_tile, case2_game_map, case2_result)

for item in case2_game_map:
    for line in item:
        print(line.is_shown, end=' ')
    print()


@pytest.mark.parametrize("clicked_tile, game_map, expected", [
    (case1_clicked_tile, case1_game_map, case1_result),
    (case2_clicked_tile, case2_game_map, case2_result)
])
def test_dfs_uncover_uncovers_correct_tiles(clicked_tile, game_map, expected):
    dfs_uncover(int(clicked_tile[0]), int(clicked_tile[1]), game_map)
    assert game_map == expected
