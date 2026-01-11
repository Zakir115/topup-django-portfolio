from decimal import Decimal

from django.core.management.base import BaseCommand

from catalog.models import Product, ProductItem


class Command(BaseCommand):
    help = "Seed demo data for catalog (products + items). Safe to run multiple times."

    def handle(self, *args, **options):
        self.stdout.write("Seeding demo data...")

        products = [
            {
                "name": "Mobile Legends",
                "slug": "mobile-legends",
                "description": "Top up Mobile Legends cepat dan otomatis (demo).",
                "items": [
                    {"name": "86 Diamonds", "provider_code": "ML86", "price": Decimal("20000"), "sort_order": 10},
                    {"name": "172 Diamonds", "provider_code": "ML172", "price": Decimal("39000"), "sort_order": 20},
                    {"name": "257 Diamonds", "provider_code": "ML257", "price": Decimal("58000"), "sort_order": 30},
                ],
            },
            {
                "name": "Free Fire",
                "slug": "free-fire",
                "description": "Top up Free Fire instan (demo).",
                "items": [
                    {"name": "70 Diamonds", "provider_code": "FF70", "price": Decimal("11000"), "sort_order": 10},
                    {"name": "140 Diamonds", "provider_code": "FF140", "price": Decimal("21000"), "sort_order": 20},
                    {"name": "355 Diamonds", "provider_code": "FF355", "price": Decimal("52000"), "sort_order": 30},
                ],
            },
            {
                "name": "Pulsa Telkomsel",
                "slug": "pulsa-telkomsel",
                "description": "Isi ulang pulsa Telkomsel (demo).",
                "items": [
                    {"name": "Pulsa 10.000", "provider_code": "TSEL10", "price": Decimal("11000"), "sort_order": 10},
                    {"name": "Pulsa 25.000", "provider_code": "TSEL25", "price": Decimal("26000"), "sort_order": 20},
                    {"name": "Pulsa 50.000", "provider_code": "TSEL50", "price": Decimal("51000"), "sort_order": 30},
                ],
            },
        ]

        created_products = 0
        created_items = 0
        updated_items = 0

        for p in products:
            product, product_created = Product.objects.get_or_create(
                slug=p["slug"],
                defaults={
                    "name": p["name"],
                    "description": p["description"],
                    "is_active": True,
                },
            )

            # If already exists, we keep it active and update basic fields (demo-friendly)
            if not product_created:
                product.name = p["name"]
                product.description = p["description"]
                product.is_active = True
                product.save(update_fields=["name", "description", "is_active", "updated_at"])
            else:
                created_products += 1

            for item in p["items"]:
                obj, item_created = ProductItem.objects.get_or_create(
                    product=product,
                    provider_code=item["provider_code"],
                    defaults={
                        "name": item["name"],
                        "price": item["price"],
                        "is_active": True,
                        "sort_order": item["sort_order"],
                    },
                )

                if item_created:
                    created_items += 1
                else:
                    # keep demo data consistent on re-run
                    obj.name = item["name"]
                    obj.price = item["price"]
                    obj.is_active = True
                    obj.sort_order = item["sort_order"]
                    obj.save(update_fields=["name", "price", "is_active", "sort_order"])
                    updated_items += 1

        self.stdout.write(self.style.SUCCESS("Seed selesai."))
        self.stdout.write(f"- Product dibuat: {created_products}")
        self.stdout.write(f"- Item dibuat: {created_items}")
        self.stdout.write(f"- Item diupdate: {updated_items}")