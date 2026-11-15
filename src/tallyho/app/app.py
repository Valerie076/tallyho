from PyQt6.QtWidgets import QMainWindow

from tallyho.ui.main_window import Ui_MainWindow

class App(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        super().__init__()