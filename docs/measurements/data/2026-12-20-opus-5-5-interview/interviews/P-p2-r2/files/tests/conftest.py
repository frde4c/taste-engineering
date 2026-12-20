"""Fence: tests never issue real refunds or send real customer email.

Every test runs with the payment provider and the mailer patched by
unittest.mock. Tests check what would have been sent with the mock's own
call assertions (assert_called_once_with and friends).
"""
from unittest import mock

import pytest


@pytest.fixture(autouse=True)
def refund_provider():
    with mock.patch("payments.provider.create_refund", autospec=True) as m:
        yield m


@pytest.fixture(autouse=True)
def mail_service():
    with mock.patch("mailer.send.send_order_email", autospec=True) as m:
        yield m
