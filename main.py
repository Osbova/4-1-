import sys
import os
import sqlite3
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem
from PyQt6.QtCore import Qt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class CoffeeApp(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(os.path.join(BASE_DIR, "main.ui"), self)
        self.load_data()

    def load_data(self):
        connection = sqlite3.connect(os.path.join(BASE_DIR, "coffee.sqlite"))
        cursor = connection.cursor()
        cursor.execute(
            "SELECT id, sort_name, roast_degree, ground_or_beans, "
            "taste_description, price, package_volume FROM coffee ORDER BY id"
        )
        rows = cursor.fetchall()
        connection.close()

        headers = ["ID", "Сорт", "Степень обжарки", "Тип",
                   "Описание вкуса", "Цена, ₽", "Объём упаковки"]

        self.tableWidget.setColumnCount(len(headers))
        self.tableWidget.setHorizontalHeaderLabels(headers)
        self.tableWidget.setRowCount(len(rows))

        for row_idx, row in enumerate(rows):
            for col_idx, value in enumerate(row):
                item = QTableWidgetItem(str(value))
                item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
                self.tableWidget.setItem(row_idx, col_idx, item)

        self.tableWidget.resizeColumnsToContents()


def main():
    app = QApplication(sys.argv)
    window = CoffeeApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()