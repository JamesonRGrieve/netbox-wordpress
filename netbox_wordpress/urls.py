# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import TYPE_CHECKING

from django.urls import path
from netbox.views.generic import ObjectChangeLogView, ObjectJournalView

from . import models, views
from .bulk import bulk_for_lists

if TYPE_CHECKING:
    from django.db.models import Model
    from django.urls import URLPattern
    from django.views import View


def _routes(
    slug: str,
    name: str,
    model: type[Model],
    list_view: type[View],
    edit_view: type[View],
    detail_view: type[View],
    delete_view: type[View],
    bulk_delete_view: type[View],
) -> list[URLPattern]:
    return [
        path(f"{slug}/", list_view.as_view(), name=f"{name}_list"),
        path(f"{slug}/add/", edit_view.as_view(), name=f"{name}_add"),
        path(f"{slug}/delete/", bulk_delete_view.as_view(), name=f"{name}_bulk_delete"),
        path(f"{slug}/<int:pk>/", detail_view.as_view(), name=name),
        path(f"{slug}/<int:pk>/edit/", edit_view.as_view(), name=f"{name}_edit"),
        path(f"{slug}/<int:pk>/delete/", delete_view.as_view(), name=f"{name}_delete"),
        path(
            f"{slug}/<int:pk>/changelog/",
            ObjectChangeLogView.as_view(),
            name=f"{name}_changelog",
            kwargs={"model": model},
        ),
        path(f"{slug}/<int:pk>/journal/", ObjectJournalView.as_view(), name=f"{name}_journal", kwargs={"model": model}),
    ]


urlpatterns: list[URLPattern] = [
    *_routes(
        "sites",
        "wordpresssite",
        models.WordPressSite,
        views.WordPressSiteListView,
        views.WordPressSiteEditView,
        views.WordPressSiteView,
        views.WordPressSiteDeleteView,
        views.WordPressSiteBulkDeleteView,
    ),
    *_routes(
        "constants",
        "wordpressconstant",
        models.WordPressConstant,
        views.WordPressConstantListView,
        views.WordPressConstantEditView,
        views.WordPressConstantView,
        views.WordPressConstantDeleteView,
        views.WordPressConstantBulkDeleteView,
    ),
    *_routes(
        "options",
        "wordpressoption",
        models.WordPressOption,
        views.WordPressOptionListView,
        views.WordPressOptionEditView,
        views.WordPressOptionView,
        views.WordPressOptionDeleteView,
        views.WordPressOptionBulkDeleteView,
    ),
    *_routes(
        "plugins",
        "wordpressplugin",
        models.WordPressPlugin,
        views.WordPressPluginListView,
        views.WordPressPluginEditView,
        views.WordPressPluginView,
        views.WordPressPluginDeleteView,
        views.WordPressPluginBulkDeleteView,
    ),
    *_routes(
        "muplugins",
        "wordpressmuplugin",
        models.WordPressMuPlugin,
        views.WordPressMuPluginListView,
        views.WordPressMuPluginEditView,
        views.WordPressMuPluginView,
        views.WordPressMuPluginDeleteView,
        views.WordPressMuPluginBulkDeleteView,
    ),
    *_routes(
        "themes",
        "wordpresstheme",
        models.WordPressTheme,
        views.WordPressThemeListView,
        views.WordPressThemeEditView,
        views.WordPressThemeView,
        views.WordPressThemeDeleteView,
        views.WordPressThemeBulkDeleteView,
    ),
    *_routes(
        "content-directories",
        "wordpresscontentdirectory",
        models.WordPressContentDirectory,
        views.WordPressContentDirectoryListView,
        views.WordPressContentDirectoryEditView,
        views.WordPressContentDirectoryView,
        views.WordPressContentDirectoryDeleteView,
        views.WordPressContentDirectoryBulkDeleteView,
    ),
]
urlpatterns += bulk_for_lists(urlpatterns)
