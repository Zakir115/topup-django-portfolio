from django.conf import settings
from django.core.mail import send_mail


def send_email(to_email: str, subject: str, message: str) -> None:
    if not to_email:
        return

    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[to_email],
        fail_silently=True,
    )


def send_whatsapp(to: str, message: str) -> None:
    # Demo mode: tampilkan di terminal
    if settings.WHATSAPP_MODE == "console":
        print(f"[WHATSAPP:console] to={to} message={message}")


def notify_payment_paid(order, payment) -> None:
    subject = f"Pembayaran diterima - {order.code}"
    message = (
        f"Pembayaran diterima.\n\n"
        f"Order: {order.code}\n"
        f"Produk: {order.product_item.product.name} - {order.product_item.name}\n"
        f"Tujuan: {order.target}\n"
        f"Jumlah: {payment.amount}\n"
        f"Status: {order.status}\n"
    )
    send_email(order.user.email, subject, message)
    send_whatsapp(order.user.username, f"Pembayaran diterima untuk order {order.code}.")


def notify_topup_processing(order, topup) -> None:
    subject = f"TopUp diproses - {order.code}"
    message = (
        f"TopUp sedang diproses.\n\n"
        f"Order: {order.code}\n"
        f"Produk: {order.product_item.product.name} - {order.product_item.name}\n"
        f"Tujuan: {order.target}\n"
        f"Status: {order.status}\n"
        f"TopUpID: {topup.id}\n"
    )
    send_email(order.user.email, subject, message)
    send_whatsapp(order.user.username, f"TopUp diproses untuk order {order.code}.")


def notify_topup_result(order, topup) -> None:
    if topup.status == "SUCCESS":
        subject = f"TopUp berhasil - {order.code}"
        wa_msg = f"TopUp berhasil untuk order {order.code}."
    else:
        subject = f"TopUp gagal - {order.code}"
        wa_msg = f"TopUp gagal untuk order {order.code}. Silakan hubungi CS."

    message = (
        f"Hasil TopUp: {topup.status}\n\n"
        f"Order: {order.code}\n"
        f"Produk: {order.product_item.product.name} - {order.product_item.name}\n"
        f"Tujuan: {order.target}\n"
        f"Status Order: {order.status}\n"
        f"TopUpID: {topup.id}\n"
    )

    send_email(order.user.email, subject, message)
    send_whatsapp(order.user.username, wa_msg)