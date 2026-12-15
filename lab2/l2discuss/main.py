from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QLineEdit, QFormLayout
import sys

import cl1
import cl2
import cl3


class Data:
    def __init__(self):
        # Курсы привязаны к доллару
        self.myData = {"tenge": 470.0, "som": 87.45, "yuan": 6.68}

    def getData(self):
        return self.myData


class Some(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЛР2")
        self.rates = Data().getData()

        self.tengeEdit = QLineEdit()
        self.somEdit = QLineEdit()
        self.yuanEdit = QLineEdit()

        form = QFormLayout()
        form.addRow("Тенге", self.tengeEdit)
        form.addRow("Сом", self.somEdit)
        form.addRow("Юань", self.yuanEdit)
        central = QWidget()
        central.setLayout(form)
        self.setCentralWidget(central)

        self.tenge = cl1.Tenge(self.rates["tenge"])
        self.som = cl2.Som(self.rates["som"])
        self.yuan = cl3.Yuan(self.rates["yuan"])

        self.tengeEdit.textEdited.connect(self.tenge.setValue)
        self.somEdit.textEdited.connect(self.som.setValue)
        self.yuanEdit.textEdited.connect(self.yuan.setValue)

        self.tenge.mySignal.connect(self.fromTenge)
        self.som.mySignal.connect(self.fromSom)
        self.yuan.mySignal.connect(self.fromYuan)

    def fromTenge(self, usd):
        self.somEdit.setText(f"{usd * self.rates['som']:.2f}")
        self.yuanEdit.setText(f"{usd * self.rates['yuan']:.2f}")

    def fromSom(self, usd):
        self.tengeEdit.setText(f"{usd * self.rates['tenge']:.2f}")
        self.yuanEdit.setText(f"{usd * self.rates['yuan']:.2f}")

    def fromYuan(self, usd):
        self.tengeEdit.setText(f"{usd * self.rates['tenge']:.2f}")
        self.somEdit.setText(f"{usd * self.rates['som']:.2f}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Some()
    window.show()
    app.exec()
