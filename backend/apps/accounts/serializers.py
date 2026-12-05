"""Serializers for PARK HERE accounts, authentication, vehicles, and notifications."""

from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from apps.accounts.models import Notification, User, Vehicle


class UserProfileSerializer(serializers.ModelSerializer):
    """Read/update representation of a PARK HERE user profile."""

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "full_name",
            "phone",
            "role",
            "preferred_language",
            "date_joined",
        ]
        read_only_fields = ["id", "email", "role", "date_joined"]


class RegisterSerializer(serializers.ModelSerializer):
    """Register a new CUSTOMER or OWNER account (ADMIN self-registration is forbidden)."""

    password = serializers.CharField(write_only=True, min_length=8, style={"input_type": "password"})
    role = serializers.ChoiceField(
        choices=[(User.Role.CUSTOMER, "Customer"), (User.Role.OWNER, "Parking Owner")],
        default=User.Role.CUSTOMER,
    )

    class Meta:
        model = User
        fields = ["id", "email", "full_name", "phone", "role", "preferred_language", "password"]
        read_only_fields = ["id"]

    def validate_email(self, value: str) -> str:
        normalized = value.strip().lower()
        if User.objects.filter(email=normalized).exists():
            raise serializers.ValidationError("An account with this email already exists.")
        return normalized

    def validate_password(self, value: str) -> str:
        validate_password(value)
        return value

    def create(self, validated_data: dict) -> User:
        password = validated_data.pop("password")
        return User.objects.create_user(password=password, **validated_data)


class ParkHereTokenObtainPairSerializer(TokenObtainPairSerializer):
    """JWT login serializer returning access/refresh tokens plus sanitized user profile."""

    @classmethod
    def get_token(cls, user: User):
        token = super().get_token(user)
        token["role"] = user.role
        token["email"] = user.email
        return token

    def validate(self, attrs: dict) -> dict:
        if "email" in attrs and isinstance(attrs["email"], str):
            attrs["email"] = attrs["email"].strip().lower()
        data = super().validate(attrs)
        data["user"] = UserProfileSerializer(self.user).data
        return data


class LogoutSerializer(serializers.Serializer):
    """Refresh token payload for logout blacklisting."""

    refresh = serializers.CharField()


class ForgotPasswordSerializer(serializers.Serializer):
    """Request payload for forgot-password flow."""

    email = serializers.EmailField()


class ResetPasswordSerializer(serializers.Serializer):
    """Payload to reset password with an opaque reset token."""

    token = serializers.CharField()
    new_password = serializers.CharField(write_only=True, min_length=8, style={"input_type": "password"})

    def validate_new_password(self, value: str) -> str:
        validate_password(value)
        return value


class VehicleSerializer(serializers.ModelSerializer):
    """Serializer for customer-owned vehicles."""

    class Meta:
        model = Vehicle
        fields = ["id", "license_plate", "vehicle_type", "label", "is_default", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_license_plate(self, value: str) -> str:
        plate = value.strip().upper()
        if not plate:
            raise serializers.ValidationError("License plate cannot be empty.")
        request = self.context.get("request")
        if request and request.user.is_authenticated:
            qs = Vehicle.objects.filter(owner=request.user, license_plate=plate)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError("You have already registered this license plate.")
        return plate


class NotificationSerializer(serializers.ModelSerializer):
    """Serializer for user notifications."""

    class Meta:
        model = Notification
        fields = ["id", "title", "message", "notif_type", "is_read", "created_at"]
        read_only_fields = fields
