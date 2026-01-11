from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class Product(models.Model):
    """
    Contoh Product:
    - Mobile Legends
    - Free Fire
    - Pulsa Telkomsel
    """

    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=80, unique=True)
    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name", "id"]

    def __str__(self) -> str:
        return self.name


class ProductItem(models.Model):
    """
    Varian/nominal dari product.
    Contoh:
    - 86 Diamonds (provider_code: ML86)
    - 172 Diamonds
    """

    product = models.ForeignKey(Product, related_name="items", on_delete=models.CASCADE)

    name = models.CharField(max_length=120)
    provider_code = models.CharField(
        max_length=64,
        blank=True,
        help_text="Kode produk untuk API TopUp (opsional untuk demo).",
    )

    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0"))],
    )

    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self) -> str:
        return f"{self.product.name} - {self.name}"