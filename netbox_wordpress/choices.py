# SPDX-License-Identifier: AGPL-3.0-or-later
"""Choice sets for the WordPress app-config models. Values match the on-target tokens (plugin/theme
source, wp-config define value type, content-relocation lifecycle, PHP-FPM traffic tier) verbatim."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, ClassVar

from utilities.choices import ChoiceSet

if TYPE_CHECKING:
    from collections.abc import Sequence


class PluginSourceChoices(ChoiceSet):
    """Where a plugin/theme artifact is fetched from."""

    WPORG = "wporg"
    URL = "url"
    ZIP = "zip"
    FORGEJO = "forgejo"
    # Vendor-licensed or otherwise not on WordPress.org (closed, bundled): adopt only, never fetched.
    PREMIUM = "premium"
    CHOICES: ClassVar[Sequence[tuple[Any, ...]]] = (
        (WPORG, "WordPress.org", "blue"),
        (URL, "URL", "cyan"),
        (ZIP, "ZIP upload", "gray"),
        (FORGEJO, "Forgejo (pinned commit)", "purple"),
        (PREMIUM, "Premium / not on WordPress.org (adopt only)", "orange"),
    )


class PluginStateChoices(ChoiceSet):
    """Declared install-state for a plugin or theme. ``absent`` means the component must NOT be
    installed (drives cruft removal — e.g. retiring W3TC/LiteSpeed); the two present states mirror
    the old ``is_active`` bool. Replacing the bool lets the SoT express removal, not just off."""

    ABSENT = "absent"
    PRESENT_INACTIVE = "present_inactive"
    ACTIVE = "active"
    CHOICES: ClassVar[Sequence[tuple[Any, ...]]] = (
        (ABSENT, "Absent", "red"),
        (PRESENT_INACTIVE, "Present (inactive)", "gray"),
        (ACTIVE, "Active", "green"),
    )


class WPConstantTypeChoices(ChoiceSet):
    """How a ``wp-config.php`` ``define()`` value is emitted: quoted string, bare bool/int, or raw PHP."""

    STRING = "string"
    BOOL = "bool"
    INT = "int"
    RAW = "raw"
    CHOICES: ClassVar[Sequence[tuple[Any, ...]]] = (
        (STRING, "String", "blue"),
        (BOOL, "Boolean", "green"),
        (INT, "Integer", "purple"),
        (RAW, "Raw PHP", "orange"),
    )


class WPOptionFormatChoices(ChoiceSet):
    """How a ``wp_options`` value is written: a scalar string, or JSON for a structured (serialized) value."""

    STRING = "string"
    JSON = "json"
    CHOICES: ClassVar[Sequence[tuple[Any, ...]]] = (
        (STRING, "String", "blue"),
        (JSON, "JSON", "purple"),
    )


class RelocationStateChoices(ChoiceSet):
    """Lifecycle of the WP content-directory relocation the tofu-wordpress provider performs."""

    IN_PLACE = "in_place"
    RELOCATING = "relocating"
    RELOCATED = "relocated"
    CHOICES: ClassVar[Sequence[tuple[Any, ...]]] = (
        (IN_PLACE, "In place", "gray"),
        (RELOCATING, "Relocating", "orange"),
        (RELOCATED, "Relocated", "green"),
    )


class FPMProfileChoices(ChoiceSet):
    """PHP-FPM + OPcache traffic-tier profile (low/medium/high). Sized data-driven from the live
    fleet's 30-day Proxmox RRD + Apache pageviews; workers track cacheability, not raw pageviews."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CHOICES: ClassVar[Sequence[tuple[Any, ...]]] = (
        (LOW, "Low", "green"),
        (MEDIUM, "Medium", "blue"),
        (HIGH, "High", "orange"),
    )
