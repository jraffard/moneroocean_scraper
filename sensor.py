import requests
from datetime import timedelta
from homeassistant.components.sensor import SensorEntity

SCAN_INTERVAL = timedelta(minutes=5)  # Update interval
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
        MoneroOceanMinerSensor(wallet, "worker_hash", "worker Hash", miner="worker"),
        MoneroOceanFlightHash2Sensor(wallet, "worker_hash2", "worker Hash2"),
        MoneroOceanFlightValidSharesSensor(wallet, "worker_validshares", "worker Valid Shares"),
    ]
    async_add_entities(sensors, True)

class MoneroOceanSensor(SensorEntity):
    def __init__(self, wallet, sensor_type, name):
        self._wallet = wallet
        self._sensor_type = sensor_type
        self._name = f"Monero {name}"
        self._state = None
        self._attr_unique_id = f"moneroocean_{name.lower()}"

    @property
    def name(self):
        return self._name

    @property
    def state(self):
        return self._state

    def update(self):
        url = f"https://api.moneroocean.stream/miner/{self._wallet}/stats"
        response = requests.get(url)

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

class MoneroOceanMinerSensor(MoneroOceanSensor):
    
    def __init__(self, wallet, sensor_type, name, miner):
        super().__init__(wallet, sensor_type, name)
        self._miner = miner

    def update(self):
        url = f"https://api.moneroocean.stream/miner/{self._wallet}/stats/{self._miner}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            if self._sensor_type == "worker_hash":
                self._state = data.get("hash")
        else:
            self._state = None

class MoneroOceanFlightHash2Sensor(MoneroOceanSensor):
    def update(self):
        url = f"https://api.moneroocean.stream/miner/{self._wallet}/stats/worker"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            self._state = data.get("hash2")  # Get specific field for hash2
        else:
            self._state = None

class MoneroOceanFlightValidSharesSensor(MoneroOceanSensor):
    def update(self):
        url = f"https://api.moneroocean.stream/miner/{self._wallet}/stats/worker"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            self._state = data.get("validShares")  # Get specific field for valid shares
        else:
            self._state = None
