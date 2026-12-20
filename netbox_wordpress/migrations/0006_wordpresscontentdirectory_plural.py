# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import TYPE_CHECKING

from django.db import migrations

if TYPE_CHECKING:
    from django.db.migrations.operations.base import Operation


class Migration(migrations.Migration):
    dependencies: list[tuple[str, str]] = [("netbox_wordpress", "0005_plugin_theme_premium_source"),]

    operations: list[Operation] = [
        migrations.AlterModelOptions(
            name="wordpresscontentdirectory",
            options={"ordering": ["site"], "verbose_name": "WordPress Content Directory", "verbose_name_plural": "WordPress Content Directories"},
        ),
    ]
