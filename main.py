import sys
from PyQt6.QtWidgets import QApplication
from logic import RemoteWindow


def main() -> None:
    """
    Start the TV remote application.
    """
    app = QApplication(sys.argv)
    window = RemoteWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
