from decimal import Decimal

from soukconnect.exceptions import DonneesInvalidesError
from soukconnect.produit import Produit


class Cooperative:
    """Représente une coopérative qui publie des produits."""

    def __init__(self, nom: str, ville: str) -> None:
        if not isinstance(nom, str) or not nom.strip():
            raise DonneesInvalidesError("Le nom de la coopérative est obligatoire.")

        if not isinstance(ville, str) or not ville.strip():
            raise DonneesInvalidesError("La ville de la coopérative est obligatoire.")

        self._nom = nom.strip()
        self._ville = ville.strip()
        self._produits: dict[str, Produit] = {}

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def ville(self) -> str:
        return self._ville

    @property
    def produits(self) -> tuple[Produit, ...]:
        return tuple(self._produits.values())

    def publier(self, produit: Produit) -> None:
        """Ajoute un produit au catalogue de la coopérative."""
        if not isinstance(produit, Produit):
            raise DonneesInvalidesError("Seul un objet Produit peut être publié.")

        if produit.sku in self._produits:
            raise DonneesInvalidesError(f"Le produit {produit.sku} est déjà publié.")

        self._produits[produit.sku] = produit

    def valeur_stock(self) -> Decimal:
        """Calcule la valeur totale du stock de la coopérative."""
        return sum(
            (produit.prix * produit.stock for produit in self._produits.values()),
            start=Decimal("0"),
        )
