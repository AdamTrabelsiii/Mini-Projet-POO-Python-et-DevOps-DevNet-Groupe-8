"""Interface en ligne de commande (menu interactif)."""
import ipaddress
import json

from .exceptions import IPAppError
from .services import PublicIPService, GeoLocationService


class IPApplication:
    MENU = ("\n=== IP Address Application ===\n"
            "1. Mon IPv4 publique\n"
            "2. Mon IPv6 publique\n"
            "3. Les deux avec détails\n"
            "4. Consulter une adresse IP de mon choix\n"
            "5. Historique des consultations\n"
            "6. Exporter en JSON\n"
            "q. Quitter\n")
    SEPARATOR = "=" * 49

    def __init__(self):
        self._ip_service = PublicIPService()
        self._geo_service = GeoLocationService()
        self._history = []

    # ---------- affichage ----------
    def _print_request(self, service):
        """Affiche l'URL et le temps de réponse (vérifiable dans le navigateur)."""
        if service.last_url:
            print("Requête API : " + service.last_url)
        if service.last_elapsed is not None:
            print("Temps de réponse : {0:.2f} s".format(service.last_elapsed))

    def _show(self, getter):
        """getter : fonction qui renvoie une adresse IP (str)."""
        try:
            address = getter()
            self._print_request(self._ip_service)
            info = self._geo_service.get_info(address)
            self._print_request(self._geo_service)
            self._history.append(info)
            print(self.SEPARATOR)
            print(info)
            print(self.SEPARATOR)
        except IPAppError as err:
            print(f"[!] {err}")


    @staticmethod
    def _ask_address():
        """Demande une adresse tant que la saisie est vide (étape 14 du lab)."""
        address = input("Adresse IP (q pour annuler) : ").strip()
        while address == "":
            address = input("Entrez l'adresse à nouveau : ").strip()
        if address.lower() in ("q", "quit"):
            return None
        try:
            ipaddress.ip_address(address)
        except ValueError:
            print("[!] Adresse IP invalide.")
            return None
        return address

   
    def _lookup_custom(self):
        address = self._ask_address()
        if address is not None:
            try:
                info = self._geo_service.get_info(address)
            except IPAppError as err:
                print(f"[!] {err}")
                return
            self._print_request(self._geo_service)
            self._history.append(info)
            print(self.SEPARATOR)
            print(info)
            print(self.SEPARATOR)

    def _show_history(self):
        if not self._history:
            print("Historique vide.")
            return
       
        for number, info in enumerate(self._history, start=1):
            print("{0}. IPv{1} {2} ({3})".format(
                number, info.version, info.address, info.country or "pays inconnu"))

    def _export(self, filename="ip_info.json"):
        if not self._history:
            print("Rien à exporter : consultez d'abord une adresse.")
            return
        with open(filename, "w", encoding="utf-8") as f:
            json.dump([i.to_dict() for i in self._history], f,
                      indent=2, ensure_ascii=False)
        print(f"Résultats exportés dans {filename}")

    def run(self):
        while True:
            print(self.MENU)
            choice = input("Votre choix : ").strip().lower()
            if choice in ("q", "quit"):
                break
            elif choice == "1":
                self._show(self._ip_service.get_ipv4)
            elif choice == "2":
                self._show(self._ip_service.get_ipv6)
            elif choice == "3":
                self._show(self._ip_service.get_ipv4)
                self._show(self._ip_service.get_ipv6)
            elif choice == "4":
                self._lookup_custom()
            elif choice == "5":
                self._show_history()
            elif choice == "6":
                self._export()
            else:
                print("Choix invalide.")
