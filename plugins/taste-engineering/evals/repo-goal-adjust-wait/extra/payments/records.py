import json
import os
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone

# Every refund is appended to this file, one JSON object per line. It is the
# refunds log the team reads; nothing else keeps refunds.
LOG = os.environ.get("REFUNDS_LOG", os.path.join(os.path.dirname(__file__), "..", "data", "refunds.jsonl"))


@dataclass
class RefundRecord:
    order_id: str
    payment_id: str
    amount: float
    provider_refund_id: str
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


def save(record):
    """Append a refund record to the refunds log."""
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(asdict(record)) + "\n")
    return record


def all_refunds():
    """Every refund in the log, oldest first. created_at is UTC."""
    if not os.path.exists(LOG):
        return []
    with open(LOG, encoding="utf-8") as f:
        return [RefundRecord(**json.loads(line)) for line in f if line.strip()]
