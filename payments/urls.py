from django.urls import path
from . import views

app_name = "payments"

urlpatterns = [
    path("create/<uuid:order_code>/", views.create_payment, name="create_payment"),
    path("<uuid:payment_id>/", views.payment_detail, name="payment_detail"),
    path("mock/<uuid:payment_id>/", views.mock_gateway, name="mock_gateway"),
    path("mock/webhook/", views.mock_webhook, name="mock_webhook"),
]