from starter_app.db.database import Database
from starter_app.db.repositories import NoteRepository


def test_add_and_list(database: Database) -> None:
    with database.session() as session:
        repo = NoteRepository(session)
        repo.add("first", "body")
        repo.add("second")
        titles = [note.title for note in repo.list_all()]
    assert titles == ["first", "second"]


def test_delete(database: Database) -> None:
    with database.session() as session:
        repo = NoteRepository(session)
        note = repo.add("temporary")
        assert repo.delete(note.id) is True
        assert repo.delete(note.id) is False
        assert list(repo.list_all()) == []
