import os
import sys

from PyQt5 import uic
from PyQt5.QtWidgets import QDialog
from PyQt5.QtCore import pyqtSlot

# модуль обработки данных из проекта primelist (ЛР1)
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "primelist"))
from primelist import prime_list


class Dialog(QDialog):
    def __init__(self):
        super().__init__(None)
        uic.loadUi("dialog.ui", self)

    @pyqtSlot()
    def calculate(self):
        a = int(self.lineEditA.text())
        b = int(self.lineEditB.text())

        for n in prime_list(a, b):
            self.listWidget.addItem(str(n))
