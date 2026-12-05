"""Phase 1 tests: authentication, JWT, Argon2, password reset, roles, vehicles, notifications, and OpenAPI."""

from __future__ import annotations

import re
from datetime import timedelta
from pathlib import Path

import pytest
from django.core import mail
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APIClient

from apps.accounts.models import Notification, PasswordResetToken, User, Vehicle

pytestmark = pytest.mark.django_db


def _auth_client(user: User) -> APIClient:
    client = APIClient()
    client.force_authenticate(user=user)
    return client


def test_health_and_openapi_docs(client):
    health = client.get("/api/health/")
    assert health.status_code == 200
    assert health.json() == {"service": "PARK HERE", "status": "ok"}

    schema = client.get("/api/schema/")
    assert schema.status_code == 200
    assert b"PARK HERE API" in schema.content

    docs = client.get("/api/docs/")
    assert docs.status_code == 200


def test_register_customer_and_owner_with_argon2_and_block_admin_self_signup():
    client = APIClient()

    res_cust = client.post(
        "/api/v1/auth/register/",
        {
            "email": "Customer1@Example.com",
            "full_name": "Riya Shah",
            "phone": "9876543210",
            "role": "CUSTOMER",
            "preferred_language": "gu",
            "password": "StrongPassword!123",
        },
        format="json",
    )
    assert res_cust.status_code == status.HTTP_201_CREATED
    assert res_cust.data["user"]["email"] == "customer1@example.com"
    assert res_cust.data["user"]["role"] == "CUSTOMER"
    assert "access" in res_cust.data and "refresh" in res_cust.data

    user = User.objects.get(email="customer1@example.com")
    assert user.password.startswith("argon2$")

    res_owner = client.post(
        "/api/v1/auth/register/",
        {
            "email": "owner1@example.com",
            "full_name": "City Garage Ops",
            "role": "OWNER",
            "password": "StrongPassword!123",
        },
        format="json",
    )
    assert res_owner.status_code == status.HTTP_201_CREATED
    assert res_owner.data["user"]["role"] == "OWNER"

    res_admin = client.post(
        "/api/v1/auth/register/",
        {
            "email": "hacker@example.com",
            "full_name": "Bad Actor",
            "role": "ADMIN",
            "password": "StrongPassword!123",
        },
        format="json",
    )
    assert res_admin.status_code == status.HTTP_400_BAD_REQUEST
    assert not User.objects.filter(email="hacker@example.com").exists()


def test_login_refresh_and_logout_blacklist():
    User.objects.create_user(
        email="driver@parkhere.io",
        password="StrongPassword!123",
        full_name="Driver One",
        role=User.Role.CUSTOMER,
    )
    client = APIClient()

    bad = client.post(
        "/api/v1/auth/login/",
        {"email": "driver@parkhere.io", "password": "WrongPassword!"},
        format="json",
    )
    assert bad.status_code == status.HTTP_401_UNAUTHORIZED

    login = client.post(
        "/api/v1/auth/login/",
        {"email": "DRIVER@parkhere.io", "password": "StrongPassword!123"},
        format="json",
    )
    assert login.status_code == status.HTTP_200_OK
    assert login.data["user"]["email"] == "driver@parkhere.io"
    access = login.data["access"]
    refresh = login.data["refresh"]

    client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")
    me = client.get("/api/v1/me/")
    assert me.status_code == status.HTTP_200_OK
    assert me.data["email"] == "driver@parkhere.io"

    refreshed = client.post("/api/v1/auth/refresh/", {"refresh": refresh}, format="json")
    assert refreshed.status_code == status.HTTP_200_OK
    new_refresh = refreshed.data["refresh"]

    logout = client.post("/api/v1/auth/logout/", {"refresh": new_refresh}, format="json")
    assert logout.status_code == status.HTTP_200_OK

    reuse = client.post("/api/v1/auth/refresh/", {"refresh": new_refresh}, format="json")
    assert reuse.status_code == status.HTTP_401_UNAUTHORIZED


def test_forgot_and_reset_password_flow():
    user = User.objects.create_user(
        email="resetme@parkhere.io",
        password="OldPassword!123",
        full_name="Reset User",
    )
    client = APIClient()

    # Unknown email still returns generic 200 without sending email
    unknown = client.post("/api/v1/auth/forgot-password/", {"email": "nobody@parkhere.io"}, format="json")
    assert unknown.status_code == status.HTTP_200_OK
    assert len(mail.outbox) == 0

    known = client.post("/api/v1/auth/forgot-password/", {"email": "resetme@parkhere.io"}, format="json")
    assert known.status_code == status.HTTP_200_OK
    assert len(mail.outbox) == 1

    match = re.search(r"token=([A-Za-z0-9_\-]+)", mail.outbox[0].body)
    assert match is not None
    raw_token = match.group(1)

    reset = client.post(
        "/api/v1/auth/reset-password/",
        {"token": raw_token, "new_password": "BrandNewPassword!456"},
        format="json",
    )
    assert reset.status_code == status.HTTP_200_OK

    # Reuse of same token must fail
    reuse = client.post(
        "/api/v1/auth/reset-password/",
        {"token": raw_token, "new_password": "AnotherPassword!789"},
        format="json",
    )
    assert reuse.status_code == status.HTTP_400_BAD_REQUEST

    user.refresh_from_db()
    assert user.check_password("BrandNewPassword!456")

    # Expired token fails
    token_obj = PasswordResetToken.objects.create(
        user=user,
        token_hash="a" * 64,
        expires_at=timezone.now() - timedelta(minutes=1),
    )
    assert not token_obj.is_valid()


def test_profile_cannot_escalate_role_and_admin_endpoint_enforces_rbac():
    customer = User.objects.create_user(email="c1@parkhere.io", password="StrongPassword!123", full_name="C1")
    owner = User.objects.create_user(
        email="o1@parkhere.io", password="StrongPassword!123", full_name="O1", role=User.Role.OWNER
    )
    admin = User.objects.create_superuser(email="admin@parkhere.io", password="StrongPassword!123")

    c_client = _auth_client(customer)
    patch = c_client.patch(
        "/api/v1/me/",
        {"full_name": "C1 Updated", "role": "ADMIN", "preferred_language": "gu"},
        format="json",
    )
    assert patch.status_code == status.HTTP_200_OK
    customer.refresh_from_db()
    assert customer.full_name == "C1 Updated"
    assert customer.preferred_language == "gu"
    assert customer.role == User.Role.CUSTOMER

    assert APIClient().get("/api/v1/admin/users/").status_code == status.HTTP_401_UNAUTHORIZED
    assert c_client.get("/api/v1/admin/users/").status_code == status.HTTP_403_FORBIDDEN
    assert _auth_client(owner).get("/api/v1/admin/users/").status_code == status.HTTP_403_FORBIDDEN

    admin_res = _auth_client(admin).get("/api/v1/admin/users/")
    assert admin_res.status_code == status.HTTP_200_OK
    assert admin_res.data["count"] == 3


def test_vehicle_and_notification_isolation_between_users():
    u1 = User.objects.create_user(email="u1@parkhere.io", password="StrongPassword!123", full_name="U1")
    u2 = User.objects.create_user(email="u2@parkhere.io", password="StrongPassword!123", full_name="U2")

    c1 = _auth_client(u1)
    c2 = _auth_client(u2)

    created = c1.post(
        "/api/v1/vehicles/",
        {"license_plate": "gj-01-ab-1234", "vehicle_type": "EV", "label": "Daily EV", "is_default": True},
        format="json",
    )
    assert created.status_code == status.HTTP_201_CREATED
    assert created.data["license_plate"] == "GJ-01-AB-1234"
    veh_id = created.data["id"]

    # Cross-user access must fail
    assert c2.get(f"/api/v1/vehicles/{veh_id}/").status_code == status.HTTP_404_NOT_FOUND
    assert c2.delete(f"/api/v1/vehicles/{veh_id}/").status_code == status.HTTP_404_NOT_FOUND
    assert Vehicle.objects.filter(id=veh_id).exists()

    # Notifications scoped to owner
    n1 = Notification.objects.create(user=u1, title="Welcome", message="Ready to park smart.")
    Notification.objects.create(user=u2, title="Other", message="Private")

    list_res = c1.get("/api/v1/notifications/")
    assert list_res.status_code == status.HTTP_200_OK
    assert list_res.data["count"] == 1

    assert c2.post(f"/api/v1/notifications/{n1.id}/read/").status_code == status.HTTP_404_NOT_FOUND
    mark = c1.post(f"/api/v1/notifications/{n1.id}/read/")
    assert mark.status_code == status.HTTP_200_OK
    assert mark.data["is_read"] is True


def test_no_academic_branding_in_backend_code():
    backend_root = Path(__file__).resolve().parent.parent
    forbidden_terms = ["mit-adt", "gujarat technological", "adt26comm", "26mcac102", "pallavi gaikwad"]
    for py_file in list((backend_root / "config").rglob("*.py")) + list((backend_root / "apps").rglob("*.py")):
        content = py_file.read_text(encoding="utf-8").lower()
        for term in forbidden_terms:
            assert term not in content, f"Forbidden academic term '{term}' found in {py_file}"
