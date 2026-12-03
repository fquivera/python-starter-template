from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from starter_app.db.database import Database
from starter_app.db.repositories import NoteRepository


class MainWindow(QMainWindow):
    def __init__(self, database: Database) -> None:
        super().__init__()
        self._database = database
        self.setWindowTitle("Starter App")
        self.resize(640, 480)

        self._title_input = QLineEdit()
        self._title_input.setPlaceholderText("Note title")
        self._add_button = QPushButton("Add")
        self._delete_button = QPushButton("Delete selected")
        self._list = QListWidget()

        form = QHBoxLayout()
        form.addWidget(self._title_input)
        form.addWidget(self._add_button)

        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addWidget(self._list)
        layout.addWidget(self._delete_button)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        self._title_input.returnPressed.connect(self.add_note)
        self._add_button.clicked.connect(self.add_note)
        self._delete_button.clicked.connect(self.delete_selected)

        self.refresh()

    def refresh(self) -> None:
        self._list.clear()
        with self._database.session() as session:
            for note in NoteRepository(session).list_all():
                item = QListWidgetItem(note.title)
                item.setData(Qt.ItemDataRole.UserRole, note.id)
                self._list.addItem(item)

    def add_note(self) -> None:
        title = self._title_input.text().strip()
        if not title:
            return
        with self._database.session() as session:
            NoteRepository(session).add(title)
        self._title_input.clear()
        self.refresh()

    def delete_selected(self) -> None:
        item = self._list.currentItem()
        if item is None:
            return
        note_id = int(item.data(Qt.ItemDataRole.UserRole))
        with self._database.session() as session:
            NoteRepository(session).delete(note_id)
        self.refresh()
