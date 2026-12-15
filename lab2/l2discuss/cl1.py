from PySide6.QtCore import QObject, Signal


class Tenge(QObject):
    mySignal = Signal(float)

    def __init__(self, rate):
        super().__init__()
        self.rate = rate

    def setValue(self, text):
        if text:
            self.mySignal.emit(float(text) / self.rate)
