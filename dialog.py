import os

from PyQt5 import uic
from PyQt5.QtWidgets import QDialog, QMessageBox
from PyQt5.QtCore import pyqtSlot

from primelist import prime_list


class Dialog(QDialog):
    def __init__(self):
        super().__init__(None)
        uic.loadUi(os.path.join(os.path.dirname(__file__), "dialog.ui"), self)

    @pyqtSlot()
    def calculate(self):
        try:
            try:
                a = int(self.lineEditA.text())
            except ValueError:
                raise TypeError("A должно быть числом") from None

            try:
                b = int(self.lineEditB.text())
            except ValueError:
                raise TypeError("B должно быть числом") from None

            primes = prime_list(a, b)

            self.listWidget.clear()
            for n in primes:
                self.listWidget.addItem(str(n))
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", str(e))
