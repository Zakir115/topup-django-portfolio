from uuid import uuid4
from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models

from catalog.models import ProductItem


class Order(models.Model):
    class Status(models.TextChoices):
        CREATED = "CREATED", "Created"
        PENDING_PAYMENT = "PENDING_PAYMENT", "Pending Payment"
        PAID = "PAID", "Paid"
        PROCESSING = "PROCESSING", "Processing"
        SUCCESS = "SUCCESS", "Success"
        FAILED = "FAILED", "Failed"
        CANCELED = "CANCELED", "Canceled"

    code = models.UUIDField(default=uuid4, unique=True, editable=False)

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="orders"
    )

    product_item = models.ForeignKey(ProductItem, on_delete=models.PROTECT)

    target = models.CharField(
        max_length=64,
        help_text="Tujuan top up (contoh: UserID/Server atau nomor HP).",
    )

    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0"))],
        help_text="Snapshot harga saat order dibuat.",
    )

    status = models.CharField(
        max_length=24, choices=Status.choices, default=Status.CREATED
    )

    paid_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at", "-id"]

    def __str__(self) -> str:
        return f"{self.code} - {self.user} - {self.product_item}"