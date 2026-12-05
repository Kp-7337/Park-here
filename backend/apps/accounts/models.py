"""User, Vehicle, Notification, and PasswordResetToken models for PARK HERE."""

from __future__ import annotations

import uuid

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from django.utils import timezone


class UserManager(BaseUserManager["User"]):
    """Custom manager using email as the unique login identifier."""

    def create_user(
        self,
        email: str,
        password: str | None = None,
        full_name: str = "",
        **extra_fields,
    ) -> User:
        """Create and save a regular PARK HERE user."""
        if not email:
            raise ValueError("An email address is required.")
        normalized_email = self.normalize_email(email).lower()
        user = self.model(
            email=normalized_email,
            full_name=full_name.strip(),
            **extra_fields,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(
        self,
        email: str,
        password: str | None = None,
        full_name: str = "Platform Administrator",
        **extra_fields,
    ) -> User:
        """Create and save a Super Admin user."""
        extra_fields.setdefault("role", User.Role.ADMIN)
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("role") != User.Role.ADMIN:
            raise ValueError("Superuser must have role=ADMIN.")
        return self.create_user(email=email, password=password, full_name=full_name, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    """Custom user model supporting CUSTOMER, OWNER, and ADMIN roles."""

    class Role(models.TextChoices):
        CUSTOMER = "CUSTOMER", "Customer"
        OWNER = "OWNER", "Parking Owner"
        ADMIN = "ADMIN", "Super Admin"

    class Language(models.TextChoices):
        EN = "en", "English"
        GU = "gu", "Gujarati"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True, max_length=254)
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20, blank=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CUSTOMER, db_index=True)
    preferred_language = models.CharField(max_length=5, choices=Language.choices, default=Language.EN)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["full_name"]

    class Meta:
        ordering = ["-date_joined"]

    def __str__(self) -> str:
        return f"{self.email} ({self.role})"


class PasswordResetToken(models.Model):
    """Hashed one-time token for password reset requests."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="password_reset_tokens")
    token_hash = models.CharField(max_length=64, unique=True)
    expires_at = models.DateTimeField()
    used_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def is_valid(self) -> bool:
        """Return True if token has not been used and has not expired."""
        return self.used_at is None and self.expires_at > timezone.now()


class Vehicle(models.Model):
    """Customer-registered vehicle used for reservations."""

    class VehicleType(models.TextChoices):
        TWO_WHEELER = "TWO_WHEELER", "Two-Wheeler"
        SEDAN = "SEDAN", "Sedan"
        SUV = "SUV", "SUV"
        EV = "EV", "Electric Vehicle"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="vehicles")
    license_plate = models.CharField(max_length=32)
    vehicle_type = models.CharField(max_length=20, choices=VehicleType.choices, default=VehicleType.SEDAN)
    label = models.CharField(max_length=60, blank=True)
    is_default = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-is_default", "-created_at"]
        constraints = [
            models.UniqueConstraint(fields=["owner", "license_plate"], name="uniq_vehicle_plate_per_owner"),
        ]

    def save(self, *args, **kwargs) -> None:
        self.license_plate = self.license_plate.strip().upper()
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.license_plate} ({self.vehicle_type})"


class Notification(models.Model):
    """In-app notification delivered to a PARK HERE user."""

    class NotifType(models.TextChoices):
        INFO = "INFO", "Info"
        BOOKING = "BOOKING", "Booking"
        PAYMENT = "PAYMENT", "Payment"
        QUEUE = "QUEUE", "Queue"
        SYSTEM = "SYSTEM", "System"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notifications")
    title = models.CharField(max_length=160)
    message = models.TextField()
    notif_type = models.CharField(max_length=20, choices=NotifType.choices, default=NotifType.INFO)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"[{self.notif_type}] {self.title}"
