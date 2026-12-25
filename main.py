import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from game_screen import GameWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Coin Collector")
        self.setFixedSize(450, 350)
        self.game_window = None
        self.setup_ui()

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        central.setStyleSheet("background-color: white; color: black;")

        layout = QVBoxLayout(central)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        title = QLabel("Coin Collector")
        title.setFont(QFont("Arial", 22, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        rules = QLabel(
            "How to play:\n"
            "- Use Left and Right arrow keys to move\n"
            "- Yellow neon coin = +1 coin\n"
            "- Purple neon coin = -1 coin\n"
            "- Get 10 coins to win!"
        )
        rules.setFont(QFont("Arial", 11))
        rules.setStyleSheet("border: 2px solid black; padding: 10px; background-color: #f9f9f9;")
        layout.addWidget(rules)

        start_btn = QPushButton("Start Game")
        start_btn.setFont(QFont("Arial", 12, QFont.Bold))
        start_btn.setStyleSheet("""
            QPushButton {
                background-color: #e0e0e0;
                color: black;
                border: 2px solid black;
                border-radius: 0px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #cccccc;
            }
        """)
        start_btn.clicked.connect(self.open_game)
        layout.addWidget(start_btn)

    def open_game(self):
        self.game_window = GameWindow(main_menu=self)
        self.game_window.show()
        self.hide()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())