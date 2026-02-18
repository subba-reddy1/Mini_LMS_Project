from django.urls import path
from .views import CustomLoginView, dashboard_view, logout_view

urlpatterns = [
    path("login/", CustomLoginView.as_view(), name="login"),
    path("dashboard/", dashboard_view, name="dashboard"),
    path("logout/", logout_view, name="logout"),
]
