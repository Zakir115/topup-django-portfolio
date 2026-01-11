from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("payments/", include("payments.urls")),
    path("topups/", include("topups.urls")),
    path("orders/", include("orders.urls")),
    path("products/", include("catalog.urls")),
    path("", include("core.urls")),
]