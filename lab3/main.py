from PySide6.QtSql import QSqlDatabase, QSqlQuery, QSqlQueryModel
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QPushButton, QComboBox, QTabWidget,
                               QTableView, QGridLayout, QVBoxLayout, QFileDialog, QInputDialog)
import sys

QUERY1 = "SELECT name FROM sqlite_master"

QUERY2 = """
SELECT s.name, o.inclination, o.period, o.apogee, o.perigee
FROM satellites s JOIN orbits o ON o.norad_id = s.norad_id
ORDER BY o.perigee
"""

QUERY3 = """
SELECT s.name, COUNT(t.id) AS transmitters
FROM satellites s LEFT JOIN transmitters t ON t.norad_id = s.norad_id
GROUP BY s.norad_id
ORDER BY transmitters DESC
"""

COLUMNS = ["type", "name", "tbl_name", "rootpage", "sql"]


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЛР3")
        self.resize(900, 600)
        self.db = None

        menu = self.menuBar().addMenu("Menu")
        menu.addAction("Set connection", self.setConnection)
        menu.addAction("Close connection", self.closeConnection)
        self.queryAction = menu.addAction("Query...", self.customQuery)

        self.bt1 = QPushButton("SELECT Column")
        self.bt2 = QPushButton("Query2")
        self.bt3 = QPushButton("Query3")
        self.combo = QComboBox()
        self.bt1.clicked.connect(lambda: self.showQuery(1, QUERY1))
        self.bt2.clicked.connect(lambda: self.showQuery(3, QUERY2))
        self.bt3.clicked.connect(lambda: self.showQuery(4, QUERY3))
        self.combo.textActivated.connect(lambda column: self.showQuery(2, f"SELECT {column} FROM sqlite_master"))

        self.tabs = QTabWidget()
        self.models = []
        for name in ["Tab1", "Tab2", "Tab3", "Tab4", "Tab5", "Query"]:
            model = QSqlQueryModel()
            view = QTableView()
            view.setModel(model)
            self.models.append(model)
            self.tabs.addTab(view, name)

        buttons = QGridLayout()
        buttons.addWidget(self.bt1, 0, 0)
        buttons.addWidget(self.combo, 0, 1)
        buttons.addWidget(self.bt2, 1, 0)
        buttons.addWidget(self.bt3, 1, 1)

        layout = QVBoxLayout()
        layout.addLayout(buttons)
        layout.addWidget(self.tabs)
        central = QWidget()
        central.setLayout(layout)
        self.setCentralWidget(central)

        self.setControlsEnabled(False)

    def setControlsEnabled(self, enabled):
        for widget in [self.bt1, self.bt2, self.bt3, self.combo, self.queryAction]:
            widget.setEnabled(enabled)

    def showQuery(self, index, query):
        self.models[index].setQuery(query)
        self.tabs.setCurrentIndex(index)
        self.statusBar().showMessage(self.models[index].lastError().text())

    def setConnection(self):
        path, _ = QFileDialog.getOpenFileName(self, "Выбор БД", "", "SQLite (*.db *.sqlite *.sqlite3);;Все файлы (*)")
        if not path:
            return
        self.closeConnection()
        self.db = QSqlDatabase.addDatabase("QSQLITE")
        self.db.setDatabaseName(path)
        self.db.open()
        self.combo.addItems(COLUMNS)
        self.setControlsEnabled(True)
        self.showQuery(0, "SELECT * FROM sqlite_master")

    def closeConnection(self):
        if self.db is None:
            return
        for model in self.models:
            model.setQuery(QSqlQuery())
        self.combo.clear()
        self.setControlsEnabled(False)
        self.statusBar().clearMessage()
        name = self.db.connectionName()
        self.db.close()
        self.db = None
        QSqlDatabase.removeDatabase(name)

    def customQuery(self):
        query, ok = QInputDialog.getMultiLineText(self, "Запрос", "SQL:")
        if ok and query:
            self.showQuery(5, query)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    app.exec()
