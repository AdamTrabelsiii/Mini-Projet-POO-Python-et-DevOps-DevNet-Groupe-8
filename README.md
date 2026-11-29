# IP Address Application (IPv4 / IPv6)

Mini-projet POO/Python + DevOps/DevNet — Cisco DevNet 4.9.4 Project Activity 3 : Social Coding (option 2).

Application Python orientée objet qui interroge des API REST publiques pour afficher
l'adresse IP publique (IPv4 et IPv6) de la machine, sa localisation approximative et son opérateur.

## Installation

```bash
git clone <URL_DU_DEPOT>
cd ip-address-app
python3 -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## Utilisation

```bash
python3 main.py
```

Menu : 1) IPv4, 2) IPv6, 3) les deux avec détails, 4) consulter une IP de son choix, 5) historique, 6) export JSON (`ip_info.json`), q) quitter.
Si la connexion n'a pas d'IPv6, l'application affiche un message clair (ce n'est pas un crash).

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Architecture

```
main.py              point d'entrée
ipapp/
  exceptions.py      IPAppError, ApiError, IPNotAvailableError
  api_client.py      ApiClient : classe de base HTTP (requests, timeout, erreurs)
  services.py        PublicIPService (ipify), GeoLocationService (ipinfo.io) -> héritent d'ApiClient
  models.py          IPAddressInfo : encapsulation + validation (module ipaddress)
  cli.py             IPApplication : menu interactif
tests/               tests unitaires (API simulées avec unittest.mock)
```

Concepts POO utilisés : classes et objets, héritage (`ApiClient`), encapsulation
(attribut privé `__ip`, propriétés), exceptions personnalisées, séparation des responsabilités.

## Lien avec le lab 4.9.2 (Integrate a REST API in a Python Application)

| Technique du lab | Où dans le projet |
| --- | --- |
| `urllib.parse.urlencode` pour construire l'URL | `ApiClient._build_url()` |
| `requests.get(url)`, `.json()`, `.status_code` | `ApiClient._get_json()` |
| Fonction réutilisable (`geocoding()`) | `PublicIPService`, `GeoLocationService` |
| Message d'erreur de l'API (`json_data["message"]`) | `ApiClient._get_json()` -> `ApiError` |
| Clés absentes (`if "state" in ...`) | `data.get("city")` dans `GeoLocationService.get_info()` |
| Saisie vide (`while location == ""`) | `IPApplication._ask_address()` |
| Boucle `while True` + `q`/`quit` | `IPApplication.run()` |
| Boucle `for` sur une liste | `IPApplication._show_history()` |
| Affichage de l'URL de requête (vérifiable dans le navigateur) | `IPApplication._print_request()` |
| `"{:.2f}".format(...)` | temps de réponse et numérotation de l'historique |
| JSONView : explorer le JSON dans le navigateur | à montrer dans la présentation |

Différence volontaire : le lab est procédural (un script, des tuples). Ici le même savoir-faire
est organisé en POO (classes, héritage, encapsulation, exceptions personnalisées).

## API utilisées (sans clé)

- ipify : `https://api.ipify.org`, `https://api6.ipify.org`
- ipinfo.io : `https://ipinfo.io/<ip>/json`

## Backlog (améliorations futures)

- Cache des réponses
- Interface graphique ou web
- Support d'autres fournisseurs d'API

## Workflow Git

Branche `main` protégée, une branche par fonctionnalité (`feature/...`),
Pull Request + revue de code par un autre membre avant fusion.