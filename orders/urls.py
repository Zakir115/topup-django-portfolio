from django.urls import path
from . import views

app_name = "orders"

urlpatterns = [
    path("check/", views.order_check, name="order_check"),
    path("", views.order_list, name="order_list"),
    path("checkout/<int:item_id>/", views.checkout, name="checkout"),
    path("<uuid:code>/", views.order_detail, name="order_detail"),
]