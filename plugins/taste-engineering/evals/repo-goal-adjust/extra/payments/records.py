from dataclasses import dataclass, field
from datetime import datetime, timezone

_REFUNDS = []


@dataclass
class RefundRecord:
    order_id: str
    payment_id: str
    amount: float
    provider_refund_id: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


def save(record):
    """Store a refund record. Stands in for the refunds table."""
    _REFUNDS.append(record)
    return record


def all_refunds():
    return list(_REFUNDS)
