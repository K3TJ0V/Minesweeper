from PyQt5.QtWidgets import QMainWindow, QApplication, QWidget, QLabel, QHBoxLayout, QVBoxLayout, QPushButton, \
    QGridLayout
from PyQt5.QtCore import Qt, QEvent, QTimer
import sys
import random

colors = ['blue', 'red', 'yellow', 'green', 'purple', 'pink']
# (rows/columns, number of bombs)
modes = {
    'easy': (10, 15),
    'medium': (15, 35),
    'hard': (20, 70)
}
num_colors = {
    '1': 'rgb(11, 71, 143)',
    '2': 'rgb(50, 168, 62)',
    '3': 'rgb(99, 97, 3)',
    '4': 'rgb(112, 51, 212)',
    '5': 'rgb(212, 51, 212)',
    '6': 'rgb(212, 51, 59)',
    '7': 'rgb(71, 12, 15)',
    '8': 'rgb(0, 0, 0)'
}


def list_neighbours(i, j, rows):
    neighbours = []
    i_s = [i - 1, i, i + 1]
    j_s = [j - 1, j, j + 1]

    for i in range(0, 3):
        for j in range(0, 3):
            if i == 1 and j == 1:
                continue
            if 0 <= i_s[i] < rows and 0 <= j_s[j] < rows:
                neighbours.append([i_s[i], j_s[j]])

    return neighbours


def count_bombs(game_map, bombs_cords):
    length = len(game_map)
    for cords in bombs_cords:
        neighbours = list_neighbours(cords[0], cords[1], length)
        for [i_n, j_n] in neighbours:
            if game_map[i_n][j_n].content != '🧨':
                if game_map[i_n][j_n].content == '':
                    game_map[i_n][j_n].content = '1'
                else:
                    game_map[i_n][j_n].content = str(int(game_map[i_n][j_n].content) + 1)


def populate_tiles(game_map, mode, bomb_cords, starter_tiles):
    bombs = 0
    rows_cols = modes.get(mode)[0]
    mode_bombs = modes.get(mode)[1]
    while bombs < mode_bombs:
        x = random.randint(0, rows_cols - 1)
        y = random.randint(0, rows_cols - 1)
        if [x, y] in bomb_cords or [x, y] in starter_tiles:
            continue
        else:
            game_map[x][y].content = '🧨'
            bombs += 1
            bomb_cords.append([x, y])


def create_game_map(mode, tile_size, main_window, grid):
    rows_cols = modes.get(mode)[0]
    number_of_bombs = modes.get(mode)[1]
    created_game_map = [[Tile(tile_size * i, tile_size * j, tile_size, rows_cols, number_of_bombs
                              , 'black', '', main_window, grid) for j in range(rows_cols)] for i in range(rows_cols)]
    return created_game_map


def dfs_uncover(x, y, game_map):
    if x < 0 or y < 0 or x >= len(game_map) or y >= len(game_map):
        return
    if game_map[x][y].content == '' and not game_map[x][y].is_shown:
        game_map[x][y].is_shown = True
        GridWidget.clicked_tiles += 1
        neighbours = list_neighbours(x, y, len(game_map))
        for item in neighbours:
            dfs_uncover(item[0], item[1], game_map)
    elif game_map[x][y].content.isnumeric() and not game_map[x][y].is_shown:
        game_map[x][y].is_shown = True
        GridWidget.clicked_tiles += 1
    else:
        return


class Tile(QLabel):
    def __init__(self, x, y, size, rows, number_of_bombs, color, content, main_window, grid):
        super().__init__()
        self.flagged = False
        self._is_shown = False
        self.main_window = main_window
        self._content = content
        self.setFixedSize(size, size)
        self.move(x, y)
        self.color = color
        self.rows = rows
        self.number_of_bombs = number_of_bombs
        self.grid = grid

        self.setStyleSheet(f"background-color: {self.color}; border: 2.5px solid white; font-size: 32px;")
        self.setAlignment(Qt.AlignCenter)

    @property
    def content(self):
        return self._content

    @content.setter
    def content(self, new_content):
        self._content = new_content
        if self.is_shown:
            self.setStyleSheet("color: red")
        if new_content != '🧨':
            self.setText(self._content)

    @property
    def is_shown(self):
        return self._is_shown

    @is_shown.setter
    def is_shown(self, new_val):
        if not self._is_shown:
            self._is_shown = new_val
            color = num_colors.get(self.content)
            self.setStyleSheet(f"color: {color}; background-color: white; border: 2.5px solid black; font-size: 32px;")
            self.setText(self._content)

    def mousePressEvent(self, ev):
        if ev.button() == 1:
            if not self.is_shown:
                self.setStyleSheet(f"background-color: white; border: 2.5px solid black; font-size: 32px;")
                self.is_shown = True
                GridWidget.clicked_tiles += 1
                if GridWidget.clicked_tiles == self.rows * self.rows - self.number_of_bombs:
                    self.main_window.ending_screen("ZWYCIĘSTWO", "green")
                if self.content == '🧨':
                    self.grid.show_bombs()
                    GridWidget.clicked_tiles = 2000
                    QTimer.singleShot(3000, lambda: self.main_window.ending_screen("PRZEGRANA", "red"))
        elif ev.button() == 2:
            if not self.flagged and not self.is_shown:
                self.setText("❓")
                self.flagged = True
            elif not self.is_shown:
                self.setText("")
                self.flagged = False


class GridWidget(QWidget):
    clicked_tiles = 0

    def __init__(self, bomb_cords, main_window, game_mode):
        super().__init__()
        self._first_click = True
        tile_size = 50
        self._bomb_cords = bomb_cords
        self.game_mode = game_mode
        self.game_map = create_game_map(self.game_mode, tile_size, main_window, self)

        rows_cols = len(self.game_map)
        self.setFixedSize(rows_cols * tile_size, rows_cols * tile_size)

        for i in range(0, rows_cols):
            for j in range(0, rows_cols):
                tile = self.game_map[i][j]
                tile.setParent(self)
                tile.installEventFilter(self)
                tile.show()

    @property
    def first_click(self):
        return self._first_click

    @first_click.setter
    def first_click(self, new_value):
        self._first_click = new_value

    @property
    def bomb_cords(self):
        return self._bomb_cords

    @bomb_cords.setter
    def bomb_cords(self, new_cords):
        self._bomb_cords.append(new_cords)

    def show_bombs(self):
        for [x, y] in self.bomb_cords:
            self.game_map[x][y].is_shown = True

    def eventFilter(self, obj, event):
        tile_x = obj.x() // 50
        tile_y = obj.y() // 50
        if event.type() == QEvent.MouseButtonPress and event.button() == Qt.LeftButton:
            if self._first_click:
                self._first_click = False
                neigbours = list_neighbours(tile_x, tile_y, len(self.game_map))
                neigbours.append([tile_x, tile_y])
                populate_tiles(self.game_map, self.game_mode, self.bomb_cords, neigbours)
                count_bombs(self.game_map, self.bomb_cords)
            if obj.content == '':
                dfs_uncover(tile_x, tile_y, self.game_map)
        return super().eventFilter(obj, event)


class MainWindow(QMainWindow):
    def __init__(self, app):
        super().__init__()
        self.app = app
        self.setGeometry(750, 250, 1000, 1000)
        self.game_mode = ''
        self.game_mode_choice()

    # noinspection PyUnresolvedReferences
    def game_mode_choice(self):
        self.setStyleSheet("""
                            QLabel#label{
                                font-size: 48px;
                                font-weight: bold;     
                                margin-bottom: 32px;            
                            }
                            QPushButton#easy{
                                color: #FFFFFF;
                                border: 2px solid black;
                                background-color: green;
                                padding: 32px;
                                border-radius: 16px;
                                font-size: 32px;
                                font-weight: bold;                            
                            }
                            QPushButton#easy::hover{
                                background-color: rgb(0, 200,0);
                            }
                            QPushButton#medium{
                                color: #FFFFFF;
                                border: 2px solid black;
                                background-color: rgb(214, 104, 0);
                                padding: 32px;
                                border-radius: 16px;
                                font-size: 32px;
                                font-weight: bold;                            
                            }
                            QPushButton#medium::hover{
                                background-color: rgb(255, 136, 0);
                            }
                            QPushButton#hard{
                                color: #FFFFFF;
                                border: 2px solid black;
                                background-color: rgb(194, 0, 0);
                                padding: 32px;
                                border-radius: 16px;
                                font-size: 32px;
                                font-weight: bold;                            
                            }
                            QPushButton#hard::hover{
                                background-color: rgb(230, 0, 0);
                            }
        """)
        easy = QPushButton("Łatwy")
        easy.clicked.connect(self.handle_easy_mode)
        easy.setObjectName("easy")
        medium = QPushButton("Średni")
        medium.clicked.connect(self.handle_medium_mode)
        medium.setObjectName("medium")
        hard = QPushButton("Trudny")
        hard.clicked.connect(self.handle_hard_mode)
        hard.setObjectName("hard")

        text = QHBoxLayout()
        text.setAlignment(Qt.AlignCenter)
        label = QLabel("Wybierz tryb gry:")
        label.setObjectName("label")
        text.addWidget(label)

        buttons = QHBoxLayout()
        buttons.setAlignment(Qt.AlignCenter)
        buttons.addWidget(easy)
        buttons.addWidget(medium)
        buttons.addWidget(hard)

        vbox = QVBoxLayout()
        vbox.setAlignment(Qt.AlignCenter)
        vbox.addLayout(text)
        vbox.addLayout(buttons)

        container = QWidget()
        container.setLayout(vbox)

        self.setCentralWidget(container)

    def handle_easy_mode(self):
        self.game_mode = 'easy'
        self.start_game('easy')

    def handle_medium_mode(self):
        self.game_mode = 'medium'
        self.start_game('medium')

    def handle_hard_mode(self):
        self.game_mode = 'hard'
        self.start_game('hard')

    # noinspection PyUnresolvedReferences
    def ending_screen(self, ending_message, ending_color):
        grid_layout = QGridLayout()
        mode_choice = QPushButton("Zmień tryb gry")
        mode_choice.setObjectName("mode")
        mode_choice.clicked.connect(self.game_mode_choice)
        mode_choice.setGeometry(0, 0, 250, 100)
        grid_layout.addWidget(mode_choice, 0, 0, alignment=Qt.AlignLeft | Qt.AlignTop)

        result = QLabel(ending_message)
        result.setAlignment(Qt.AlignCenter)
        result.setObjectName("result")
        info = QLabel("Czy chcesz grać dalej?")
        info.setObjectName('info')
        yes = QPushButton("TAK")
        yes.setObjectName('yes')
        yes.clicked.connect(self.handle_newgame)
        no = QPushButton("NIE")
        no.setObjectName('no')
        no.clicked.connect(self.handle_close)
        self.setStyleSheet("""
                            QLabel#result{
                                font-size: 48px;
                                font-weight: bold;
                                text-align: center;
                            }
                            QLabel#info{
                                font-size: 32px;
                                font-weight: bold;
                                color: black;
                            }
                            QPushButton#yes{
                                background-color: rgb(24, 181, 45);
                                color: #FFFFFF;
                                border: 2px solid black;
                                border-radius: 16px;
                                font-size: 32px;
                                font-weight: bold;
                                padding: 24px;
                            }
                            QPushButton#yes::hover{
                                background-color: rgb(0, 220,0);
                            }
                            QPushButton#no{
                                background-color: rgb(166, 20, 20);
                                color: #FFFFFF;
                                border: 2px solid black;
                                border-radius: 16px;
                                font-size: 32px;
                                font-weight: bold;
                                padding: 24px;
                            }
                            QPushButton#no::hover{
                                background-color: rgb(230, 0, 0);
                            }
                            QPushButton#mode{
                                border: 2px solid black; 
                                background-color: rgb(71, 54, 112);
                                color: white;
                                font-size: 28px;
                                font-weight: bold;
                                padding: 8px;
                                border-radius: 12px;
                            }
                            QPushButton#mode::hover{
                                background-color: rgb(125, 90, 209);
                            }    
                        """)
        result.setStyleSheet(f"color: {ending_color}")
        hbox = QHBoxLayout()
        hbox.setAlignment(Qt.AlignCenter)
        vbox = QVBoxLayout()
        vbox.setAlignment(Qt.AlignCenter)
        vbox.addWidget(result)
        vbox.addWidget(info)

        buttons_hbox = QHBoxLayout()
        buttons_hbox.addWidget(yes)
        buttons_hbox.addWidget(no)
        vbox.addLayout(buttons_hbox)
        hbox.addLayout(vbox)

        grid_layout.addLayout(hbox, 1, 1, alignment=Qt.AlignCenter)

        placeholder = QWidget()
        grid_layout.addWidget(placeholder, 2, 2)

        container = QWidget()
        container.setLayout(grid_layout)

        self.setCentralWidget(container)

    def handle_newgame(self):
        self.start_game(self.game_mode)

    def handle_close(self):
        sys.exit(self.app.exec_())

    def start_game(self, game_mode):
        grid = GridWidget([], self, game_mode)
        GridWidget.clicked_tiles = 0
        central_div = QWidget()

        hbox = QHBoxLayout()
        vbox = QVBoxLayout()
        vbox.addWidget(grid)
        hbox.addLayout(vbox)

        central_div.setLayout(hbox)

        self.setCentralWidget(central_div)


def main():
    app = QApplication(sys.argv)
    window = MainWindow(app)
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
