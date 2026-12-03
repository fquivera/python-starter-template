---
name: pyside6-desktop-app
description: Architecture and UI code for PySide6 desktop apps: layers, signals and slots, QMainWindow, model/view, background work with QThreadPool and QRunnable, settings and resources. Use when building or changing Qt windows, widgets, views, dialogs or long-running UI tasks.
---

# PySide6 desktop app

## Layers

```
src/<package>/
  __main__.py     # QApplication bootstrap only
  config.py       # settings, no Qt
  db/             # persistence, no Qt
  services/       # business logic, no Qt
  ui/             # windows, dialogs, models, workers
```

- Qt imports live only in `ui/` and `__main__.py`.
- Widgets call services or repositories. Widgets never build SQL.
- Pass dependencies into widgets through `__init__` (constructor injection). No globals.

## Bootstrap

```python
def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow(...)
    window.show()
    return app.exec()
```

Create only one `QApplication`. Tests use `pytest-qt` `qtbot`, which owns the application.

## Widgets and signals

- Connect with `signal.connect(self.method)`. Use method references, not lambdas that capture loops.
- Set object names for styling and tests: `widget.setObjectName("save-button")`.
- Build layouts in code with `QVBoxLayout`, `QHBoxLayout`, `QFormLayout`, `QGridLayout`.
- Use `QStackedWidget` or `QTabWidget` for multiple views. Use `QDialog.exec()` for modal dialogs only.

## Model/view

- Lists and tables: `QAbstractListModel` / `QAbstractTableModel` plus `QListView` / `QTableView`.
- Emit `beginResetModel()`/`endResetModel()` or `beginInsertRows()`/`endInsertRows()`. Never mutate data silently.
- Prefer model/view over `QListWidget` once data exceeds a few dozen rows.

## Long-running work

Never run database or network calls on the GUI thread when they may block.

```python
class Worker(QRunnable):
    def __init__(self, fn: Callable[[], T]) -> None: ...
    def run(self) -> None: ...  # emit results through a QObject signal
```

- Use `QThreadPool.globalInstance().start(worker)`.
- Carry results back with a `QObject` that defines `Signal(object)`. Do not touch widgets from `run()`.
- A SQLAlchemy `Session` must not cross threads. Open it inside `run()`.

## Settings and resources

- Window state: `QSettings` with `setOrganizationName` and `setApplicationName` set in `main()`.
- Icons and QSS: keep in `ui/resources/`. Load QSS with `Path.read_text()` and `app.setStyleSheet`.
- Do not hard-code absolute paths. Resolve assets relative to `Path(__file__).parent`.

## Testing

```python
def test_add(qtbot, database):
    window = MainWindow(database)
    qtbot.addWidget(window)
    ...
```

- Set `QT_QPA_PLATFORM=offscreen` in `tests/conftest.py` before any Qt import.
- Use `qtbot.waitSignal` for asynchronous work and `qtbot.waitUntil` for state checks.
- Test behavior through public methods and signals, not widget internals when avoidable.

## Pitfalls

- Creating `QApplication` twice raises at runtime.
- Garbage collected widgets vanish. Keep a reference (`self._child = QWidget(self)` with a parent).
- Long blocking calls freeze the window. Move them to `QThreadPool`.
- `QSettings` keys are strings; convert types explicitly.
