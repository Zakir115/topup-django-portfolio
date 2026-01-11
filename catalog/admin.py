from django.contrib import admin
from .models import Product, ProductItem


class ProductItemInline(admin.TabularInline):
    model = ProductItem
    extra = 1
    fields = ("name", "provider_code", "price", "is_active", "sort_order")
    ordering = ("sort_order", "id")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ProductItemInline]


@admin.register(ProductItem)
class ProductItemAdmin(admin.ModelAdmin):
    list_display = ("product", "name", "price", "is_active", "sort_order")
    list_filter = ("is_active", "product")
    search_fields = ("name", "provider_code", "product__name")
    ordering = ("product", "sort_order", "id")