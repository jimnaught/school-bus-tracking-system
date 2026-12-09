from django.urls import path

from .views import dashboard, transport_reports


app_name = "reports"


urlpatterns = [
    path("", dashboard, name="dashboard"),
    path(
        "reports/",
        transport_reports,
        name="transport_reports"
    ),
]