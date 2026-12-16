import itertools
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum

from soukconnect.client import Client
from soukconnect.exceptions import (
    DonneesInvalidesError,
    StockInsuffisantError,
    TransitionStatutError,
)
from soukconnect.panier import Panier
from soukconnect.produit import Produit

SEUIL_LIVRAISON_GRATUITE = Decimal("500")
FRAIS_LIVRAISON = Decimal("35")


class StatutCommande(Enum):
    EN_ATTENTE = "en attente de paiement"
    PAYEE = "payée"
    EXPEDIEE = "expédiée"
    LIVREE = "livrée"
    ANNULEE = "annulée"


TRANSITIONS: dict[StatutCommande, set[StatutCommande]] = {
    StatutCommande.EN_ATTENTE: {
        StatutCommande.PAYEE,
        StatutCommande.ANNULEE,
    },
    StatutCommande.PAYEE: {
        StatutCommande.EXPEDIEE,
        StatutCommande.ANNULEE,
    },
    StatutCommande.EXPEDIEE: {
        StatutCommande.LIVREE,
    },
    StatutCommande.LIVREE: set(),
    StatutCommande.ANNULEE: set(),
}


@dataclass(frozen=True)
class LigneCommande:
    """Une ligne de commande avec un prix unitaire figé."""

    produit: Produit
    prix_unitaire: Decimal
    quantite: int

    def __post_init__(self) -> None:
        if not isinstance(self.produit, Produit):
            raise DonneesInvalidesError("Le produit de la ligne est invalide.")

        if (
            not isinstance(self.prix_unitaire, Decimal)
            or not self.prix_unitaire.is_finite()
            or self.prix_unitaire <= 0
        ):
            raise DonneesInvalidesError("Le prix unitaire est invalide.")

        if (
            isinstance(self.quantite, bool)
            or not isinstance(self.quantite, int)
            or self.quantite <= 0
        ):
            raise DonneesInvalidesError("La quantité doit être un entier positif.")

    def sous_total(self) -> Decimal:
        return self.prix_unitaire * self.quantite


class Commande:
    """Représente une commande passée par un client."""

    _numeros = itertools.count(1001)

    def __init__(self, client: Client, lignes: list[LigneCommande]) -> None:
        if not isinstance(client, Client):
            raise DonneesInvalidesError("Le client de la commande est invalide.")

        if not lignes:
            raise DonneesInvalidesError("Une commande doit contenir au moins une ligne.")

        self._numero = f"SC-{next(self._numeros)}"
        self._client = client
        self._lignes = tuple(lignes)
        self._statut = StatutCommande.EN_ATTENTE
        self._historique = [StatutCommande.EN_ATTENTE]

    @classmethod
    def depuis_panier(cls, panier: Panier) -> "Commande":
        """Crée une commande et réserve le stock de façon atomique."""
        if not isinstance(panier, Panier):
            raise DonneesInvalidesError("Le panier est invalide.")

        if panier.est_vide():
            raise DonneesInvalidesError("Le panier est vide.")

        reservees: list[tuple[Produit, int]] = []

        try:
            for ligne in panier.lignes:
                ligne.produit.reserver(ligne.quantite)
                reservees.append((ligne.produit, ligne.quantite))

        except StockInsuffisantError:
            for produit, quantite in reversed(reservees):
                produit.liberer(quantite)
            raise

        lignes_commande = [
            LigneCommande(
                produit=ligne.produit,
                prix_unitaire=ligne.produit.prix,
                quantite=ligne.quantite,
            )
            for ligne in panier.lignes
        ]

        commande = cls(panier.client, lignes_commande)
        panier.vider()

        return commande

    @property
    def numero(self) -> str:
        return self._numero

    @property
    def client(self) -> Client:
        return self._client

    @property
    def lignes(self) -> tuple[LigneCommande, ...]:
        return self._lignes

    @property
    def statut(self) -> StatutCommande:
        return self._statut

    @property
    def historique(self) -> tuple[StatutCommande, ...]:
        return tuple(self._historique)

    def sous_total(self) -> Decimal:
        return sum(
            (ligne.sous_total() for ligne in self._lignes),
            start=Decimal("0"),
        )

    def frais_livraison(self) -> Decimal:
        if self.sous_total() > SEUIL_LIVRAISON_GRATUITE:
            return Decimal("0")
        return FRAIS_LIVRAISON

    def total(self) -> Decimal:
        return self.sous_total() + self.frais_livraison()

    def _changer_statut(self, nouveau: StatutCommande) -> None:
        if nouveau not in TRANSITIONS[self._statut]:
            raise TransitionStatutError(
                f"Transition interdite : {self._statut.value} vers {nouveau.value}."
            )

        self._statut = nouveau
        self._historique.append(nouveau)

    def payer(self) -> None:
        self._changer_statut(StatutCommande.PAYEE)

    def expedier(self) -> None:
        self._changer_statut(StatutCommande.EXPEDIEE)

    def livrer(self) -> None:
        self._changer_statut(StatutCommande.LIVREE)

    def annuler(self) -> None:
        self._changer_statut(StatutCommande.ANNULEE)

        for ligne in self._lignes:
            ligne.produit.liberer(ligne.quantite)

    def __repr__(self) -> str:
        return f"Commande({self._numero}, statut={self._statut.name}, total={self.total()})"
