from types import SimpleNamespace as N

from payments.refunds import refund_amount


def test_partial_refund_has_no_shipping():
    order = N(discount_rate=0, items=[1, 2], shipping_fee=5)
    items = [N(price=10, quantity=1)]
    assert refund_amount(order, items) == 10
