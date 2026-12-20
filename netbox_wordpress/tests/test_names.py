# SPDX-License-Identifier: AGPL-3.0-or-later
"""Model names as the menu and page titles show them."""

from __future__ import annotations

from django.test import SimpleTestCase

from netbox_wordpress.models import WordPressContentDirectory


class ModelNamesTest(SimpleTestCase):
    def test_plural(self) -> None:
        self.assertEqual(str(WordPressContentDirectory._meta.verbose_name_plural), "WordPress Content Directories")
