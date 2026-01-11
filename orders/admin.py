from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("code", "user", "product_item", "target", "price", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("code", "user__username", "target", "product_item__name", "product_item__product__name")
    ordering = ("-created_at",)