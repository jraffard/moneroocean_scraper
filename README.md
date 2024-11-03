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

Add on your dashboard 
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

## Example full page with apex acrd and badge


Add on your dashboard 
    ```bash yaml

    title: monero
    path: monero
    cards:
    - type: custom:apexcharts-card
        graph_span: 1h
        header:
        show: true
        title: Price
        show_states: false
        colorize_states: true
        series:
        - entity: sensor.monero_usd_price
            name: Paid
            float_precision: 2
    - type: custom:apexcharts-card
        graph_span: 1h
        header:
        show: true
        title: Transactions
        show_states: true
        colorize_states: true
        series:
        - entity: sensor.monero_total_paid
            name: Paid
            float_precision: 6
        - entity: sensor.monero_total_due
            name: Due
            float_precision: 6
    - type: custom:apexcharts-card
        graph_span: 1h
        header:
        show: true
        title: HashRate
        show_states: true
        colorize_states: true
        series:
        - entity: sensor.monero_hashrate
            name: All
        - entity: sensor.monero_worker_hash
            name: worker
        - entity: sensor.monero_worker_hash
            name: worker
        - entity: sensor.monero_worker_hash
            name: Dell
    - type: custom:apexcharts-card
        graph_span: 1h
        header:
        show: true
        title: Valid Shares
        show_states: true
        colorize_states: true
        series:
        - entity: sensor.monero_valid_shares
            name: All
        - entity: sensor.monero_worker_valid_shares
            name: worker
        - entity: sensor.monero_worker_valid_shares
            name: worker
        - entity: sensor.monero_worker_valid_shares
            name: Dell
    - type: custom:apexcharts-card
        graph_span: 1h
        header:
        show: true
        title: Invalid Shares
        show_states: true
        colorize_states: true
        series:
        - entity: sensor.monero_invalid_shares
            name: All
        - entity: sensor.monero_worker_invalid_shares
            name: worker
        - entity: sensor.monero_worker_invalid_shares
            name: worker
        - entity: sensor.monero_worker_invalid_shares
            name: Dell
    - type: custom:apexcharts-card
        graph_span: 1h
        header:
        show: true
        title: HashRate2
        show_states: true
        colorize_states: true
        series:
        - entity: sensor.monero_hashrate2
            name: All
        - entity: sensor.monero_worker_hash2
            name: worker
        - entity: sensor.monero_worker_hash2
            name: worker
        - entity: sensor.monero_worker_hash2
            name: Dell
    visible:
    - user: [redacted-user-id]
    badges:
    - type: entity
        show_name: true
        show_state: true
        show_icon: true
        entity: sensor.monero_usd_price
        color: ""
        state_content:
        - state
        - last_changed
    - type: entity
        show_name: true
        show_state: true
        show_icon: true
        entity: sensor.monero_24h_volume
        color: ""
    - type: entity
        show_name: true
        show_state: true
        show_icon: true
        entity: sensor.monero_market_cap
        color: ""

