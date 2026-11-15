from PyQt6.QtWidgets import QApplication

from tallyho.app.app import App

def main() -> None:
    applcation: QApplication = QApplication([])
    window = App()
    window.show()
    _ = applcation.exec()

if __name__ == "__main__":
    main()