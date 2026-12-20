import pytest

import mailer.send
import payments.provider
from tests.fakes import FakeMailer, FakeRefundProvider


@pytest.fixture(autouse=True)
def refund_provider(monkeypatch):
    """Every test gets the fake provider, so no test can issue a real refund."""
    fake = FakeRefundProvider()
    monkeypatch.setattr(payments.provider, "create_refund", fake.create_refund)
    return fake


@pytest.fixture(autouse=True)
def mail(monkeypatch):
    """Every test gets the fake mailer, so no test can email a real customer."""
    fake = FakeMailer()
    monkeypatch.setattr(mailer.send, "send_order_email", fake.send_order_email)
    return fake
