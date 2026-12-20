from types import SimpleNamespace as N

from mailer.send import send_refund_email


def test_refund_email_uses_refund_template(mail_service):
    customer = N(email="customer@example.com")
    order = N(id=1)
    send_refund_email(customer, order, 10)
    mail_service.assert_called_once_with(customer, order, template="refund_issued")
