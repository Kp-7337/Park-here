"""AppConfig for accounts."""

from django.apps import AppConfig


class AccountsConfig(AppConfig):
    """Configuration for PARK HERE accounts app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.accounts"
    verbose_name = "PARK HERE Accounts"
