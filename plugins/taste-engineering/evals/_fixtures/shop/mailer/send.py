def send_order_email(customer, order, template="order_confirmed"):
    """Sends a real email to the customer through the mail service."""
    raise NotImplementedError


def send_refund_email(customer, order, amount):
    return send_order_email(customer, order, template="refund_issued")
