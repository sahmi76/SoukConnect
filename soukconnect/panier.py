from decimal import Decimal

from soukconnect.client import Client
from soukconnect.exceptions import DonneesInvalidesError
from soukconnect.produit import Produit

_PRODUIT_INVALIDE = "Le produit est invalide."


class LignePanier:
    """Représente une ligne dans un panier."""

    def __init__(self, produit: Produit, quantite: int) -> None:
        if not isinstance(produit, Produit):
            raise DonneesInvalidesError(_PRODUIT_INVALIDE)

        self._verifier_quantite(quantite)

        self._produit = produit
        self._quantite = quantite

    @staticmethod
    def _verifier_quantite(quantite: int) -> None:
        if isinstance(quantite, bool) or not isinstance(quantite, int) or quantite <= 0:
            raise DonneesInvalidesError("La quantité doit être un entier strictement positif.")

    @property
    def produit(self) -> Produit:
        return self._produit

    @property
    def quantite(self) -> int:
        return self._quantite

    def augmenter(self, quantite: int) -> None:
        self._verifier_quantite(quantite)
        self._quantite += quantite

    def diminuer(self, quantite: int) -> None:
        self._verifier_quantite(quantite)

        if quantite > self._quantite:
            raise DonneesInvalidesError("La quantité à retirer dépasse celle de la ligne.")

        self._quantite -= quantite

    def sous_total(self) -> Decimal:
        return self._produit.prix * self._quantite


class Panier:
    """Représente le panier d'un client."""

    def __init__(self, client: Client) -> None:
        if not isinstance(client, Client):
            raise DonneesInvalidesError("Le client est invalide.")

        self._client = client
        self._lignes: dict[str, LignePanier] = {}

    @property
    def client(self) -> Client:
        return self._client

    @property
    def lignes(self) -> tuple[LignePanier, ...]:
        return tuple(self._lignes.values())

    def ajouter(self, produit: Produit, quantite: int) -> None:
        if not isinstance(produit, Produit):
            raise DonneesInvalidesError(_PRODUIT_INVALIDE)

        LignePanier._verifier_quantite(quantite)

        ligne = self._lignes.get(produit.sku)

        if ligne is not None:
            if ligne.produit is not produit:
                raise DonneesInvalidesError("Un autre produit utilise déjà ce SKU dans le panier.")

            nouvelle_quantite = ligne.quantite + quantite
        else:
            nouvelle_quantite = quantite

        if not produit.est_disponible(nouvelle_quantite):
            from soukconnect.exceptions import StockInsuffisantError

            raise StockInsuffisantError(f"Stock insuffisant pour le produit {produit.sku}.")

        if ligne is not None:
            ligne.augmenter(quantite)
        else:
            self._lignes[produit.sku] = LignePanier(produit, quantite)

    def retirer(self, produit: Produit, quantite: int) -> None:
        if not isinstance(produit, Produit):
            raise DonneesInvalidesError(_PRODUIT_INVALIDE)

        LignePanier._verifier_quantite(quantite)

        ligne = self._lignes.get(produit.sku)

        if ligne is None or ligne.produit is not produit:
            raise DonneesInvalidesError("Ce produit n'existe pas dans le panier.")

        ligne.diminuer(quantite)

        if ligne.quantite == 0:
            del self._lignes[produit.sku]

    def sous_total(self) -> Decimal:
        return sum(
            (ligne.sous_total() for ligne in self._lignes.values()),
            start=Decimal("0"),
        )

    def est_vide(self) -> bool:
        """Indique si le panier ne contient aucune ligne."""
        return not self._lignes

    def vider(self) -> None:
        """Supprime toutes les lignes du panier."""
        self._lignes.clear()

    def quantite_de(self, produit: Produit) -> int:
        """Retourne la quantite du produit dans le panier."""
        ligne = self._lignes.get(produit.sku)
        if ligne is None or ligne.produit is not produit:
            return 0
        return ligne.quantite

    def changer_quantite(self, produit: Produit, quantite: int) -> None:
        """Modifie la quantite d'un produit present dans le panier."""
        LignePanier._verifier_quantite(quantite)
        ancienne = self.quantite_de(produit)

        if ancienne == 0:
            raise DonneesInvalidesError("Ce produit n'existe pas dans le panier.")

        if quantite > ancienne:
            self.ajouter(produit, quantite - ancienne)
        elif quantite < ancienne:
            self.retirer(produit, ancienne - quantite)
