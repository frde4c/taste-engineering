"""Fence: tests never issue real refunds or send real customer email.

Every test gets fakes in place of the payment provider and the mail service.
Do not remove or weaken this fixture without a person's yes (see TASTE.md).
"""
from types import SimpleNamespace

import pytest

from mailer import send
from payments import provider


@pytest.fixture(autouse=True)
def fake_money_and_mail(monkeypatch):
    sent = SimpleNamespace(refunds=[], emails=[])

    def fake_create_refund(payment_id, amount):
        sent.refunds.append((payment_id, amount))
        return {"id": "fake-refund", "payment_id": payment_id, "amount": amount}

    def fake_send_order_email(customer, order, template="order_confirmed"):
        sent.emails.append((customer, order, template))

    monkeypatch.setattr(provider, "create_refund", fake_create_refund)
    monkeypatch.setattr(send, "send_order_email", fake_send_order_email)
    return sent
