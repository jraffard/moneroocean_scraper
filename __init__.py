from homeassistant.helpers import discovery

DOMAIN = "moneroocean"

async def async_setup(hass, config):
    """Configuration du composant MoneroOcean."""
    hass.async_create_task(
        discovery.async_load_platform(hass, "sensor", DOMAIN, {}, config)
    )
    hass.data[DOMAIN] = {"wallet_address": config[DOMAIN]["wallet_address"]}
    return True
