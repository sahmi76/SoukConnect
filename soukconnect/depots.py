"""Depots en memoire."""

import uuid

from soukconnect.client import Client
from soukconnect.commande import Commande
from soukconnect.exceptions import SoukConnectError
from soukconnect.panier import Panier


class RessourceIntrouvable(SoukConnectError):  # noqa: N818
    """Ressource absente."""


class DepotPaniers:
    def __init__(self) -> None:
        self._paniers: dict[str, Panier] = {}

    def creer(self, client: Client) -> tuple[str, Panier]:
        identifiant = uuid.uuid4().hex
        panier = Panier(client)
        self._paniers[identifiant] = panier
        return identifiant, panier

    def obtenir(self, identifiant: str) -> Panier:
        try:
            return self._paniers[identifiant]
        except KeyError:
            raise RessourceIntrouvable("Panier introuvable.") from None


class DepotCommandes:
    def __init__(self) -> None:
        self._commandes: dict[str, Commande] = {}

    def ajouter(self, commande: Commande) -> None:
        self._commandes[commande.numero] = commande

    def obtenir(self, numero: str) -> Commande:
        try:
            return self._commandes[numero]
        except KeyError:
            raise RessourceIntrouvable("Commande introuvable.") from None
