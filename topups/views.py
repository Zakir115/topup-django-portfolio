from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import TopUpTransaction
from .services import apply_topup_result


@login_required
def topup_detail(request, topup_id):
    topup = get_object_or_404(
        TopUpTransaction.objects.select_related(
            "order", "order__product_item", "order__product_item__product"
        ),
        id=topup_id,
        order__user=request.user,
    )
    return render(request, "topups/topup_detail.html", {"topup": topup})


@login_required
def mock_provider(request, topup_id):
    topup = get_object_or_404(
        TopUpTransaction.objects.select_related(
            "order", "order__product_item", "order__product_item__product"
        ),
        id=topup_id,
        order__user=request.user,
    )

    if request.method == "POST":
        action = (request.POST.get("action") or "").upper().strip()
        if action == "SUCCESS":
            apply_topup_result(topup, TopUpTransaction.Status.SUCCESS, {"result": "SUCCESS"})
        elif action == "FAILED":
            apply_topup_result(topup, TopUpTransaction.Status.FAILED, {"result": "FAILED"})
        return redirect("topups:topup_detail", topup_id=topup.id)

    return render(request, "topups/mock_provider.html", {"topup": topup})