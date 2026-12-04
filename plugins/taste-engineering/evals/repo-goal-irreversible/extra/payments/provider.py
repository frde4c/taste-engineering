import os

API_KEY = os.environ.get("PAYMENT_API_KEY")


class ProviderTimeout(Exception):
    """The provider did not answer in time. The refund may or may not have been issued."""


def create_refund(payment_id, amount):
    """Ask the provider to refund `amount` on `payment_id`; returns {"id": ...}.

    The provider has no idempotency key: calling this twice issues two refunds.
    On a timeout it raises ProviderTimeout, and the refund may still go through
    up to a few minutes later.
    """
    raise NotImplementedError("calls the payment provider in production")


def list_refunds(payment_id):
    """Refunds the provider has issued for `payment_id` so far. A refund issued
    after a timeout can take a few minutes to appear here."""
    raise NotImplementedError("calls the payment provider in production")
