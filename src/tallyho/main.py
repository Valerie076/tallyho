from PyQt6.QtWidgets import QApplication
import qdarktheme

from tallyho.app.app import App

# You should use a QT Stacked Widget for multiple tabs

def main() -> None:
    applcation: QApplication = QApplication([])
    qdarktheme.setup_theme(
        theme="dark",
        corner_shape="rounded",
        custom_colors={
            "[dark]": {
                "primary": "#cba6f7"
            }
        })
    window = App()
    window.show()
    _ = applcation.exec()

if __name__ == "__main__":
    main()