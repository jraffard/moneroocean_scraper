# Integration MoneroOcean pour Home Assistant

Cette intégration personnalisée expose les statistiques d'un portefeuille MoneroOcean et les données de marché Monero de CoinGecko sous forme de capteurs Home Assistant.

## Installation

1. Placez les fichiers de cette intégration dans `config/custom_components/moneroocean/` (avec `manifest.json` et `brand/icon.png`).
2. Redémarrez Home Assistant.
3. Ouvrez **Paramètres → Appareils et services → Ajouter une intégration**, recherchez **MoneroOcean**, puis saisissez l'adresse du portefeuille à suivre.

L'adresse est demandée dans l'interface d'intégration ; aucune configuration YAML n'est nécessaire. Une seule entrée est créée par adresse de portefeuille. Pour suivre plusieurs portefeuilles, ajoutez l'intégration plusieurs fois.

L'icône de l'intégration est embarquée dans `brand/icon.png` et est prise en charge localement par Home Assistant 2026.3 et versions ultérieures.

## Capteurs

| Capteur | Source | Unité |
| --- | --- | --- |
| Monero USD Price | CoinGecko | USD |
| Monero Market Cap | CoinGecko | USD |
| Monero 24h Volume | CoinGecko | USD |
| Monero Total Due | MoneroOcean | XMR |
| Monero Total Paid | MoneroOcean | XMR |
| Monero Hashrate | MoneroOcean | H/s |
| Monero Hashrate 2 | MoneroOcean | H/s |
| Monero Valid Shares | MoneroOcean | — |
| Monero Invalid Shares | MoneroOcean | — |
| Monero Last Hashrate | MoneroOcean | — |
| Monero nb_workers | MoneroOcean | — |

Le capteur `sensor.monero_nb_workers` indique le nombre de workers du portefeuille. Ses attributs contiennent la liste `workers`, avec pour chacun son identifiant MoneroOcean, les hashrates, le nombre total de hashes, les parts valides/invalides et `last_seen` (horodatage Unix en secondes). L'entrée `global` de l'API représente le compte entier, elle n'est pas comptée comme un worker.

Les données sont actualisées toutes les cinq minutes. Chaque actualisation effectue deux requêtes vers MoneroOcean (statistiques globales et liste des workers) et une vers CoinGecko ; les trois appels sont asynchrones et partent en parallèle, avec un délai maximal de dix secondes par requête.

Si une API est momentanément inaccessible ou renvoie une réponse invalide, les entités passent en indisponibilité et Home Assistant réessaie lors d'une actualisation ultérieure. Une mesure absente ou non numérique est exposée comme indisponible plutôt que de faire échouer le décodage des autres mesures.

## Données et confidentialité

L'intégration transmet l'adresse du portefeuille à l'API MoneroOcean pour demander ses statistiques. Elle interroge CoinGecko pour les données publiques de marché. Elle ne contient pas de capteurs associés à des noms de mineurs ou d'appareils spécifiques.

## Développement

Le dépôt ne fournit pas encore de suite de tests automatisés. Les modifications doivent au minimum être vérifiées avec un parseur JSON pour `manifest.json` et `strings.json`, ainsi qu'une compilation syntaxique Python.
