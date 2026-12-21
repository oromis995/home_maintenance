"""Tests for task sensors and completing a task."""

from typing import Any
from unittest.mock import patch

import pytest
from freezegun.api import FrozenDateTimeFactory
from homeassistant.config_entries import SOURCE_USER
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import entity_registry as er

from custom_components.home_maintenance.const import DOMAIN, SERVICE_RESET

STORAGE_KEY = f"{DOMAIN}.storage"
NOW = "2026-06-15 12:00:00-07:00"


def task(task_id: str, title: str, value: int, unit: str, last: str) -> dict:
    """Return a stored task."""
    return {
        "id": task_id,
        "title": title,
        "interval_value": value,
        "interval_type": unit,
        "last_performed": last,
        "tag_id": None,
        "icon": None,
    }


TASKS = [
    task("gutters", "Clean Gutters", 30, "days", "2026-05-01T00:00:00-07:00"),
    task("alarms", "Test Smoke Alarms", 2, "weeks", "2026-06-10T00:00:00-07:00"),
    task("filter", "Change Filter", 1, "months", "2026-01-31T00:00:00-08:00"),
]


@pytest.fixture
async def setup(
    hass: HomeAssistant,
    hass_storage: dict[str, Any],
    freezer: FrozenDateTimeFactory,
) -> None:
    """Set up the integration with TASKS in storage."""
    freezer.move_to(NOW)
    hass_storage[STORAGE_KEY] = {
        "version": 1,
        "minor_version": 1,
        "key": STORAGE_KEY,
        "data": TASKS,
    }
    # The sidebar panel needs HA's frontend package, which tests don't install
    hass.config.components.update({"frontend", "panel_custom"})
    with patch("custom_components.home_maintenance.async_register_panel"):
        flow = await hass.config_entries.flow.async_init(
            DOMAIN, context={"source": SOURCE_USER}
        )
        result = await hass.config_entries.flow.async_configure(flow["flow_id"], {})
        await hass.async_block_till_done()
    assert result["type"] is FlowResultType.CREATE_ENTRY


def sensor_id(hass: HomeAssistant, task_id: str) -> str:
    """Return the entity ID of a task's sensor."""
    return er.async_get(hass).async_get_entity_id("binary_sensor", DOMAIN, task_id)


@pytest.mark.usefixtures("setup")
@pytest.mark.parametrize(
    ("task_id", "state", "next_due"),
    [
        ("gutters", "on", "2026-05-31T00:00:00-07:00"),
        ("alarms", "off", "2026-06-24T00:00:00-07:00"),
        ("filter", "on", "2026-02-28T00:00:00-08:00"),
    ],
)
async def test_tasks_become_sensors(
    hass: HomeAssistant, task_id: str, state: str, next_due: str
) -> None:
    """Each stored task is a sensor that is on once its interval has passed."""
    sensor = hass.states.get(sensor_id(hass, task_id))
    assert sensor.state == state
    assert sensor.attributes["next_due"] == next_due


@pytest.mark.usefixtures("setup")
async def test_complete_task(hass: HomeAssistant, hass_storage: dict[str, Any]) -> None:
    """Completing a task turns it off and stores today as last performed."""
    entity_id = sensor_id(hass, "gutters")
    await hass.services.async_call(
        DOMAIN, SERVICE_RESET, {"entity_id": entity_id}, blocking=True
    )
    await hass.async_block_till_done()

    today = "2026-06-15T00:00:00-07:00"
    assert hass.states.get(entity_id).state == "off"
    stored = {t["id"]: t for t in hass_storage[STORAGE_KEY]["data"]}
    assert stored["gutters"]["last_performed"] == today


@pytest.mark.usefixtures("setup")
async def test_options(hass: HomeAssistant) -> None:
    """The options dialog opens and saves; the integration's Configure button."""
    entry = hass.config_entries.async_entries(DOMAIN)[0]
    with (
        patch("custom_components.home_maintenance.async_register_panel"),
        patch("custom_components.home_maintenance.async_unregister_panel"),
    ):
        form = await hass.config_entries.options.async_init(entry.entry_id)
        assert form["type"] is FlowResultType.FORM
        await hass.config_entries.options.async_configure(
            form["flow_id"], {"admin_only": False, "sidebar_title": "Chores"}
        )
        await hass.async_block_till_done()
    assert entry.options == {"admin_only": False, "sidebar_title": "Chores"}
