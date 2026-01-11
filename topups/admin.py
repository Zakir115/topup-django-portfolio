from django.contrib import admin
from .models import TopUpTransaction


@admin.register(TopUpTransaction)
class TopUpTransactionAdmin(admin.ModelAdmin):
    list_display = ("id", "provider", "order", "status", "created_at")
    list_filter = ("provider", "status", "created_at")
    search_fields = ("id", "order__code", "order__user__username", "external_id")
    ordering = ("-created_at",)