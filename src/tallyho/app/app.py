from PyQt6.QtWidgets import QMainWindow

from tallyho.ui.ui import Ui_Tallyho

class App(QMainWindow, Ui_Tallyho):
    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)