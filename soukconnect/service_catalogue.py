"""Recherche multicritere du catalogue."""

from decimal import Decimal

from soukconnect.arbre_prix import ArbrePrix
from soukconnect.catalogue import Catalogue
from soukconnect.categories import Categorie
from soukconnect.produit import Produit
from soukconnect.recherche import IndexTexte


class ServiceCatalogue:
    def __init__(
        self,
        catalogue: Catalogue,
        categories: Categorie,
    ) -> None:
        self.catalogue = catalogue
        self.categories = categories
        self._arbre = ArbrePrix()
        self._index = IndexTexte()
        self._categorie_de: dict[str, str] = {}

        for produit in catalogue:
            self._arbre.inserer(produit)
            self._index.indexer(produit)

        pile = [categories]
        while pile:
            noeud = pile.pop()
            for produit in noeud.produits:
                self._categorie_de[produit.sku] = noeud.nom
            pile.extend(noeud.enfants)

    def categorie_de(self, produit: Produit) -> str | None:
        return self._categorie_de.get(produit.sku)

    def rechercher(
        self,
        texte: str | None = None,
        categorie: str | None = None,
        prix_min: Decimal | None = None,
        prix_max: Decimal | None = None,
    ) -> list[Produit]:
        if prix_min is not None or prix_max is not None:
            bas = prix_min if prix_min is not None else Decimal("0")
            haut = prix_max if prix_max is not None else self._arbre.maximum()

            if haut is None or bas > haut:
                return []

            produits = self._arbre.rechercher_intervalle(bas, haut)
        else:
            produits = list(self.catalogue)

        if categorie:
            noeud = self.categories.trouver(categorie)
            if noeud is None:
                return []

            skus = {p.sku for p in noeud.tous_les_produits()}
            produits = [p for p in produits if p.sku in skus]

        if texte:
            skus = {p.sku for p in self._index.rechercher(texte)}
            produits = [p for p in produits if p.sku in skus]

        return sorted(produits, key=lambda p: (p.prix, p.sku))
