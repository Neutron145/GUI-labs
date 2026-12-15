from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QPainter
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
import sys


class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЛР1")
        self.setFixedSize(400, 300)
        self.shape = None
        self.labelFlag = True

        self.label = QLabel("Надпись")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.button1 = QPushButton("Смена надписи")
        self.button2 = QPushButton("Смена фона")
        self.button1.clicked.connect(self.change_text)
        self.button2.clicked.connect(self.change_shape)

        buttons = QHBoxLayout()
        buttons.addWidget(self.button1)
        buttons.addWidget(self.button2)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(80, 80, 80, 80)
        layout.addWidget(self.label)
        layout.addLayout(buttons)

    def change_text(self):
        if self.labelFlag:
            self.label.setText("Новая надпись")
            self.labelFlag = False
        else:
            self.label.setText("Старая надпись")
            self.labelFlag = True

    def change_shape(self):
        if self.shape is None:
            self.shape = QPixmap("resources/shape.png")
            self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
            self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        else:
            self.shape = None
            self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, False)
            self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground, False)
            self.setWindowFlags(Qt.WindowType.Window)
        self.show()

    def paintEvent(self, event):
        if self.shape:
            QPainter(self).drawPixmap(0, 0, self.shape)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    app.exec()
