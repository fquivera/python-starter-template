import pytest

from starter_app.config import AppSettings


def test_defaults_without_env_file(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("APP_DATABASE__URL", raising=False)
    settings = AppSettings(_env_file=None)
    assert settings.database.url == "sqlite:///data/app.db"
    assert settings.database.echo is False


def test_database_url_from_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    url = "postgresql+psycopg://user:secret@db:5432/app"
    monkeypatch.setenv("APP_DATABASE__URL", url)
    settings = AppSettings(_env_file=None)
    assert settings.database.url == url
