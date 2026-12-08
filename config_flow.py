import voluptuous as vol
from homeassistant.config_entries import ConfigFlow
from homeassistant.data_entry_flow import FlowResult

from .const import CONF_WALLET_ADDRESS, DOMAIN


class MoneroOceanConfigFlow(ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, str] | None = None
    ) -> FlowResult:
        errors: dict[str, str] = {}

        if user_input is not None:
            wallet_address = user_input[CONF_WALLET_ADDRESS].strip()
            if not wallet_address or len(wallet_address) > 256:
                errors["base"] = "invalid_wallet"
            else:
                await self.async_set_unique_id(wallet_address)
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title="MoneroOcean",
                    data={CONF_WALLET_ADDRESS: wallet_address},
                )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {vol.Required(CONF_WALLET_ADDRESS): str}
            ),
            errors=errors,
        )
