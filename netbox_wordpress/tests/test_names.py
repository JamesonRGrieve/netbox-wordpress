# SPDX-License-Identifier: AGPL-3.0-or-later
"""Model names as the menu and page titles show them."""

from __future__ import annotations

from importlib import import_module
from typing import Any

_models: Any = import_module("netbox_wordpress.models")
_TestCase: Any = import_module("django.test").SimpleTestCase


class ModelNamesTest(_TestCase):
    def test_plural(self) -> None:
        self.assertEqual(
            str(_models.WordPressContentDirectory._meta.verbose_name_plural), "WordPress Content Directories"
        )
