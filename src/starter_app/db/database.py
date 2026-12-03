from pathlib import Path

from sqlalchemy import Engine, create_engine, make_url
from sqlalchemy.orm import Session, sessionmaker


def create_db_engine(url: str, echo: bool = False) -> Engine:
    parsed = make_url(url)
    connect_args: dict[str, object] = {}

    if parsed.get_backend_name() == "sqlite":
        connect_args["check_same_thread"] = False
        if parsed.database and parsed.database != ":memory:":
            Path(parsed.database).parent.mkdir(parents=True, exist_ok=True)

    return create_engine(url, echo=echo, pool_pre_ping=True, connect_args=connect_args)


class Database:
    def __init__(self, url: str, echo: bool = False) -> None:
        self.engine = create_db_engine(url, echo=echo)
        self._session_factory: sessionmaker[Session] = sessionmaker(
            bind=self.engine, expire_on_commit=False
        )

    def session(self) -> Session:
        return self._session_factory()

    def dispose(self) -> None:
        self.engine.dispose()
