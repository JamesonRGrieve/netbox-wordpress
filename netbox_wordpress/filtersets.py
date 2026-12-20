# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import TYPE_CHECKING

import django_filters
from dcim.models import Device
from django.db.models import Q
from netbox.filtersets import NetBoxModelFilterSet
from netbox_database.models import Database, DatabaseUser
from netbox_services.models import ServiceInstance
from netbox_services.orm import all_of
from virtualization.models import VirtualMachine

from .choices import (
    FPMProfileChoices,
    PluginSourceChoices,
    PluginStateChoices,
    RelocationStateChoices,
    WPConstantTypeChoices,
    WPOptionFormatChoices,
)
from .models import (
    WordPressConstant,
    WordPressContentDirectory,
    WordPressMuPlugin,
    WordPressOption,
    WordPressPlugin,
    WordPressSite,
    WordPressTheme,
)

if TYPE_CHECKING:
    from django.db.models import QuerySet

# Explicit FK filters: django-filter does NOT derive `<fk>_id` from a bare FK in Meta.fields,
# so `?site_id=` would be silently ignored. NetBox convention is `<fk>_id` (by PK).


class _SiteFilterMixin(NetBoxModelFilterSet):
    site_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="site", queryset=all_of(WordPressSite), label="Site (ID)"
    )
    site: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="site__name",
        to_field_name="name",
        queryset=all_of(WordPressSite),
        label="Site (name)",
    )


class WordPressSiteFilterSet(NetBoxModelFilterSet):
    fpm_profile: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=FPMProfileChoices)
    # Explicit FK-by-PK filters (django-filter does not derive `<fk>_id` from a bare FK).
    device_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="device", queryset=all_of(Device), label="Device (ID)"
    )
    virtual_machine_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="virtual_machine", queryset=all_of(VirtualMachine), label="Virtual Machine (ID)"
    )
    service_instance_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="service_instance", queryset=all_of(ServiceInstance), label="Service Instance (ID)"
    )
    object_cache_instance_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="object_cache_instance", queryset=all_of(ServiceInstance), label="Object Cache Instance (ID)"
    )
    database_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="database", queryset=all_of(Database), label="Database (ID)"
    )
    db_user_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="db_user", queryset=all_of(DatabaseUser), label="DB User (ID)"
    )

    class Meta:
        model: type[WordPressSite] = WordPressSite
        fields: tuple[str, ...] = (
            "id",
            "name",
            "site_url",
            "wp_version",
            "table_prefix",
            "is_multisite",
            "install_path",
            "wp_memory_limit",
            "prod_hardening",
            "safe_opt",
            "login_slug",
            "trusted_proxies",
            "enable_hsts",
            "salt_ref",
            "site_icon_url",
        )

    def search(self, queryset: QuerySet[WordPressSite], name: str, value: str) -> QuerySet[WordPressSite]:
        return queryset.filter(Q(name__icontains=value) | Q(site_url__icontains=value) | Q(wp_version__icontains=value))


class WordPressConstantFilterSet(_SiteFilterMixin):
    value_type: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=WPConstantTypeChoices)

    class Meta:
        model: type[WordPressConstant] = WordPressConstant
        fields: tuple[str, ...] = ("id", "name", "value")

    def search(self, queryset: QuerySet[WordPressConstant], name: str, value: str) -> QuerySet[WordPressConstant]:
        return queryset.filter(Q(name__icontains=value) | Q(value__icontains=value))


class WordPressOptionFilterSet(_SiteFilterMixin):
    value_format: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(
        choices=WPOptionFormatChoices
    )

    class Meta:
        model: type[WordPressOption] = WordPressOption
        fields: tuple[str, ...] = ("id", "name", "key_path")

    def search(self, queryset: QuerySet[WordPressOption], name: str, value: str) -> QuerySet[WordPressOption]:
        return queryset.filter(Q(name__icontains=value) | Q(key_path__icontains=value) | Q(value__icontains=value))


class WordPressPluginFilterSet(_SiteFilterMixin):
    source: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=PluginSourceChoices)
    state: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=PluginStateChoices)

    class Meta:
        model: type[WordPressPlugin] = WordPressPlugin
        fields: tuple[str, ...] = ("id", "slug", "version", "state", "source_url", "repository", "commit")

    def search(self, queryset: QuerySet[WordPressPlugin], name: str, value: str) -> QuerySet[WordPressPlugin]:
        return queryset.filter(Q(slug__icontains=value) | Q(version__icontains=value) | Q(repository__icontains=value))


class WordPressMuPluginFilterSet(_SiteFilterMixin):
    class Meta:
        model: type[WordPressMuPlugin] = WordPressMuPlugin
        fields: tuple[str, ...] = ("id", "name", "repository", "commit", "source_path", "sha256")

    def search(self, queryset: QuerySet[WordPressMuPlugin], name: str, value: str) -> QuerySet[WordPressMuPlugin]:
        return queryset.filter(
            Q(name__icontains=value)
            | Q(repository__icontains=value)
            | Q(source_path__icontains=value)
            | Q(description__icontains=value)
        )


class WordPressThemeFilterSet(_SiteFilterMixin):
    source: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=PluginSourceChoices)
    state: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=PluginStateChoices)

    class Meta:
        model: type[WordPressTheme] = WordPressTheme
        fields: tuple[str, ...] = ("id", "slug", "version", "state", "source_url")

    def search(self, queryset: QuerySet[WordPressTheme], name: str, value: str) -> QuerySet[WordPressTheme]:
        return queryset.filter(Q(slug__icontains=value) | Q(version__icontains=value))


class WordPressContentDirectoryFilterSet(_SiteFilterMixin):
    relocation_state: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(
        choices=RelocationStateChoices
    )

    class Meta:
        model: type[WordPressContentDirectory] = WordPressContentDirectory
        fields: tuple[str, ...] = ("id", "content_dir", "uploads_dir", "target_content_dir", "content_url")

    def search(
        self, queryset: QuerySet[WordPressContentDirectory], name: str, value: str
    ) -> QuerySet[WordPressContentDirectory]:
        return queryset.filter(Q(content_dir__icontains=value) | Q(target_content_dir__icontains=value))
