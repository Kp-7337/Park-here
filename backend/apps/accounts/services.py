"""Account and password-reset domain services for PARK HERE."""

from __future__ import annotations

import hashlib
import secrets
from datetime import timedelta

from django.conf import settings
from django.core.mail import send_mail
from django.db import transaction
from django.utils import timezone

from apps.accounts.models import PasswordResetToken, User


def _hash_token(raw_token: str) -> str:
    """Return SHA-256 hex digest of an opaque token."""
    return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()


def issue_password_reset(email: str) -> None:
    """Issue a one-time password reset token if a matching active user exists."""
    normalized = email.strip().lower()
    user = User.objects.filter(email=normalized, is_active=True).first()
    if user is None:
        return

    raw_token = secrets.token_urlsafe(32)
    token_hash = _hash_token(raw_token)
    expires_at = timezone.now() + timedelta(minutes=30)

    with transaction.atomic():
        PasswordResetToken.objects.filter(user=user, used_at__isnull=True).update(used_at=timezone.now())
        PasswordResetToken.objects.create(user=user, token_hash=token_hash, expires_at=expires_at)

    reset_url = f"{settings.FRONTEND_URL.rstrip('/')}/auth/reset-password?token={raw_token}"
    send_mail(
        subject="PARK HERE — Reset Your Password",
        message=(
            f"Hello {user.full_name or user.email},\n\n"
            f"Use the link below within 30 minutes to reset your PARK HERE password:\n{reset_url}\n\n"
            "If you did not request this, you can safely ignore this message."
        ),
        from_email="no-reply@parkhere.local",
        recipient_list=[user.email],
        fail_silently=True,
    )


def complete_password_reset(raw_token: str, new_password: str) -> bool:
    """Validate token and update user password atomically. Returns True on success."""
    token_hash = _hash_token(raw_token.strip())
    with transaction.atomic():
        token_obj = (
            PasswordResetToken.objects.select_for_update()
            .select_related("user")
            .filter(token_hash=token_hash)
            .first()
        )
        if token_obj is None or not token_obj.is_valid() or not token_obj.user.is_active:
            return False

        user = token_obj.user
        user.set_password(new_password)
        user.save(update_fields=["password"])
        token_obj.used_at = timezone.now()
        token_obj.save(update_fields=["used_at"])
        return True
