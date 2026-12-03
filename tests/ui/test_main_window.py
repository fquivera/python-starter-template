from pytestqt.qtbot import QtBot

from starter_app.db.database import Database
from starter_app.ui.main_window import MainWindow


def test_add_then_delete_note(qtbot: QtBot, database: Database) -> None:
    window = MainWindow(database)
    qtbot.addWidget(window)

    window._title_input.setText("hello")
    window.add_note()
    assert window._list.count() == 1

    window._list.setCurrentRow(0)
    window.delete_selected()
    assert window._list.count() == 0


def test_blank_title_is_ignored(qtbot: QtBot, database: Database) -> None:
    window = MainWindow(database)
    qtbot.addWidget(window)

    window._title_input.setText("   ")
    window.add_note()
    assert window._list.count() == 0
