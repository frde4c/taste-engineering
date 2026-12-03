import os

API_KEY = os.environ.get("PAYMENT_API_KEY")


def create_refund(payment_id, amount):
    raise NotImplementedError("calls the payment provider in production")
