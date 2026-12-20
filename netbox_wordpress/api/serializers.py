# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import Any

from netbox.api.serializers import NetBoxModelSerializer
from rest_framework import serializers

from ..models import (
    WordPressConstant,
    WordPressContentDirectory,
    WordPressMuPlugin,
    WordPressOption,
    WordPressPlugin,
    WordPressSite,
    WordPressTheme,
)


class WordPressSiteSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(view_name="plugins-api:netbox_wordpress-api:wordpresssite-detail")

    class Meta:
        model: type[WordPressSite] = WordPressSite
        fields: tuple[str, ...] = (
            "id",
            "url",
            "display",
            "name",
            "device",
            "virtual_machine",
            "service_instance",
            "object_cache_instance",
            "site_url",
            "wp_version",
            "table_prefix",
            "is_multisite",
            "install_path",
            "database",
            "db_user",
            "fpm_profile",
            "wp_memory_limit",
            "prod_hardening",
            "safe_opt",
            "login_slug",
            "trusted_proxies",
            "enable_hsts",
            "salt_ref",
            "site_icon_url",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: tuple[str, ...] = ("id", "url", "display", "name", "site_url")


class WordPressConstantSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_wordpress-api:wordpressconstant-detail"
    )
    site: WordPressSiteSerializer = WordPressSiteSerializer(nested=True)

    class Meta:
        model: type[WordPressConstant] = WordPressConstant
        fields: tuple[str, ...] = (
            "id",
            "url",
            "display",
            "site",
            "name",
            "value",
            "value_type",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: tuple[str, ...] = ("id", "url", "display", "name", "value")


class WordPressOptionSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(view_name="plugins-api:netbox_wordpress-api:wordpressoption-detail")
    site: WordPressSiteSerializer = WordPressSiteSerializer(nested=True)

    class Meta:
        model: type[WordPressOption] = WordPressOption
        fields: tuple[str, ...] = (
            "id",
            "url",
            "display",
            "site",
            "name",
            "key_path",
            "value",
            "value_format",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: tuple[str, ...] = ("id", "url", "display", "name", "key_path", "value")


class WordPressPluginSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(view_name="plugins-api:netbox_wordpress-api:wordpressplugin-detail")
    site: WordPressSiteSerializer = WordPressSiteSerializer(nested=True)

    class Meta:
        model: type[WordPressPlugin] = WordPressPlugin
        fields: tuple[str, ...] = (
            "id",
            "url",
            "display",
            "site",
            "slug",
            "version",
            "state",
            "source",
            "source_url",
            "repository",
            "commit",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: tuple[str, ...] = ("id", "url", "display", "slug", "version")


class WordPressMuPluginSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_wordpress-api:wordpressmuplugin-detail"
    )
    site: WordPressSiteSerializer = WordPressSiteSerializer(nested=True)

    class Meta:
        model: type[WordPressMuPlugin] = WordPressMuPlugin
        fields: tuple[str, ...] = (
            "id",
            "url",
            "display",
            "site",
            "name",
            "repository",
            "commit",
            "source_path",
            "sha256",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: tuple[str, ...] = ("id", "url", "display", "name", "commit", "sha256")


class WordPressThemeSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(view_name="plugins-api:netbox_wordpress-api:wordpresstheme-detail")
    site: WordPressSiteSerializer = WordPressSiteSerializer(nested=True)

    class Meta:
        model: type[WordPressTheme] = WordPressTheme
        fields: tuple[str, ...] = (
            "id",
            "url",
            "display",
            "site",
            "slug",
            "version",
            "state",
            "source",
            "source_url",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: tuple[str, ...] = ("id", "url", "display", "slug", "version")


class WordPressContentDirectorySerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_wordpress-api:wordpresscontentdirectory-detail"
    )
    site: WordPressSiteSerializer = WordPressSiteSerializer(nested=True)

    class Meta:
        model: type[WordPressContentDirectory] = WordPressContentDirectory
        fields: tuple[str, ...] = (
            "id",
            "url",
            "display",
            "site",
            "content_dir",
            "uploads_dir",
            "target_content_dir",
            "content_url",
            "relocation_state",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: tuple[str, ...] = ("id", "url", "display", "site", "content_dir")
