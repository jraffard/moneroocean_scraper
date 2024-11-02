# MoneroOcean Home Assistant Integration

This custom Home Assistant integration allows users to monitor MoneroOcean wallet statistics. The integration fetches real-time data from the MoneroOcean API and presents it as sensor entities in Home Assistant.

## Features

- Retrieve wallet statistics including total due, total paid, and hash rates.
- Support for multiple categories of statistics.
- Asynchronous data fetching to avoid blocking the Home Assistant event loop.

## Installation

1. Clone this repository into your Home Assistant `custom_components` directory:
   ```bash
   git clone https://github.com/yourusername/moneroocean.git /config/custom_components/moneroocean

2. Add the following to your configuration.yaml:
    ```bash
    moneroocean:
        wallet_address: YOUR_WALLET_ADDRESS

3. Restart Home Assistant.

## Usage

After installation, you will see new sensor entities with the prefix Monero in your Home Assistant dashboard. The sensors will automatically update with the latest statistics.

## Requirements

 - Home Assistant version 2021.8 or later
 - Python 3.8+

## Contributing

Feel free to submit issues and pull requests. Contributions are welcome!
License

This project is licensed under the MIT License.


### Instructions for Use
- Replace `YOUR_WALLET_ADDRESS` with the actual wallet address.
- Update the `git clone` URL to match your repository's actual URL.
- Add any additional features or details specific to your implementation as needed.

## Example with apex-card

Add onyour dashbord 
    ```bash yaml

    type: custom:apexcharts-card
    graph_span: 1h
    header:
        show: true
        title: ApexCharts-Card
        show_states: true
        colorize_states: true
    series:
        - entity: sensor.monero_hashrate
        - entity: sensor.monero_hashrate2
          type: column

