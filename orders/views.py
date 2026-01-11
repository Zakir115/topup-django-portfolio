from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from catalog.models import ProductItem
from payments.models import PaymentTransaction
from topups.models import TopUpTransaction
from .forms import CheckoutForm, OrderCheckForm
from .models import Order


def order_check(request):
    """
    Cek pesanan tanpa login (read-only) dengan verifikasi email.
    """
    order = None
    payment = None
    topup = None

    if request.method == "POST":
        form = OrderCheckForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data["code"]
            email = form.cleaned_data["email"].strip().lower()

            try:
                order = Order.objects.select_related(
                    "user", "product_item", "product_item__product"
                ).get(code=code)
            except Order.DoesNotExist:
                messages.error(request, "Pesanan tidak ditemukan. Periksa kode pesanan.")
                order = None
            else:
                if (order.user.email or "").strip().lower() != email:
                    order = None
                    messages.error(request, "Email tidak sesuai untuk kode pesanan tersebut.")
                else:
                    payment = PaymentTransaction.objects.filter(order=order).first()
                    topup = TopUpTransaction.objects.filter(order=order).first()
    else:
        form = OrderCheckForm()

    return render(
        request,
        "orders/order_check.html",
        {"form": form, "order": order, "payment": payment, "topup": topup},
    )


@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).select_related(
        "product_item", "product_item__product"
    )
    return render(request, "orders/order_list.html", {"orders": orders})


@login_required
def order_detail(request, code):
    order = get_object_or_404(
        Order.objects.select_related("product_item", "product_item__product"),
        code=code,
        user=request.user,
    )

    payment = PaymentTransaction.objects.filter(order=order).first()
    topup = TopUpTransaction.objects.filter(order=order).first()

    return render(
        request,
        "orders/order_detail.html",
        {"order": order, "payment": payment, "topup": topup},
    )


@login_required
def checkout(request, item_id: int):
    item = get_object_or_404(
        ProductItem.objects.select_related("product"),
        id=item_id,
        is_active=True,
        product__is_active=True,
    )

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                user=request.user,
                product_item=item,
                target=form.cleaned_data["target"],
                price=item.price,
                status=Order.Status.CREATED,
            )
            return redirect("orders:order_detail", code=order.code)
    else:
        form = CheckoutForm()

    return render(
        request,
        "orders/checkout.html",
        {"item": item, "product": item.product, "form": form},
    )