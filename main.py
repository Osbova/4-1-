import sys
import os
import sqlite3
from PyQt6 import uic
from PyQt6.QtWidgets import (QApplication, QMainWindow, QTableWidgetItem,
                             QMessageBox)
from PyQt6.QtCore import Qt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "coffee.sqlite")
UI_FILE = os.path.join(BASE_DIR, "main.ui")
FORM_UI_FILE = os.path.join(BASE_DIR, "addEditCoffeeForm.ui")


class CoffeeForm(QMainWindow):
    def __init__(self, parent=None, coffee_id=None):
        super().__init__(parent)
        uic.loadUi(FORM_UI_FILE, self)
        self.coffee_id = coffee_id

        self.buttonBox.accepted.connect(self.save)
        self.buttonBox.rejected.connect(self.close)

        if self.coffee_id is not None:
            self.setWindowTitle("Изменить кофе")
            self.load_coffee()
        else:
            self.setWindowTitle("Добавить кофе")

    def load_coffee(self):
        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()
        cursor.execute(
            "SELECT sort_name, roast_degree, ground_or_beans, "
            "taste_description, price, package_volume FROM coffee WHERE id = ?",
            (self.coffee_id,),
        )
        row = cursor.fetchone()
        connection.close()

        if row is None:
            return

        sort_name, roast, ground, desc, price, volume = row

        self.lineSort.setText(sort_name)
        idx = self.comboRoast.findText(roast)
        if idx >= 0:
            self.comboRoast.setCurrentIndex(idx)
        idx = self.comboType.findText(ground)
        if idx >= 0:
            self.comboType.setCurrentIndex(idx)
        self.textDescription.setPlainText(desc or "")
        self.spinPrice.setValue(float(price))
        self.lineVolume.setText(volume)

    def save(self):
        sort_name = self.lineSort.text().strip()
        if not sort_name:
            QMessageBox.warning(self, "Ошибка", "Введите название сорта.")
            return

        roast = self.comboRoast.currentText()
        ground = self.comboType.currentText()
        desc = self.textDescription.toPlainText().strip()
        price = self.spinPrice.value()
        volume = self.lineVolume.text().strip()

        connection = sqlite3.connect(DB_PATH)
        cursor = connection.cursor()

        if self.coffee_id is None:
            cursor.execute(
                "INSERT INTO coffee (sort_name, roast_degree, ground_or_beans, "
                "taste_description, price, package_volume) VALUES (?, ?, ?, ?, ?, ?)",
                (sort_name, roast, ground, desc, price, volume),
            )
        else:
            cursor.execute(
                "UPDATE coffee SET sort_name = ?, roast_degree = ?, ground_or_beans = ?, "
                "taste_description = ?, price = ?, package_volume = ? WHERE id = ?",
                (sort_name, roast, ground, desc, price, volume, self.coffee_id),
            )

        connection.commit()
        connection.close()
        self.close()


class CoffeeApp(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(UI_FILE, self)

        self.btnAdd.clicked.connect(self.add_coffee)
        self.btnEdit.clicked.connect(self.edit_coffee)

        self.load_data()

    def load_data(self):
        connection = sqlite3.connect(DB_PATH)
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

    def add_coffee(self):
        self.form = CoffeeForm(self)
        self.form.show()

    def edit_coffee(self):
        row = self.tableWidget.currentRow()
        if row < 0:
            QMessageBox.information(self, "Внимание", "Выберите запись для редактирования.")
            return

        coffee_id = int(self.tableWidget.item(row, 0).text())
        self.form = CoffeeForm(self, coffee_id=coffee_id)
        self.form.show()


def main():
    app = QApplication(sys.argv)
    window = CoffeeApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()