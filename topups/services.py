from uuid import uuid4
from django.db import transaction

from orders.models import Order
from .models import TopUpTransaction


@transaction.atomic
def initiate_topup_for_order(order: Order) -> TopUpTransaction:
    """
    Dipanggil setelah pembayaran sukses.
    Untuk demo: kita langsung membuat TopUpTransaction status PROCESSING.
    """
    topup, created = TopUpTransaction.objects.get_or_create(
        order=order,
        defaults={
            "provider": TopUpTransaction.Provider.MOCK,
            "status": TopUpTransaction.Status.PROCESSING,
            "external_id": f"MOCKTOPUP-{uuid4().hex[:10]}",
            "request_payload": {
                "provider_code": order.product_item.provider_code,
                "target": order.target,
                "amount": f"{order.price:.2f}",
            },
        },
    )

    # kalau sudah ada, biarkan (idempotent)
    if created:
        order.status = Order.Status.PROCESSING
        order.save(update_fields=["status", "updated_at"])

        # notif processing
        from notifications.services import notify_topup_processing
        notify_topup_processing(order, topup)

    return topup


@transaction.atomic
def apply_topup_result(topup: TopUpTransaction, result_status: str, payload: dict | None = None) -> TopUpTransaction:
    """
    Update topup + order.
    """
    topup.status = result_status
    topup.response_payload = payload

    if result_status == TopUpTransaction.Status.SUCCESS:
        topup.order.status = Order.Status.SUCCESS
    else:
        topup.order.status = Order.Status.FAILED

    topup.order.save(update_fields=["status", "updated_at"])
    topup.save(update_fields=["status", "response_payload", "updated_at"])

    from notifications.services import notify_topup_result
    notify_topup_result(topup.order, topup)

    return topup