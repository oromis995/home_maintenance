"""Tests that the panel's Home Assistant elements exist in HA's frontend."""

import re
from pathlib import Path

import hass_frontend

PANEL_SRC = (
    Path(__file__).parent.parent / "custom_components/home_maintenance/panel/src"
)

# HA's build registers each element with its decorator: ...("ha-card")],
DEFINED = re.compile(r'\("(ha-[a-z0-9-]+)"\)\]')
USED = re.compile(r"<(ha-[a-z0-9-]+)")


def test_panel_elements_exist() -> None:
    """Every ha-* element the panel uses is defined by this HA's frontend."""
    used = {
        tag for src in PANEL_SRC.rglob("*.ts") for tag in USED.findall(src.read_text())
    }
    defined = {
        tag
        for js in (hass_frontend.where() / "frontend_latest").glob("*.js")
        for tag in DEFINED.findall(js.read_text())
    }

    assert used
    assert used <= defined, f"Removed from HA's frontend: {sorted(used - defined)}"
