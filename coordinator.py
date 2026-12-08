import asyncio
import logging
import math
from datetime import timedelta
from typing import Any
from urllib.parse import quote

import aiohttp
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN

UPDATE_INTERVAL = timedelta(minutes=5)
REQUEST_TIMEOUT = aiohttp.ClientTimeout(total=10)
MONEROOCEAN_URL = "https://api.moneroocean.stream/miner/{wallet}/stats"
COINGECKO_URL = (
    "https://api.coingecko.com/api/v3/simple/price"
    "?ids=monero&vs_currencies=usd&include_market_cap=true&include_24hr_vol=true"
)


def _number(value: Any) -> int | float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    if isinstance(value, float) and not math.isfinite(value):
        return None
    return value


class MoneroOceanCoordinator(DataUpdateCoordinator[dict[str, int | float | None]]):
    def __init__(
        self,
        hass: HomeAssistant,
        entry: ConfigEntry,
    ) -> None:
        super().__init__(
            hass,
            logger=logging.getLogger(__name__),
            name=DOMAIN,
            update_interval=UPDATE_INTERVAL,
        )
        self._session = async_get_clientsession(hass)
        self._wallet = quote(entry.data["wallet_address"], safe="")

    async def _async_get_json(self, url: str, source: str) -> dict[str, Any]:
        try:
            async with self._session.get(url, timeout=REQUEST_TIMEOUT) as response:
                response.raise_for_status()
                data = await response.json()
        except (aiohttp.ClientError, asyncio.TimeoutError, ValueError) as err:
            detail = (
                f"HTTP {err.status}"
                if isinstance(err, aiohttp.ClientResponseError)
                else type(err).__name__
            )
            raise UpdateFailed(
                f"Unable to fetch data from {source} ({detail})"
            ) from None

        if not isinstance(data, dict):
            raise UpdateFailed(f"Unexpected response from {source}: expected an object")
        return data

    async def _async_update_data(self) -> dict[str, int | float | None]:
        wallet_url = MONEROOCEAN_URL.format(wallet=self._wallet)
        wallet_data, market_data = await asyncio.gather(
            self._async_get_json(wallet_url, "MoneroOcean"),
            self._async_get_json(COINGECKO_URL, "CoinGecko"),
        )

        market = market_data.get("monero")
        if not isinstance(market, dict):
            raise UpdateFailed("Unexpected CoinGecko response: missing Monero data")

        due = _number(wallet_data.get("amtDue"))
        paid = _number(wallet_data.get("amtPaid"))

        return {
            "usd_price": _number(market.get("usd")),
            "market_cap": _number(market.get("usd_market_cap")),
            "volume_24h": _number(market.get("usd_24h_vol")),
            "wallet_total_due": due / 1e12 if due is not None else None,
            "wallet_total_paid": paid / 1e12 if paid is not None else None,
            "wallet_total_hash": _number(wallet_data.get("hash")),
            "wallet_total_hash2": _number(wallet_data.get("hash2")),
            "wallet_total_validshares": _number(wallet_data.get("validShares")),
            "wallet_total_invalidshares": _number(wallet_data.get("invalidShares")),
            "wallet_total_lasthash": _number(wallet_data.get("lastHash")),
        }
