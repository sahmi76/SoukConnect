from decimal import Decimal

from soukconnect.exceptions import (
    DonneesInvalidesError,
    StockInsuffisantError,
)


class Produit:
    """Représente un produit publié sur SoukConnect."""

    def __init__(
        self,
        sku: str,
        nom: str,
        prix: Decimal,
        stock: int,
    ) -> None:
        if not isinstance(sku, str) or not sku.strip():
            raise DonneesInvalidesError("Le SKU est obligatoire.")

        if not isinstance(nom, str) or not nom.strip():
            raise DonneesInvalidesError("Le nom du produit est obligatoire.")

        if not isinstance(prix, Decimal) or not prix.is_finite() or prix <= 0:
            raise DonneesInvalidesError("Le prix doit être un Decimal positif et fini.")

        if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
            raise DonneesInvalidesError("Le stock doit être un entier positif ou nul.")

        self._sku = sku.strip()
        self._nom = nom.strip()
        self._prix = prix
        self._stock = stock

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
    def stock(self) -> int:
        return self._stock

    def est_disponible(self, quantite: int) -> bool:
        """Vérifie si la quantité demandée est disponible."""
        self._verifier_quantite(quantite)
        return self._stock >= quantite

    def reserver(self, quantite: int) -> None:
        """Réserve une quantité de stock."""
        self._verifier_quantite(quantite)

        if not self.est_disponible(quantite):
            raise StockInsuffisantError(f"Stock insuffisant pour le produit {self._sku}.")

        self._stock -= quantite

    def liberer(self, quantite: int) -> None:
        """Libère une quantité précédemment réservée."""
        self._verifier_quantite(quantite)
        self._stock += quantite

    def reapprovisionner(self, quantite: int) -> None:
        """Ajoute une quantité au stock."""
        self._verifier_quantite(quantite)
        self._stock += quantite

    @staticmethod
    def _verifier_quantite(quantite: int) -> None:
        """Vérifie qu'une quantité est un entier strictement positif."""
        if isinstance(quantite, bool) or not isinstance(quantite, int) or quantite <= 0:
            raise DonneesInvalidesError("La quantité doit être un entier strictement positif.")
