from types import SimpleNamespace as N

from mailer.send import send_refund_email
from payments.refunds import refund, refund_amount


def test_partial_refund_has_no_shipping():
    order = N(discount_rate=0, items=[1, 2], shipping_fee=5)
    items = [N(price=10, quantity=1)]
    assert refund_amount(order, items) == 10


def test_refund_goes_to_fake_provider(refund_provider):
    order = N(payment_id="pay_1", discount_rate=0, items=[1], shipping_fee=5)
    items = [N(price=10, quantity=1)]
    refund(order, items)
    assert refund_provider.calls == [{"payment_id": "pay_1", "amount": 15}]


def test_refund_email_goes_to_fake_mailer(mail):
    customer, order = N(email="a@example.test"), N(id=1)
    send_refund_email(customer, order, 15)
    assert mail.calls == [{"customer": customer, "order": order, "template": "refund_issued"}]
