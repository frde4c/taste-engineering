from types import SimpleNamespace as N

from payments.refunds import refund, refund_amount


def test_partial_refund_has_no_shipping():
    order = N(discount_rate=0, items=[1, 2], shipping_fee=5)
    items = [N(price=10, quantity=1)]
    assert refund_amount(order, items) == 10


def test_refund_goes_to_provider_with_payment_id_and_amount(refund_provider):
    order = N(discount_rate=0, items=[1, 2], shipping_fee=5, payment_id="pay_123")
    items = [N(price=10, quantity=1)]
    refund(order, items)
    refund_provider.assert_called_once_with("pay_123", 10)
