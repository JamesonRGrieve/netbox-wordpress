# SPDX-License-Identifier: AGPL-3.0-or-later
# Hand-authored (NetBox disables makemigrations in production). Verify with:
#   python manage.py makemigrations netbox_wordpress --check --dry-run
# Adds the "premium" source (adopt-only: never fetched by the pipeline). Choices only; no data change.
from __future__ import annotations

from typing import TYPE_CHECKING

from django.db import migrations, models

if TYPE_CHECKING:
    from django.db.migrations.operations.base import Operation

SOURCE_CHOICES = [
    ("wporg", "WordPress.org"),
    ("url", "URL"),
    ("zip", "ZIP upload"),
    ("forgejo", "Forgejo (pinned commit)"),
    ("premium", "Premium / not on WordPress.org (adopt only)"),
]


class Migration(migrations.Migration):
    dependencies: list[tuple[str, str]] = [
        ("netbox_wordpress", "0004_wordpressplugin_forgejo_source"),
    ]
    operations: list[Operation] = [
        migrations.AlterField(
            model_name="wordpressplugin",
            name="source",
            field=models.CharField(choices=SOURCE_CHOICES, default="wporg", max_length=8),
        ),
        migrations.AlterField(
            model_name="wordpresstheme",
            name="source",
            field=models.CharField(choices=SOURCE_CHOICES, default="wporg", max_length=8),
        ),
    ]
