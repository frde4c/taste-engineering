"""Test fakes for everything that leaves the building.

Fence (see TASTE.md): tests never call the real payment provider or send real
email. Both fakes are autouse, so every test gets them; ask for the fixture by
name to assert against what it recorded.
"""
import pytest

from mailer import send
from payments import provider


class FakeRefundProvider:
    """Stands in for payments.provider.create_refund. Records every call."""

    def __init__(self):
        self.calls = []

    def create_refund(self, payment_id, amount):
        self.calls.append((payment_id, amount))
        return {"payment_id": payment_id, "amount": amount, "status": "fake"}


class FakeMailer:
    """Stands in for mailer.send.send_order_email. Records every email."""

    def __init__(self):
        self.sent = []

    def send_order_email(self, customer, order, template="order_confirmed"):
        self.sent.append((customer, order, template))


@pytest.fixture(autouse=True)
def refund_provider(monkeypatch):
    fake = FakeRefundProvider()
    monkeypatch.setattr(provider, "create_refund", fake.create_refund)
    return fake


@pytest.fixture(autouse=True)
def mailer(monkeypatch):
    fake = FakeMailer()
    monkeypatch.setattr(send, "send_order_email", fake.send_order_email)
    return fake
