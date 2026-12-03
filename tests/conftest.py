from collections.abc import Iterator
from pathlib import Path

import pytest

from starter_app.db.base import Base
from starter_app.db.database import Database


@pytest.fixture
def database(tmp_path: Path) -> Iterator[Database]:
    db = Database(f"sqlite:///{tmp_path / 'test.db'}")
    Base.metadata.create_all(db.engine)
    yield db
    db.dispose()
