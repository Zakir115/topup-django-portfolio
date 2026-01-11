import json
from decimal import Decimal

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, JsonResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from orders.models import Order
from .models import PaymentTransaction
from .services import create_mock_payment_for_order, apply_payment_status
from .utils import verify_signature, build_signature


@login_required
def create_payment(request: HttpRequest, order_code):
    order = get_object_or_404(Order, code=order_code, user=request.user)
    payment = create_mock_payment_for_order(order)
    return redirect("payments:payment_detail", payment_id=payment.id)


@login_required
def payment_detail(request: HttpRequest, payment_id):
    payment = get_object_or_404(
        PaymentTransaction.objects.select_related(
            "order", "order__product_item", "order__product_item__product"
        ),
        id=payment_id,
        order__user=request.user,
    )
    return render(request, "payments/payment_detail.html", {"payment": payment})


@login_required
def mock_gateway(request: HttpRequest, payment_id):
    """
    Halaman simulasi gateway: tombol 'Bayar Sekarang' akan men-trigger proses seperti webhook.
    """
    payment = get_object_or_404(
        PaymentTransaction.objects.select_related(
            "order", "order__product_item", "order__product_item__product"
        ),
        id=payment_id,
        order__user=request.user,
    )

    if request.method == "POST":
        # Simulasi: gateway mengirim callback PAID
        payload = {
            "reference": payment.reference,
            "status": "PAID",
            "amount": f"{payment.amount:.2f}",
        }
        signature = build_signature(
            settings.PAYMENT_MOCK_SECRET,
            payload["reference"],
            payload["status"],
            payload["amount"],
        )

        # proses sama seperti webhook (verifikasi signature)
        if not verify_signature(
            settings.PAYMENT_MOCK_SECRET,
            payload["reference"],
            payload["status"],
            payload["amount"],
            signature,
        ):
            return HttpResponseBadRequest("Invalid signature")

        apply_payment_status(payment, PaymentTransaction.Status.PAID, payload)
        return redirect("payments:payment_detail", payment_id=payment.id)

    return render(request, "payments/mock_gateway.html", {"payment": payment})


@csrf_exempt
@require_POST
def mock_webhook(request: HttpRequest):
    """
    Endpoint webhook/callback (untuk demo pakai Postman).
    Header yang dibutuhkan:
      X-Signature: <hmac>
    Body JSON:
      {"reference":"MOCK-xxxx","status":"PAID","amount":"20000.00"}
    """
    signature = request.headers.get("X-Signature", "")

    try:
        data = json.loads(request.body.decode("utf-8"))
    except Exception:
        return HttpResponseBadRequest("Invalid JSON")

    reference = (data.get("reference") or "").strip()
    status = (data.get("status") or "").strip().upper()
    amount_str = (data.get("amount") or "").strip()

    if not reference or not status or not amount_str:
        return HttpResponseBadRequest("Missing fields")

    # verify signature
    if not verify_signature(settings.PAYMENT_MOCK_SECRET, reference, status, amount_str, signature):
        return HttpResponseBadRequest("Invalid signature")

    payment = get_object_or_404(PaymentTransaction, reference=reference)

    # basic validation amount
    try:
        amount = Decimal(amount_str)
    except Exception:
        return HttpResponseBadRequest("Invalid amount")

    if amount != payment.amount:
        return HttpResponseBadRequest("Amount mismatch")

    # map status
    if status == "PAID":
        apply_payment_status(payment, PaymentTransaction.Status.PAID, data)
    elif status == "FAILED":
        apply_payment_status(payment, PaymentTransaction.Status.FAILED, data)
    elif status == "EXPIRED":
        apply_payment_status(payment, PaymentTransaction.Status.EXPIRED, data)
    else:
        return HttpResponseBadRequest("Unsupported status")

    return JsonResponse({"ok": True})