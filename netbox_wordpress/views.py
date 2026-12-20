# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import TYPE_CHECKING

from netbox.views import generic

from . import filtersets, forms, models, tables
from .detail import GenericDetailView

if TYPE_CHECKING:
    from django.db.models import QuerySet


class WordPressSiteView(GenericDetailView):
    # NetBox auto-discovers templates/netbox_wordpress/wordpresssite.html (extends generic/object.html).
    queryset: QuerySet[models.WordPressSite] = models.WordPressSite.objects.all()


class WordPressSiteListView(generic.ObjectListView):
    queryset: QuerySet[models.WordPressSite] = models.WordPressSite.objects.all()
    table = tables.WordPressSiteTable
    filterset = filtersets.WordPressSiteFilterSet
    filterset_form = forms.WordPressSiteFilterForm


class WordPressSiteEditView(generic.ObjectEditView):
    queryset: QuerySet[models.WordPressSite] = models.WordPressSite.objects.all()
    form = forms.WordPressSiteForm


class WordPressSiteDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.WordPressSite] = models.WordPressSite.objects.all()


class WordPressSiteBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.WordPressSite] = models.WordPressSite.objects.all()
    table = tables.WordPressSiteTable


class WordPressConstantView(GenericDetailView):
    queryset: QuerySet[models.WordPressConstant] = models.WordPressConstant.objects.all()


class WordPressConstantListView(generic.ObjectListView):
    queryset: QuerySet[models.WordPressConstant] = models.WordPressConstant.objects.all()
    table = tables.WordPressConstantTable
    filterset = filtersets.WordPressConstantFilterSet
    filterset_form = forms.WordPressConstantFilterForm


class WordPressConstantEditView(generic.ObjectEditView):
    queryset: QuerySet[models.WordPressConstant] = models.WordPressConstant.objects.all()
    form = forms.WordPressConstantForm


class WordPressConstantDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.WordPressConstant] = models.WordPressConstant.objects.all()


class WordPressConstantBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.WordPressConstant] = models.WordPressConstant.objects.all()
    table = tables.WordPressConstantTable


class WordPressOptionView(GenericDetailView):
    queryset: QuerySet[models.WordPressOption] = models.WordPressOption.objects.all()


class WordPressOptionListView(generic.ObjectListView):
    queryset: QuerySet[models.WordPressOption] = models.WordPressOption.objects.all()
    table = tables.WordPressOptionTable
    filterset = filtersets.WordPressOptionFilterSet
    filterset_form = forms.WordPressOptionFilterForm


class WordPressOptionEditView(generic.ObjectEditView):
    queryset: QuerySet[models.WordPressOption] = models.WordPressOption.objects.all()
    form = forms.WordPressOptionForm


class WordPressOptionDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.WordPressOption] = models.WordPressOption.objects.all()


class WordPressOptionBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.WordPressOption] = models.WordPressOption.objects.all()
    table = tables.WordPressOptionTable


class WordPressPluginView(GenericDetailView):
    queryset: QuerySet[models.WordPressPlugin] = models.WordPressPlugin.objects.all()


class WordPressPluginListView(generic.ObjectListView):
    queryset: QuerySet[models.WordPressPlugin] = models.WordPressPlugin.objects.all()
    table = tables.WordPressPluginTable
    filterset = filtersets.WordPressPluginFilterSet
    filterset_form = forms.WordPressPluginFilterForm


class WordPressPluginEditView(generic.ObjectEditView):
    queryset: QuerySet[models.WordPressPlugin] = models.WordPressPlugin.objects.all()
    form = forms.WordPressPluginForm


class WordPressPluginDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.WordPressPlugin] = models.WordPressPlugin.objects.all()


class WordPressPluginBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.WordPressPlugin] = models.WordPressPlugin.objects.all()
    table = tables.WordPressPluginTable


class WordPressMuPluginView(GenericDetailView):
    queryset: QuerySet[models.WordPressMuPlugin] = models.WordPressMuPlugin.objects.all()


class WordPressMuPluginListView(generic.ObjectListView):
    queryset: QuerySet[models.WordPressMuPlugin] = models.WordPressMuPlugin.objects.all()
    table = tables.WordPressMuPluginTable
    filterset = filtersets.WordPressMuPluginFilterSet
    filterset_form = forms.WordPressMuPluginFilterForm


class WordPressMuPluginEditView(generic.ObjectEditView):
    queryset: QuerySet[models.WordPressMuPlugin] = models.WordPressMuPlugin.objects.all()
    form = forms.WordPressMuPluginForm


class WordPressMuPluginDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.WordPressMuPlugin] = models.WordPressMuPlugin.objects.all()


class WordPressMuPluginBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.WordPressMuPlugin] = models.WordPressMuPlugin.objects.all()
    table = tables.WordPressMuPluginTable


class WordPressThemeView(GenericDetailView):
    queryset: QuerySet[models.WordPressTheme] = models.WordPressTheme.objects.all()


class WordPressThemeListView(generic.ObjectListView):
    queryset: QuerySet[models.WordPressTheme] = models.WordPressTheme.objects.all()
    table = tables.WordPressThemeTable
    filterset = filtersets.WordPressThemeFilterSet
    filterset_form = forms.WordPressThemeFilterForm


class WordPressThemeEditView(generic.ObjectEditView):
    queryset: QuerySet[models.WordPressTheme] = models.WordPressTheme.objects.all()
    form = forms.WordPressThemeForm


class WordPressThemeDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.WordPressTheme] = models.WordPressTheme.objects.all()


class WordPressThemeBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.WordPressTheme] = models.WordPressTheme.objects.all()
    table = tables.WordPressThemeTable


class WordPressContentDirectoryView(GenericDetailView):
    queryset: QuerySet[models.WordPressContentDirectory] = models.WordPressContentDirectory.objects.all()


class WordPressContentDirectoryListView(generic.ObjectListView):
    queryset: QuerySet[models.WordPressContentDirectory] = models.WordPressContentDirectory.objects.all()
    table = tables.WordPressContentDirectoryTable
    filterset = filtersets.WordPressContentDirectoryFilterSet
    filterset_form = forms.WordPressContentDirectoryFilterForm


class WordPressContentDirectoryEditView(generic.ObjectEditView):
    queryset: QuerySet[models.WordPressContentDirectory] = models.WordPressContentDirectory.objects.all()
    form = forms.WordPressContentDirectoryForm


class WordPressContentDirectoryDeleteView(generic.ObjectDeleteView):
    queryset: QuerySet[models.WordPressContentDirectory] = models.WordPressContentDirectory.objects.all()


class WordPressContentDirectoryBulkDeleteView(generic.BulkDeleteView):
    queryset: QuerySet[models.WordPressContentDirectory] = models.WordPressContentDirectory.objects.all()
    table = tables.WordPressContentDirectoryTable
