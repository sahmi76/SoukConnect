"""Hiérarchie des produits SoukConnect."""

from abc import ABC, abstractmethod
from decimal import Decimal
from typing import TYPE_CHECKING

from soukconnect.exceptions import (
    DonneesInvalidesError,
    StockInsuffisantError,
)

if TYPE_CHECKING:
    from soukconnect.cooperative import Cooperative

DELAI_EXPEDITION_JOURS = 3


class Produit(ABC):
    """Classe abstraite définissant le contrat commun des produits."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Decimal,
        cooperative: "Cooperative | None" = None,
    ) -> None:
        if not isinstance(sku, str) or not sku.strip():
            raise DonneesInvalidesError("Le SKU est obligatoire.")
        if not isinstance(nom, str) or not nom.strip():
            raise DonneesInvalidesError("Le nom du produit est obligatoire.")
        if not isinstance(prix, Decimal) or not prix.is_finite() or prix <= 0:
            raise DonneesInvalidesError("Le prix doit être un Decimal positif et fini.")

        self._sku = sku.strip()
        self._nom = nom.strip()
        self._prix = prix
        self._cooperative = cooperative

    @property
    def sku(self) -> str:
        return self._sku

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def prix(self) -> Decimal:
        return self._prix

    @property
    def cooperative(self) -> "Cooperative | None":
        return self._cooperative

    @property
    @abstractmethod
    def poids_kg(self) -> Decimal:
        """Poids du produit en kilogrammes."""

    @abstractmethod
    def delai_livraison_jours(self) -> int:
        """Délai total avant réception du produit."""

    @property
    def stock(self) -> int:
        """Stock géré : zéro pour les produits sans stock physique."""
        return 0

    @staticmethod
    def _verifier_quantite(quantite: int) -> None:
        if isinstance(quantite, bool) or not isinstance(quantite, int) or quantite <= 0:
            raise DonneesInvalidesError("La quantité doit être un entier strictement positif.")

    def est_disponible(self, quantite: int = 1) -> bool:
        self._verifier_quantite(quantite)
        return True

    def verifier_disponibilite(self, quantite: int) -> None:
        if not self.est_disponible(quantite):
            raise StockInsuffisantError(f"Stock insuffisant pour le produit {self.sku}.")

    def reserver(self, quantite: int) -> None:
        self._verifier_quantite(quantite)
        self.verifier_disponibilite(quantite)

    def liberer(self, quantite: int) -> None:
        self._verifier_quantite(quantite)

    def valeur_stock(self) -> Decimal:
        return Decimal("0")


class ProduitEnStock(Produit):
    """Produit physique dont le stock est géré."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Decimal,
        stock: int,
        cooperative: "Cooperative | None" = None,
        poids_kg: Decimal = Decimal("1"),
    ) -> None:
        super().__init__(sku, nom, prix, cooperative)

        if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
            raise DonneesInvalidesError("Le stock doit être un entier positif ou nul.")

        if not isinstance(poids_kg, Decimal) or not poids_kg.is_finite() or poids_kg <= 0:
            raise DonneesInvalidesError("Le poids doit être un Decimal positif et fini.")

        self._stock = stock
        self._poids_kg = poids_kg

    @property
    def stock(self) -> int:
        return self._stock

    @property
    def poids_kg(self) -> Decimal:
        return self._poids_kg

    def delai_livraison_jours(self) -> int:
        return DELAI_EXPEDITION_JOURS

    def est_disponible(self, quantite: int = 1) -> bool:
        self._verifier_quantite(quantite)
        return self._stock >= quantite

    def reserver(self, quantite: int) -> None:
        self._verifier_quantite(quantite)
        if not self.est_disponible(quantite):
            raise StockInsuffisantError(f"Stock insuffisant pour le produit {self.sku}.")
        self._stock -= quantite

    def liberer(self, quantite: int) -> None:
        self._verifier_quantite(quantite)
        self._stock += quantite

    def reapprovisionner(self, quantite: int) -> None:
        self._verifier_quantite(quantite)
        self._stock += quantite

    def valeur_stock(self) -> Decimal:
        return self.prix * self._stock


class ProduitSurMesure(Produit):
    """Produit fabriqué après la commande du client."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Decimal,
        delai_fabrication_jours: int,
        poids_kg: Decimal,
        cooperative: "Cooperative | None" = None,
    ) -> None:
        super().__init__(sku, nom, prix, cooperative)

        if (
            isinstance(delai_fabrication_jours, bool)
            or not isinstance(delai_fabrication_jours, int)
            or delai_fabrication_jours < 1
        ):
            raise DonneesInvalidesError("Le délai de fabrication doit être d'au moins un jour.")

        if not isinstance(poids_kg, Decimal) or not poids_kg.is_finite() or poids_kg <= 0:
            raise DonneesInvalidesError("Le poids doit être un Decimal positif et fini.")

        self._delai_fabrication_jours = delai_fabrication_jours
        self._poids_kg = poids_kg

    @property
    def poids_kg(self) -> Decimal:
        return self._poids_kg

    def delai_livraison_jours(self) -> int:
        return self._delai_fabrication_jours + DELAI_EXPEDITION_JOURS


class ProduitNumerique(Produit):
    """Produit numérique sans expédition physique."""

    @property
    def poids_kg(self) -> Decimal:
        return Decimal("0")

    def delai_livraison_jours(self) -> int:
        return 0
