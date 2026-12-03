import logging
import sys

from PySide6.QtWidgets import QApplication

from starter_app.config import get_settings
from starter_app.db.database import Database
from starter_app.ui.main_window import MainWindow


def main() -> int:
    settings = get_settings()
    logging.basicConfig(level=settings.log_level)

    app = QApplication(sys.argv)
    app.setApplicationName("starter-app")

    database = Database(settings.database.url, echo=settings.database.echo)
    window = MainWindow(database)
    window.show()

    try:
        return app.exec()
    finally:
        database.dispose()


if __name__ == "__main__":
    sys.exit(main())
