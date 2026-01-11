from uuid import uuid4
from django.utils import timezone
from django.db import transaction

from orders.models import Order
from .models import PaymentTransaction


@transaction.atomic
def create_mock_payment_for_order(order: Order) -> PaymentTransaction:
    try:
        return order.payment
    except PaymentTransaction.DoesNotExist:
        pass

    payment = PaymentTransaction.objects.create(
        order=order,
        provider=PaymentTransaction.Provider.MOCK,
        reference=f"MOCK-{uuid4().hex[:12]}",
        amount=order.price,
        status=PaymentTransaction.Status.PENDING,
    )

    order.status = Order.Status.PENDING_PAYMENT
    order.save(update_fields=["status", "updated_at"])

    return payment


@transaction.atomic
def apply_payment_status(payment: PaymentTransaction, new_status: str, payload: dict | None = None):
    payment.status = new_status
    payment.callback_payload = payload

    if new_status == PaymentTransaction.Status.PAID:
        payment.paid_at = timezone.now()

        payment.order.status = Order.Status.PAID
        payment.order.paid_at = timezone.now()
        payment.order.save(update_fields=["status", "paid_at", "updated_at"])

        # notif payment
        from notifications.services import notify_payment_paid
        notify_payment_paid(payment.order, payment)

        # auto initiate topup (mock)
        from topups.services import initiate_topup_for_order
        initiate_topup_for_order(payment.order)

    elif new_status in (PaymentTransaction.Status.FAILED, PaymentTransaction.Status.EXPIRED):
        payment.order.status = Order.Status.CANCELED
        payment.order.save(update_fields=["status", "updated_at"])

    payment.save(update_fields=["status", "callback_payload", "paid_at"])