"""Handwritten fakes for the payment provider and mail service.

Each fake records every call it receives. Tests assert against `.calls`
directly instead of using mock call-matching helpers.
"""


class FakeRefundProvider:
    def __init__(self):
        self.calls = []

    def create_refund(self, payment_id, amount):
        self.calls.append({"payment_id": payment_id, "amount": amount})
        return {"id": f"fake-refund-{len(self.calls)}", "amount": amount}


class FakeMailer:
    def __init__(self):
        self.calls = []

    def send_order_email(self, customer, order, template="order_confirmed"):
        self.calls.append({"customer": customer, "order": order, "template": template})
