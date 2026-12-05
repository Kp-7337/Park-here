"""Enable PostgreSQL btree_gist extension for slot overlap exclusion constraints."""

from django.contrib.postgres.operations import BtreeGistExtension
from django.db import migrations


class Migration(migrations.Migration):
    """Ensure btree_gist is installed on the target and test databases."""

    dependencies = [
        ("accounts", "0001_initial"),
    ]

    operations = [
        BtreeGistExtension(),
    ]
