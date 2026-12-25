import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

import db as database  # noqa: E402


@pytest.fixture
def db():
    """A fresh database for every test, so changes made by one test never leak into another."""
    conn = database.connect()
    yield conn
    conn.close()


@pytest.fixture
def query(db):
    """Run a query file by name; skip the test if that file is still empty."""

    def _run(name: str, params: tuple = ()):
        if not database.is_written(database.load_query(name)):
            pytest.skip(f"queries/{name}.sql is not written yet")
        return database.run_query(db, name, params)

    return _run
