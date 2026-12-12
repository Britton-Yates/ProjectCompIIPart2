#AI asstistance in creating the try/except blocks
import sys

from PyQt6.QtWidgets import QApplication, QMessageBox

from controller2 import MainWindow

#Main application where it runs
def main() -> int:
    app = QApplication(sys.argv)
    try:
        window = MainWindow()
    except (OSError, ValueError) as error:
        QMessageBox.critical(None, f"Unable to load grades. Could not load grade data: {error}")
        return 1

    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
