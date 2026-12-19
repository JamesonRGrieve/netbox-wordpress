# SPDX-License-Identifier: AGPL-3.0-or-later
from django.db import migrations


class Migration(migrations.Migration):
    dependencies = (("netbox_wordpress", "0005_plugin_theme_premium_source"),)

    operations = (
        migrations.AlterModelOptions(
            name="wordpresscontentdirectory",
            options={"ordering": ["site"], "verbose_name": "WordPress Content Directory", "verbose_name_plural": "WordPress Content Directories"},
        ),
    )
