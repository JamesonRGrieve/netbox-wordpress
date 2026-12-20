# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from netbox.api.viewsets import NetBoxModelViewSet
from rest_framework.serializers import BaseSerializer

from .. import filtersets
from ..models import (
    WordPressConstant,
    WordPressContentDirectory,
    WordPressMuPlugin,
    WordPressOption,
    WordPressPlugin,
    WordPressSite,
    WordPressTheme,
)
from .serializers import (
    WordPressConstantSerializer,
    WordPressContentDirectorySerializer,
    WordPressMuPluginSerializer,
    WordPressOptionSerializer,
    WordPressPluginSerializer,
    WordPressSiteSerializer,
    WordPressThemeSerializer,
)


class WordPressSiteViewSet(NetBoxModelViewSet):
    queryset = WordPressSite.objects.prefetch_related(
        "device",
        "virtual_machine",
        "service_instance",
        "object_cache_instance",
        "database",
        "db_user",
        "tags",
    )
    serializer_class: type[BaseSerializer] | None = WordPressSiteSerializer
    filterset_class: type[filtersets.WordPressSiteFilterSet] = filtersets.WordPressSiteFilterSet


class WordPressConstantViewSet(NetBoxModelViewSet):
    queryset = WordPressConstant.objects.prefetch_related("site", "tags")
    serializer_class: type[BaseSerializer] | None = WordPressConstantSerializer
    filterset_class: type[filtersets.WordPressConstantFilterSet] = filtersets.WordPressConstantFilterSet


class WordPressOptionViewSet(NetBoxModelViewSet):
    queryset = WordPressOption.objects.prefetch_related("site", "tags")
    serializer_class: type[BaseSerializer] | None = WordPressOptionSerializer
    filterset_class: type[filtersets.WordPressOptionFilterSet] = filtersets.WordPressOptionFilterSet


class WordPressPluginViewSet(NetBoxModelViewSet):
    queryset = WordPressPlugin.objects.prefetch_related("site", "tags")
    serializer_class: type[BaseSerializer] | None = WordPressPluginSerializer
    filterset_class: type[filtersets.WordPressPluginFilterSet] = filtersets.WordPressPluginFilterSet


class WordPressMuPluginViewSet(NetBoxModelViewSet):
    queryset = WordPressMuPlugin.objects.prefetch_related("site", "tags")
    serializer_class: type[BaseSerializer] | None = WordPressMuPluginSerializer
    filterset_class: type[filtersets.WordPressMuPluginFilterSet] = filtersets.WordPressMuPluginFilterSet


class WordPressThemeViewSet(NetBoxModelViewSet):
    queryset = WordPressTheme.objects.prefetch_related("site", "tags")
    serializer_class: type[BaseSerializer] | None = WordPressThemeSerializer
    filterset_class: type[filtersets.WordPressThemeFilterSet] = filtersets.WordPressThemeFilterSet


class WordPressContentDirectoryViewSet(NetBoxModelViewSet):
    queryset = WordPressContentDirectory.objects.prefetch_related("site", "tags")
    serializer_class: type[BaseSerializer] | None = WordPressContentDirectorySerializer
    filterset_class: type[filtersets.WordPressContentDirectoryFilterSet] = filtersets.WordPressContentDirectoryFilterSet
