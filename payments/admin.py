from django.contrib import admin
from .models import PaymentTransaction


@admin.register(PaymentTransaction)
class PaymentTransactionAdmin(admin.ModelAdmin):
    list_display = ("id", "provider", "reference", "order", "amount", "status", "created_at")
    list_filter = ("provider", "status", "created_at")
    search_fields = ("reference", "order__code", "order__user__username")
    ordering = ("-created_at",)