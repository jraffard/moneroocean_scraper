from typing import Any

from homeassistant.components.sensor import SensorEntity, SensorEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import MoneroOceanCoordinator


SENSORS = (
    SensorEntityDescription(
        key="usd_price",
        name="Monero USD Price",
        native_unit_of_measurement="USD",
    ),
    SensorEntityDescription(
        key="market_cap",
        name="Monero Market Cap",
        native_unit_of_measurement="USD",
    ),
    SensorEntityDescription(
        key="volume_24h",
        name="Monero 24h Volume",
        native_unit_of_measurement="USD",
    ),
    SensorEntityDescription(
        key="wallet_total_due",
        name="Monero Total Due",
        native_unit_of_measurement="XMR",
    ),
    SensorEntityDescription(
        key="wallet_total_paid",
        name="Monero Total Paid",
        native_unit_of_measurement="XMR",
    ),
    SensorEntityDescription(
        key="wallet_total_hash",
        name="Monero Hashrate",
        native_unit_of_measurement="H/s",
    ),
    SensorEntityDescription(
        key="wallet_total_hash2",
        name="Monero Hashrate 2",
        native_unit_of_measurement="H/s",
    ),
    SensorEntityDescription(key="wallet_total_validshares", name="Monero Valid Shares"),
    SensorEntityDescription(key="wallet_total_invalidshares", name="Monero Invalid Shares"),
    SensorEntityDescription(key="wallet_total_lasthash", name="Monero Last Hashrate"),
    SensorEntityDescription(key="nb_workers", name="Monero nb_workers"),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: MoneroOceanCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        MoneroOceanSensor(coordinator, description) for description in SENSORS
    )


class MoneroOceanSensor(CoordinatorEntity[MoneroOceanCoordinator], SensorEntity):
    _attr_has_entity_name = False

    def __init__(
        self,
        coordinator: MoneroOceanCoordinator,
        description: SensorEntityDescription,
    ) -> None:
        super().__init__(coordinator)
        self.entity_description = description
        self._attr_unique_id = f"{DOMAIN}_{description.key}"

    @property
    def native_value(self) -> int | float | None:
        value = self.coordinator.data.get(self.entity_description.key)
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return None
        return value

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        if self.entity_description.key != "nb_workers":
            return None
        return {"workers": self.coordinator.data["workers"]}
