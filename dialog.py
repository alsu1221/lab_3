from PyQt5 import uic
from PyQt5.QtWidgets import QDialog, QMessageBox
from PyQt5.QtCore import pyqtSlot

from primelist import prime_list


class Dialog(QDialog):
    def __init__(self):
        super().__init__(None)
        uic.loadUi("dialog.ui", self)

    @pyqtSlot()
    def calculate(self):
        try:
            a = int(self.lineEditA.text())
        except ValueError:
            QMessageBox.critical(self, "Ошибка", "A должно быть числом")
            return

        try:
            b = int(self.lineEditB.text())
        except ValueError:
            QMessageBox.critical(self, "Ошибка", "B должно быть числом")
            return

        if a < 1:
            QMessageBox.critical(self, "Ошибка", "A должно быть натуральным числом")
            return

        if b < 1:
            QMessageBox.critical(self, "Ошибка", "B должно быть натуральным числом")
            return

        if b < a:
            QMessageBox.critical(self, "Ошибка", "B не должно быть меньше A")
            return

        for n in prime_list(a, b):
            self.listWidget.addItem(str(n))
