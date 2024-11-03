import requests
from datetime import timedelta
from homeassistant.components.sensor import SensorEntity

# Sets the update interval for sensors to refresh every 5 minutes
SCAN_INTERVAL = timedelta(minutes=5)
DOMAIN = "moneroocean"

# Asynchronous setup function to initialize sensors in Home Assistant
async def async_setup_platform(hass, config, async_add_entities, discovery_info=None):
    """
    Initializes and adds Monero and Moneroocean sensors to Home Assistant.

    Parameters:
        hass: Home Assistant instance
        config: Configuration settings for Home Assistant
        async_add_entities: Function to add sensors to Home Assistant
        discovery_info: Additional information for discovery (optional)

    Retrieves the wallet address from the Home Assistant data and
    creates instances of Monero and Moneroocean sensors. Adds these
    sensors to Home Assistant for monitoring Monero data.
    """
    wallet = hass.data[DOMAIN]["wallet_address"]
    sensors = [
        # CoinGecko sensors for general Monero data
        MoneroSensor("usd_price", "Monero USD Price"),
        MoneroSensor("market_cap", "Monero Market Cap"),
        MoneroSensor("volume_24h", "Monero 24h Volume"),
        
        # Moneroocean sensors for specific wallet statistics
        MoneroOceanSensor(wallet, "wallet_total_due", "Total Due"),
        MoneroOceanSensor(wallet, "wallet_total_paid", "Total Paid"),
        MoneroOceanSensor(wallet, "wallet_total_hash", "HashRate"),
        MoneroOceanSensor(wallet, "wallet_total_hash2", "HashRate2"),
        MoneroOceanSensor(wallet, "wallet_total_validshares", "Valid Shares"),
        MoneroOceanSensor(wallet, "wallet_total_lasthash", "Last Hashrate"),
        MoneroOceanSensor(wallet, "wallet_total_invalidshares", "Invalid Shares"),
        
        # Miner-specific MoneroOcean sensors to monitor specific miner data
        MoneroOceanMinerSensor(wallet, "worker_hash", "worker Hash", miner="worker"),
        # Other miner-specific sensors follow the same pattern
    ]
    async_add_entities(sensors, True)  # Adds all sensors to Home Assistant

# Sensor class to retrieve and store general Monero data from CoinGecko
class MoneroSensor(SensorEntity):
    def __init__(self, sensor_type, name):
        """
        Initializes a MoneroSensor for retrieving general Monero data.

        Parameters:
            sensor_type: Type of data this sensor should retrieve (e.g., "usd_price")
            name: Friendly name for the sensor
        """
        self._name = name  # The name of the sensor as displayed in Home Assistant
        self._sensor_type = sensor_type  # Type of data to fetch
        self._state = None  # Holds the sensor's state or value

    @property
    def name(self):
        """Returns the name of the sensor."""
        return self._name

    @property
    def state(self):
        """Returns the current state (value) of the sensor."""
        return self._state

    def update(self):
        """
        Updates the sensor state by fetching Monero data from the CoinGecko API.

        Based on the sensor type, it retrieves either the USD price, market cap,
        or 24-hour trading volume for Monero. If the API call fails, the state
        is set to None.
        """
        url = "https://api.coingecko.com/api/v3/simple/price?ids=monero&vs_currencies=usd&include_market_cap=true&include_24hr_vol=true"
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()["monero"]
            # Set sensor state based on the type of data required
            if self._sensor_type == "usd_price":
                self._state = data["usd"]
            elif self._sensor_type == "market_cap":
                self._state = data["usd_market_cap"]
            elif self._sensor_type == "volume_24h":
                self._state = data["usd_24h_vol"]
        else:
            self._state = None  # Set to None if the API request fails

# Sensor class for wallet-specific Monero data from Moneroocean
class MoneroOceanSensor(SensorEntity):
    def __init__(self, wallet, sensor_type, name):
        """
        Initializes a MoneroOceanSensor for retrieving wallet-specific data.

        Parameters:
            wallet: Wallet address for retrieving Moneroocean data
            sensor_type: Type of data this sensor should retrieve (e.g., "wallet_total_due")
            name: Friendly name for the sensor
        """
        self._wallet = wallet  # Wallet address to fetch data for
        self._sensor_type = sensor_type  # Type of data to retrieve
        self._name = f"Monero {name}"  # The name of the sensor as displayed in Home Assistant
        self._state = None  # Holds the sensor's state or value
        self._attr_unique_id = f"moneroocean_{name.lower()}"  # Unique ID for the sensor

    @property
    def name(self):
        """Returns the name of the sensor."""
        return self._name

    @property
    def state(self):
        """Returns the current state (value) of the sensor."""
        return self._state

    def update(self):
        """
        Updates the sensor state by fetching data for a specific wallet from Moneroocean.

        Based on the sensor type, it retrieves various wallet-specific metrics such as
        total due, total paid, hash rate, and others. If the API call fails, the state
        is set to None.
        """
        url = f"https://api.moneroocean.stream/miner/{self._wallet}/stats"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            # Set sensor state based on the type of data required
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
            self._state = None  # Set to None if the API request fails

# Sensor class for specific MoneroOcean miner data
class MoneroOceanMinerSensor(MoneroOceanSensor):
    def __init__(self, wallet, sensor_type, name, miner):
        """
        Initializes a MoneroOceanMinerSensor for retrieving data specific to a miner.

        Parameters:
            wallet: Wallet address for retrieving Moneroocean data
            sensor_type: Type of data this sensor should retrieve (e.g., "worker_hash")
            name: Friendly name for the sensor
            miner: Name of the specific miner to retrieve data for
        """
        super().__init__(wallet, sensor_type, name)
        self._miner = miner  # Specific miner name

    def update(self):
        """
        Updates the sensor state by fetching data for a specific miner from Moneroocean.

        Based on the sensor type, it retrieves various metrics for the specified miner,
        such as hash rate and valid or invalid shares. If the API call fails, the state
        is set to None.
        """
        url = f"https://api.moneroocean.stream/miner/{self._wallet}/stats/{self._miner}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            # Set sensor state based on the miner-specific sensor type
            if self._sensor_type == self._miner.lower() + "_hash":
                self._state = data.get("hash")
            elif self._sensor_type == self._miner.lower() + "_hash2":
                self._state = data.get("hash2")
            elif self._sensor_type == self._miner.lower() + "_validshares":
                self._state = data.get("validShares")
            elif self._sensor_type == self._miner.lower() + "_invalidshares":
                self._state = data.get("invalidShares")
        else:
            self._state = None  # Set to None if the API request fails
