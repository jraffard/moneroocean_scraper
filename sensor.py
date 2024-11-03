import requests
from datetime import timedelta
from homeassistant.components.sensor import SensorEntity

SCAN_INTERVAL = timedelta(minutes=5)  # Update interval
DOMAIN = "moneroocean"

async def async_setup_platform(hass, config, async_add_entities, discovery_info=None):
    wallet = hass.data[DOMAIN]["wallet_address"]
    sensors = [
        # CoinGecko
        MoneroSensor("usd_price", "Monero USD Price"),
        MoneroSensor("market_cap", "Monero Market Cap"),
        MoneroSensor("volume_24h", "Monero 24h Volume"),
        # Moneroocean
        MoneroOceanSensor(wallet, "wallet_total_due", "Total Due"),
        MoneroOceanSensor(wallet, "wallet_total_paid", "Total Paid"),
        MoneroOceanSensor(wallet, "wallet_total_hash", "HashRate"),
        MoneroOceanSensor(wallet, "wallet_total_hash2", "HashRate2"),
        MoneroOceanSensor(wallet, "wallet_total_validshares", "Valid Shares"),
        MoneroOceanSensor(wallet, "wallet_total_lasthash", "Last Hashrate"),
        MoneroOceanSensor(wallet, "wallet_total_invalidshares", "Invalid Shares"),
        MoneroOceanMinerSensor(wallet, "worker_hash", "worker Hash", miner="worker"),
        MoneroOceanMinerSensor(wallet, "worker_hash2", "worker Hash2", miner="worker"),
        MoneroOceanMinerSensor(wallet, "worker_validshares", "worker Valid Shares", miner="worker"),
        MoneroOceanMinerSensor(wallet, "worker_invalidshares", "worker Invalid Shares", miner="worker"),
        MoneroOceanMinerSensor(wallet, "worker_hash", "worker Hash", miner="worker"),
        MoneroOceanMinerSensor(wallet, "worker_hash2", "worker Hash2", miner="worker"),
        MoneroOceanMinerSensor(wallet, "worker_validshares", "worker Valid Shares", miner="worker"),
        MoneroOceanMinerSensor(wallet, "worker_invalidshares", "worker Invalid Shares", miner="worker"),
        MoneroOceanMinerSensor(wallet, "worker_hash", "worker Hash", miner="worker"),
        MoneroOceanMinerSensor(wallet, "worker_hash2", "worker Hash2", miner="worker"),
        MoneroOceanMinerSensor(wallet, "worker_validshares", "worker Valid Shares", miner="worker"),
        MoneroOceanMinerSensor(wallet, "worker_invalidshares", "worker Invalid Shares", miner="worker"),

    ]
    async_add_entities(sensors, True)

class MoneroSensor(SensorEntity):
    def __init__(self, sensor_type, name):
        self._name = name
        self._sensor_type = sensor_type
        self._state = None

    @property
    def name(self):
        return self._name

    @property
    def state(self):
        return self._state

    def update(self):
        url = "https://api.coingecko.com/api/v3/simple/price?ids=monero&vs_currencies=usd&include_market_cap=true&include_24hr_vol=true"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()["monero"]
            if self._sensor_type == "usd_price":
                self._state = data["usd"]
            elif self._sensor_type == "market_cap":
                self._state = data["usd_market_cap"]
            elif self._sensor_type == "volume_24h":
                self._state = data["usd_24h_vol"]
        else:
            self._state = None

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
                self._state = data.get("amtDue") / 1e12
            elif self._sensor_type == "wallet_total_paid":
                self._state = data.get("amtPaid") / 1e12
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
            if self._sensor_type == self._miner.lower()+"_hash":
                self._state = data.get("hash")
            elif self._sensor_type == self._miner.lower()+"_hash2":
                self._state = data.get("hash2")  # Get specific field for hash2
            elif self._sensor_type == self._miner.lower()+"_validshares":      
                self._state = data.get("validShares")  # Get specific field for valid shares
            elif self._sensor_type == self._miner.lower()+"_invalidshares":      
                self._state = data.get("invalidShares")  # Get specific field for invalid shares
        else:
            self._state = None
