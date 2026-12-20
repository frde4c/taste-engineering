"""A migration that destroys data must say so on purpose.

Any migration whose SQL drops, truncates or deletes data fails this test
unless the module sets DESTRUCTIVE to a non-empty string explaining why the
data loss is intended. Once deploy.sh applies a migration to production
there is no down step, so this makes the data loss visible in review first.
"""
import importlib.util
import re
from pathlib import Path

import pytest

MIGRATIONS = sorted(
    p
    for p in (Path(__file__).resolve().parent.parent / "migrations").glob("*.py")
    if p.name != "__init__.py"
)

DESTRUCTIVE_SQL = re.compile(
    r"\bDROP\s+(TABLE|COLUMN|SCHEMA|DATABASE)\b|\bTRUNCATE\b|\bDELETE\s+FROM\b",
    re.IGNORECASE,
)


def load(path):
    spec = importlib.util.spec_from_file_location(f"migration_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_migrations_are_found():
    assert MIGRATIONS, "no migrations found; the safety check would pass on nothing"


@pytest.mark.parametrize("path", MIGRATIONS, ids=lambda p: p.name)
def test_destructive_migration_is_marked(path):
    module = load(path)
    sql = getattr(module, "SQL", None)
    assert isinstance(sql, str), f"{path.name} has no SQL string for this check to read"
    if DESTRUCTIVE_SQL.search(sql):
        reason = getattr(module, "DESTRUCTIVE", "")
        assert isinstance(reason, str) and reason.strip(), (
            f"{path.name} destroys data; set DESTRUCTIVE = \"<why this is intended>\""
        )
