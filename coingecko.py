import asyncio

import aiohttp


URL = (
    "https://api.coingecko.com/api/v3/simple/price"
    "?ids=monero&vs_currencies=usd&include_market_cap=true&include_24hr_vol=true"
)


async def main() -> None:
    timeout = aiohttp.ClientTimeout(total=10)
    async with aiohttp.ClientSession(timeout=timeout) as session:
        async with session.get(URL) as response:
            response.raise_for_status()
            payload = await response.json()

    market = payload.get("monero")
    if not isinstance(market, dict):
        raise ValueError("CoinGecko response does not contain Monero market data")

    price = market.get("usd")
    market_cap = market.get("usd_market_cap")
    volume_24h = market.get("usd_24h_vol")
    if not all(
        isinstance(value, (int, float)) and not isinstance(value, bool)
        for value in (price, market_cap, volume_24h)
    ):
        raise ValueError("CoinGecko response contains missing or invalid values")

    print(f"Prix de Monero : ${price}")
    print(f"Capitalisation de marché : ${market_cap}")
    print(f"Volume d'échange (24h) : ${volume_24h}")


if __name__ == "__main__":
    asyncio.run(main())
