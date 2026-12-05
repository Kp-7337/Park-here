"""URL routes for PARK HERE accounts app."""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.accounts.views import (
    AdminUserListView,
    ForgotPasswordView,
    LoginView,
    LogoutView,
    MeView,
    NotificationViewSet,
    RefreshView,
    RegisterView,
    ResetPasswordView,
    VehicleViewSet,
)

router = DefaultRouter()
router.register("vehicles", VehicleViewSet, basename="vehicle")
router.register("notifications", NotificationViewSet, basename="notification")

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="auth-register"),
    path("auth/login/", LoginView.as_view(), name="auth-login"),
    path("auth/refresh/", RefreshView.as_view(), name="auth-refresh"),
    path("auth/logout/", LogoutView.as_view(), name="auth-logout"),
    path("auth/forgot-password/", ForgotPasswordView.as_view(), name="auth-forgot-password"),
    path("auth/reset-password/", ResetPasswordView.as_view(), name="auth-reset-password"),
    path("me/", MeView.as_view(), name="me"),
    path("admin/users/", AdminUserListView.as_view(), name="admin-users-list"),
    path("", include(router.urls)),
]
