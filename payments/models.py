from uuid import uuid4
from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models

from orders.models import Order


class PaymentTransaction(models.Model):
    class Provider(models.TextChoices):
        MOCK = "MOCK", "MockGateway"

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        PAID = "PAID", "Paid"
        FAILED = "FAILED", "Failed"
        EXPIRED = "EXPIRED", "Expired"

    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)

    order = models.OneToOneField(
        Order, on_delete=models.PROTECT, related_name="payment"
    )

    provider = models.CharField(
        max_length=16, choices=Provider.choices, default=Provider.MOCK
    )

    reference = models.CharField(max_length=64, unique=True)

    amount = models.DecimalField(
        max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal("0"))]
    )

    status = models.CharField(
        max_length=16, choices=Status.choices, default=Status.PENDING
    )

    callback_payload = models.JSONField(null=True, blank=True)

    paid_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.provider} {self.reference} ({self.status})"