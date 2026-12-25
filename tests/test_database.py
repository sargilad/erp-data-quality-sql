"""Checks that the database itself loads correctly. These run before any of your queries."""
import pytest

EXPECTED_ROW_COUNTS = {
    "store": 2,
    "customer": 22,
    "category": 6,
    "actor": 15,
    "film": 30,
    "film_actor": 73,
    "film_category": 38,
    "inventory": 58,
    "rental": 260,
    "payment": 246,
}


@pytest.mark.parametrize("table,expected", EXPECTED_ROW_COUNTS.items())
def test_table_row_count(db, table, expected):
    count = db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    assert count == expected


def test_no_broken_foreign_keys(db):
    assert db.execute("PRAGMA foreign_key_check").fetchall() == []
