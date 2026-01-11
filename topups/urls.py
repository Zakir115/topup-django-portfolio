from django.urls import path
from . import views

app_name = "topups"

urlpatterns = [
    path("<uuid:topup_id>/", views.topup_detail, name="topup_detail"),
    path("mock/<uuid:topup_id>/", views.mock_provider, name="mock_provider"),
]