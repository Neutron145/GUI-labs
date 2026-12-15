import os
import sys
from PySide6.QtCore import QObject, QTimer
from PySide6.QtWidgets import QApplication
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuick import QQuickItem

SAVE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "backup.png")


class Interface(QObject):
    def __init__(self):
        super().__init__()
        self.canvas = None
        self.grab = None

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.save)
        self.timer.start(10000)

    def setCanvas(self, canvas):
        self.canvas = canvas

    def save(self):
        self.grab = self.canvas.grabToImage()
        self.grab.data().ready.connect(self.onGrabReady)

    def onGrabReady(self):
        self.grab.data().saveToFile(SAVE_PATH)


if __name__ == '__main__':

    # Создаем экземпляр приложения
    app = QApplication(sys.argv)

    interface = Interface()
    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty("_backend", interface)

    # Загружаем QML
    engine.load("mainWindow.qml")

    # Проверка успешной загрузки QML
    if not engine.rootObjects():
        print("Ошибка: Не удалось загрузить QML файл!")
        sys.exit(-1)

    root = engine.rootObjects()[0]
    interface.setCanvas(root.findChild(QQuickItem, "canvas"))

    sys.exit(app.exec())
