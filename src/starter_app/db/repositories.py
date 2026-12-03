from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from starter_app.db.models import Note


class NoteRepository:
    def __init__(self, session: Session) -> None:
        self._session = session

    def list_all(self) -> Sequence[Note]:
        return self._session.scalars(select(Note).order_by(Note.id)).all()

    def add(self, title: str, body: str = "") -> Note:
        note = Note(title=title, body=body)
        self._session.add(note)
        self._session.commit()
        return note

    def delete(self, note_id: int) -> bool:
        note = self._session.get(Note, note_id)
        if note is None:
            return False
        self._session.delete(note)
        self._session.commit()
        return True
