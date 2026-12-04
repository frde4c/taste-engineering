from payments import provider, records


def refund_amount(order, items):
    """Amount to refund for the given items, after discounts and shipping rules."""
    total = sum(i.price * i.quantity for i in items)
    if order.discount_rate:
        total = total * (1 - order.discount_rate)
    if len(items) == len(order.items):
        total += order.shipping_fee
    return round(total, 2)


def refund(order, items):
    amount = refund_amount(order, items)
    result = provider.create_refund(order.payment_id, amount)
    return records.save(records.RefundRecord(
        order_id=order.id,
        payment_id=order.payment_id,
        amount=amount,
        provider_refund_id=result["id"],
    ))
