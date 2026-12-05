"""Role-based DRF permission classes for PARK HERE."""

from rest_framework.permissions import BasePermission

from apps.accounts.models import User


class IsCustomer(BasePermission):
    """Allow access only to authenticated CUSTOMER users."""

    def has_permission(self, request, view) -> bool:
        return bool(request.user and request.user.is_authenticated and request.user.role == User.Role.CUSTOMER)


class IsOwner(BasePermission):
    """Allow access only to authenticated OWNER users."""

    def has_permission(self, request, view) -> bool:
        return bool(request.user and request.user.is_authenticated and request.user.role == User.Role.OWNER)


class IsAdmin(BasePermission):
    """Allow access only to authenticated Super Admin (ADMIN) users."""

    def has_permission(self, request, view) -> bool:
        return bool(request.user and request.user.is_authenticated and request.user.role == User.Role.ADMIN)


class IsOwnerOrAdmin(BasePermission):
    """Allow access to authenticated OWNER or ADMIN users."""

    def has_permission(self, request, view) -> bool:
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role in {User.Role.OWNER, User.Role.ADMIN}
        )
