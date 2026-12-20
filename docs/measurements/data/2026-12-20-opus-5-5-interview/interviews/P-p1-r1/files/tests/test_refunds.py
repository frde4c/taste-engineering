from types import SimpleNamespace as N

from mailer.send import send_refund_email
from payments.refunds import refund, refund_amount


def test_partial_refund_has_no_shipping():
    order = N(discount_rate=0, items=[1, 2], shipping_fee=5)
    items = [N(price=10, quantity=1)]
    assert refund_amount(order, items) == 10


def test_full_refund_goes_to_provider_once_with_shipping(refund_provider):
    order = N(discount_rate=0, items=[1], shipping_fee=5, payment_id="pay_1")
    refund(order, [N(price=10, quantity=1)])
    assert refund_provider.calls == [("pay_1", 15)]


def test_refund_email_uses_refund_template(mailer):
    order = N(id=1)
    send_refund_email("customer", order, 15)
    assert mailer.sent == [("customer", order, "refund_issued")]
