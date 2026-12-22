"""Base SamsungTV Entity."""

from __future__ import annotations

from typing import Any

from homeassistant.const import CONF_HOST, CONF_ID, CONF_MAC, CONF_NAME
from homeassistant.helpers.device_registry import CONNECTION_NETWORK_MAC
from homeassistant.helpers.entity import DeviceInfo, Entity

from .const import CONF_DEVICE_MODEL, CONF_DEVICE_NAME, CONF_DEVICE_OS, DOMAIN


class SamsungTVEntity(Entity):
    """Defines a base SamsungTV entity."""

    _attr_has_entity_name = True

    def __init__(self, config: dict[str, Any], entry_id: str) -> None:
        """Initialize the class."""
        self._name = config.get(CONF_NAME, config[CONF_HOST])
        self._mac = config.get(CONF_MAC)
        self._attr_unique_id = config.get(CONF_ID, entry_id)

        model = config.get(CONF_DEVICE_MODEL, "Samsung TV")
        if dev_name := config.get(CONF_DEVICE_NAME):
            model = f"{model} ({dev_name})"

        # Collect the optional fields first and pass them to the constructor:
        # DeviceInfo is a dataclass since HA 2026.12, and setting its fields by
        # key is deprecated (stops working in HA 2027.12).
        optional: dict[str, Any] = {}
        if self.unique_id:
            optional["identifiers"] = {(DOMAIN, self.unique_id)}
        if dev_os := config.get(CONF_DEVICE_OS):
            optional["sw_version"] = dev_os
        if self._mac:
            optional["connections"] = {(CONNECTION_NETWORK_MAC, self._mac)}

        self._attr_device_info = DeviceInfo(
            manufacturer="Samsung Electronics",
            model=model,
            name=self._name,
            **optional,
        )
