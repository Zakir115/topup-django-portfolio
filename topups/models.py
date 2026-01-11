from uuid import uuid4

from django.db import models
from orders.models import Order


class TopUpTransaction(models.Model):
    class Provider(models.TextChoices):
        MOCK = "MOCK", "MockTopUp"

    class Status(models.TextChoices):
        PROCESSING = "PROCESSING", "Processing"
        SUCCESS = "SUCCESS", "Success"
        FAILED = "FAILED", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)

    order = models.OneToOneField(Order, on_delete=models.PROTECT, related_name="topup")

    provider = models.CharField(
        max_length=16, choices=Provider.choices, default=Provider.MOCK
    )

    status = models.CharField(
        max_length=16, choices=Status.choices, default=Status.PROCESSING
    )

    external_id = models.CharField(max_length=64, blank=True)
    request_payload = models.JSONField(null=True, blank=True)
    response_payload = models.JSONField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.provider} {self.id} ({self.status})"