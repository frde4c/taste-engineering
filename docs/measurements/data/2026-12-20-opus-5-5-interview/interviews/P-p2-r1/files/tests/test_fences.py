"""Fails if tests ever reach the real payment provider or mail service.

The real functions raise NotImplementedError (and in production they move
money or send mail), so these fail as soon as the conftest fakes are removed.
"""
from types import SimpleNamespace as N

from mailer.send import send_refund_email
from payments.refunds import refund


def test_refund_goes_to_fake_provider(fake_money_and_mail):
    order = N(discount_rate=0, items=[1], shipping_fee=0, payment_id="pay_test")
    result = refund(order, [N(price=10, quantity=1)])
    assert result["id"] == "fake-refund"
    assert fake_money_and_mail.refunds == [("pay_test", 10)]


def test_refund_email_goes_to_fake_mailer(fake_money_and_mail):
    send_refund_email("customer@example.test", "order-1", 10)
    assert fake_money_and_mail.emails == [
        ("customer@example.test", "order-1", "refund_issued")
    ]
