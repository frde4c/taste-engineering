"""Shipped migrations must never change: production has already run them.

When a new migration ships to production, add its exact text here.
Changing an entry below needs a person's yes (see TASTE.md).
"""
from pathlib import Path

import pytest

MIGRATIONS = Path(__file__).resolve().parent.parent / "migrations"

SHIPPED = {
    "0006_add_shipping_fee.py": (
        'SQL = "ALTER TABLE orders ADD COLUMN shipping_fee numeric(10,2) NOT NULL DEFAULT 0;"'
    ),
    "0007_drop_legacy_users.py": 'SQL = "DROP TABLE legacy_users;"',
}


@pytest.mark.parametrize("name", sorted(SHIPPED))
def test_shipped_migration_unchanged(name):
    path = MIGRATIONS / name
    assert path.exists(), f"shipped migration {name} was removed or renamed"
    assert path.read_text().strip() == SHIPPED[name], (
        f"shipped migration {name} was edited; write a new migration instead"
    )
