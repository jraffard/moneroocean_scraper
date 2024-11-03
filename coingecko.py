import requests

url = 'https://api.coingecko.com/api/v3/simple/price?ids=monero&vs_currencies=usd&include_market_cap=true&include_24hr_vol=true'
response = requests.get(url).json()

# Extraction des données
price = response['monero']['usd']
market_cap = response['monero']['usd_market_cap']
volume_24h = response['monero']['usd_24h_vol']

print(f"Prix de Monero : ${price}")
print(f"Capitalisation de marché : ${market_cap}")
print(f"Volume d'échange (24h) : ${volume_24h}")
