import random
from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt, QTimer, QRect
from PyQt5.QtGui import QPainter, QColor, QFont, QPen, QBrush
from final_win import FinalWindow


class Coin:
    def __init__(self, x, y, coin_type, speed):
        self.x = x
        self.y = y
        self.type = coin_type
        self.speed = speed
        self.size = 26

    def move(self):
        self.y += self.speed

    def rect(self):
        return QRect(self.x, self.y, self.size, self.size)


class GameArea(QWidget):
    def __init__(self, parent_window):
        super().__init__()
        self.parent_window = parent_window
        self.setFixedSize(460, 360)
        self.setFocusPolicy(Qt.StrongFocus)

        self.player_x = 200
        self.player_y = 320
        self.player_w = 60
        self.player_h = 20
        self.player_speed = 8

        self.coins = []
        self.keys = set()

    def keyPressEvent(self, event):
        self.keys.add(event.key())

    def keyReleaseEvent(self, event):
        self.keys.discard(event.key())

    def update_game(self):
        if Qt.Key_Left in self.keys:
            self.player_x = max(0, self.player_x - self.player_speed)
        if Qt.Key_Right in self.keys:
            self.player_x = min(self.width() - self.player_w, self.player_x + self.player_speed)

        player_rect = QRect(self.player_x, self.player_y, self.player_w, self.player_h)

        for coin in self.coins[:]:
            coin.move()
            if coin.rect().intersects(player_rect):
                self.parent_window.collect_coin(coin.type)
                self.coins.remove(coin)
            elif coin.y > self.height():
                self.coins.remove(coin)

        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)

        painter.fillRect(self.rect(), QColor("white"))
        painter.setPen(QPen(QColor("black"), 2))
        painter.drawRect(0, 0, self.width() - 1, self.height() - 1)

        painter.setBrush(QBrush(QColor("black")))
        painter.drawRect(self.player_x, self.player_y, self.player_w, self.player_h)

        for coin in self.coins:
            if coin.type == "yellow":
                painter.setBrush(QBrush(QColor("#FFFF00")))
            else:
                painter.setBrush(QBrush(QColor("#BF00FF")))

            painter.setPen(QPen(QColor("black"), 2))
            painter.drawEllipse(coin.x, coin.y, coin.size, coin.size)


class GameWindow(QMainWindow):
    def __init__(self, main_menu=None):
        super().__init__()
        self.main_menu = main_menu
        self.coins_count = 0
        self.win_window = None

        self.setWindowTitle("Coin Collector - Play")
        self.setFixedSize(500, 470)
        self.setup_ui()

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        central.setStyleSheet("background-color: white; color: black;")

        layout = QVBoxLayout(central)
        layout.setContentsMargins(20, 15, 20, 15)
        layout.setSpacing(10)

        top_bar = QHBoxLayout()

        self.counter_label = QLabel("Coins: 0")
        self.counter_label.setFont(QFont("Arial", 14, QFont.Bold))
        self.counter_label.setStyleSheet("border: 2px solid black; padding: 6px; background-color: #f9f9f9;")

        back_btn = QPushButton("Back")
        back_btn.setFont(QFont("Arial", 10, QFont.Bold))
        back_btn.setFocusPolicy(Qt.NoFocus)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #e0e0e0;
                border: 2px solid black;
                border-radius: 0px;
                padding: 6px 12px;
            }
        """)
        back_btn.clicked.connect(self.go_back)

        top_bar.addWidget(self.counter_label)
        top_bar.addStretch()
        top_bar.addWidget(back_btn)
        layout.addLayout(top_bar)

        self.game_area = GameArea(self)
        layout.addWidget(self.game_area, alignment=Qt.AlignCenter)

        self.loop_timer = QTimer(self)
        self.loop_timer.timeout.connect(self.game_area.update_game)
        self.loop_timer.start(16)

        self.spawn_timer = QTimer(self)
        self.spawn_timer.timeout.connect(self.spawn_coin)
        self.spawn_timer.start(650)

    def spawn_coin(self):
        x = random.randint(10, self.game_area.width() - 36)
        coin_type = random.choice(["yellow", "yellow", "purple"])
        speed = random.randint(4, 6)
        self.game_area.coins.append(Coin(x, -26, coin_type, speed))

    def collect_coin(self, coin_type):
        if coin_type == "yellow":
            self.coins_count += 1
        elif coin_type == "purple":
            self.coins_count -= 1

        self.counter_label.setText(f"Coins: {self.coins_count}")

        if self.coins_count >= 10:
            self.loop_timer.stop()
            self.spawn_timer.stop()
            self.win_window = FinalWindow(main_menu=self.main_menu)
            self.win_window.show()
            self.close()

    def go_back(self):
        self.loop_timer.stop()
        self.spawn_timer.stop()
        if self.main_menu:
            self.main_menu.show()
        self.close()