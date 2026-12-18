"""Recherche par index inverse."""

from collections import defaultdict

from soukconnect.outils import mots_normalises, sans_accents
from soukconnect.produit import Produit

MOTS_VIDES = frozenset(
    {
        "a",
        "au",
        "aux",
        "d",
        "de",
        "des",
        "du",
        "en",
        "et",
        "l",
        "la",
        "le",
        "les",
        "un",
        "une",
    }
)


class IndexTexte:
    def __init__(self) -> None:
        self._index: dict[str, set[str]] = defaultdict(set)
        self._produits: dict[str, Produit] = {}

    @staticmethod
    def _mots(texte: str) -> set[str]:
        return set(mots_normalises(texte)) - MOTS_VIDES

    def indexer(self, produit: Produit) -> None:
        ancien = self._produits.get(produit.sku)
        if ancien is not None:
            for mot in self._mots(ancien.nom):
                self._index[mot].discard(produit.sku)

        self._produits[produit.sku] = produit
        for mot in self._mots(produit.nom):
            self._index[mot].add(produit.sku)

    def rechercher(self, requete: str) -> list[Produit]:
        mots = self._mots(requete)
        if not mots:
            return []

        ensembles = [self._index.get(mot, set()) for mot in mots]
        skus = set.intersection(*ensembles)

        return sorted(
            (self._produits[sku] for sku in skus),
            key=lambda p: (sans_accents(p.nom).lower(), p.sku),
        )
