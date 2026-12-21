# SPDX-License-Identifier: AGPL-3.0-or-later
"""Global search: NetBox's search box finds these records by name first, then by their other text."""

from __future__ import annotations

from netbox.search import SearchIndex

from .models import (
    WordPressConstant,
    WordPressMuPlugin,
    WordPressOption,
    WordPressPlugin,
    WordPressSite,
    WordPressTheme,
)


class WordPressConstantIndex(SearchIndex):
    model = WordPressConstant
    fields: tuple[tuple[str, int], ...] = (("name", 100),)
    display_attrs: tuple[str, ...] = ()


class WordPressMuPluginIndex(SearchIndex):
    model = WordPressMuPlugin
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class WordPressOptionIndex(SearchIndex):
    model = WordPressOption
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("key_path", 150))
    display_attrs: tuple[str, ...] = ()


class WordPressPluginIndex(SearchIndex):
    model = WordPressPlugin
    fields: tuple[tuple[str, int], ...] = (("slug", 100),)
    display_attrs: tuple[str, ...] = ()


class WordPressSiteIndex(SearchIndex):
    model = WordPressSite
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("site_url", 150))
    display_attrs: tuple[str, ...] = ()


class WordPressThemeIndex(SearchIndex):
    model = WordPressTheme
    fields: tuple[tuple[str, int], ...] = (("slug", 100),)
    display_attrs: tuple[str, ...] = ()


indexes: tuple[type[SearchIndex], ...] = (
    WordPressConstantIndex,
    WordPressMuPluginIndex,
    WordPressOptionIndex,
    WordPressPluginIndex,
    WordPressSiteIndex,
    WordPressThemeIndex,
)
