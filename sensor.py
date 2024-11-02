import requests
from datetime import timedelta
from homeassistant.components.sensor import SensorEntity
from homeassistant.const import CONF_NAME

SCAN_INTERVAL = timedelta(minutes=5)  # Intervalle de mise à jour des données
DOMAIN = "moneroocean"

async def async_setup_platform(hass, config, async_add_entities, discovery_info=None):
    wallet = hass.data[DOMAIN]["wallet_address"]
    sensors = [
        MoneroOceanSensor(wallet, "wallet_total_due", "Total Due"),
        MoneroOceanSensor(wallet, "wallet_total_paid", "Total Paid"),
        MoneroOceanSensor(wallet, "wallet_total_hash", "HashRate"),
        MoneroOceanSensor(wallet, "wallet_total_hash2", "HashRate2"),
        MoneroOceanSensor(wallet, "wallet_total_validshares", "Valid Shares"),
        MoneroOceanSensor(wallet, "wallet_total_lasthash", "Last Hashrate"),
        MoneroOceanSensor(wallet, "wallet_total_invalidshares", "Invalid Shares"),
    ]
    async_add_entities(sensors, True)

class MoneroOceanSensor(SensorEntity):
    def __init__(self, wallet, sensor_type, name):
        self._wallet = wallet
        self._sensor_type = sensor_type
        self._name = name
        self._state = None
        self._attr_name = f"Monero {name}"  # Ajoute "Monero" au nom
        self._attr_unique_id = f"moneroocean_{name.lower()}"

    @property
    def name(self):
        return self._attr_name

    @property
    def state(self):
        return self._state

    def update(self):
        url = f"https://api.moneroocean.stream/miner/{self._wallet}/stats"
        response = requests.get(url)
        # {'hash': 2066.297109375, 'hash2': 2816.6233333333334, 'identifier': 'global', 
        #     'lastHash': 1730571127, 'totalHashes': 20032794741.358337, 'validShares': 314376, 
        #     'invalidShares': 390, 'amtPaid': 29911472756, 'amtDue': 10982134827, 'txnCount': 2}

        if response.status_code == 200:
            data = response.json()
            if self._sensor_type == "wallet_total_due":
                self._state = data.get("amtDue")
            elif self._sensor_type == "wallet_total_paid":
                self._state = data.get("amtPaid")
            elif self._sensor_type == "wallet_total_hash":
                self._state = data.get("hash")
            elif self._sensor_type == "wallet_total_hash2":
                self._state = data.get("hash2")
            elif self._sensor_type == "wallet_total_validshares":
                self._state = data.get("validShares")
            elif self._sensor_type == "wallet_total_lasthash":
                self._state = data.get("lastHash")
            elif self._sensor_type == "wallet_total_invalidshares":
                self._state = data.get("invalidShares")

        else:
            self._state = None
