from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class FinalWindow(QMainWindow):
    def __init__(self, main_menu=None):
        super().__init__()
        self.main_menu = main_menu
        self.setWindowTitle("Result")
        self.setFixedSize(400, 260)

        central = QWidget()
        self.setCentralWidget(central)
        central.setStyleSheet("background-color: white; color: black;")

        layout = QVBoxLayout(central)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        win_label = QLabel("winner!")
        win_label.setFont(QFont("Arial", 28, QFont.Bold))
        win_label.setAlignment(Qt.AlignCenter)
        win_label.setStyleSheet("border: 2px solid black; padding: 15px; background-color: #FFFF00;")
        layout.addWidget(win_label)

        again_btn = QPushButton("Play Again")
        again_btn.setFont(QFont("Arial", 12, QFont.Bold))
        again_btn.setStyleSheet("""
            QPushButton {
                background-color: #e0e0e0;
                border: 2px solid black;
                border-radius: 0px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #cccccc;
            }
        """)
        again_btn.clicked.connect(self.back_to_start)
        layout.addWidget(again_btn)

    def back_to_start(self):
        if self.main_menu:
            self.main_menu.show()
        self.close()