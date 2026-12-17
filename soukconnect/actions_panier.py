"""Pattern Command et historique des actions du panier."""

from __future__ import annotations

from typing import Protocol

from soukconnect.exceptions import DonneesInvalidesError
from soukconnect.panier import Panier
from soukconnect.pile import Pile
from soukconnect.produit import Produit


class Action(Protocol):
    description: str

    def executer(self) -> None: ...

    def annuler(self) -> None: ...


class AjouterArticle:
    def __init__(self, panier: Panier, produit: Produit, quantite: int = 1):
        self.panier = panier
        self.produit = produit
        self.quantite = quantite
        self.description = f"Ajout de {quantite} \u00d7 {produit.nom}"

    def executer(self) -> None:
        self.panier.ajouter(self.produit, self.quantite)

    def annuler(self) -> None:
        self.panier.retirer(self.produit, self.quantite)


class RetirerArticle:
    def __init__(self, panier: Panier, produit: Produit):
        self.panier = panier
        self.produit = produit
        self.description = f"Retrait de {produit.nom}"
        self._quantite_retiree = 0

    def executer(self) -> None:
        quantite = self.panier.quantite_de(self.produit)
        if quantite == 0:
            raise DonneesInvalidesError("Ce produit n'existe pas dans le panier.")
        self.panier.retirer(self.produit, quantite)
        self._quantite_retiree = quantite

    def annuler(self) -> None:
        self.panier.ajouter(self.produit, self._quantite_retiree)


class ChangerQuantite:
    def __init__(self, panier: Panier, produit: Produit, nouvelle_quantite: int):
        self.panier = panier
        self.produit = produit
        self.nouvelle = nouvelle_quantite
        self.description = f"Quantit\u00e9 de {produit.nom} pass\u00e9e \u00e0 {nouvelle_quantite}"
        self._ancienne = 0

    def executer(self) -> None:
        ancienne = self.panier.quantite_de(self.produit)
        self.panier.changer_quantite(self.produit, self.nouvelle)
        self._ancienne = ancienne

    def annuler(self) -> None:
        self.panier.changer_quantite(self.produit, self._ancienne)


class Historique:
    """Deux piles pour annuler et retablir les actions."""

    def __init__(self) -> None:
        self._annulables: Pile[Action] = Pile()
        self._retablissables: Pile[Action] = Pile()

    def executer(self, action: Action) -> None:
        action.executer()
        self._annulables.empiler(action)
        self._retablissables.vider()

    def annuler(self) -> str | None:
        if self._annulables.est_vide():
            return None
        action = self._annulables.sommet()
        action.annuler()
        self._annulables.depiler()
        self._retablissables.empiler(action)
        return action.description

    def retablir(self) -> str | None:
        if self._retablissables.est_vide():
            return None
        action = self._retablissables.sommet()
        action.executer()
        self._retablissables.depiler()
        self._annulables.empiler(action)
        return action.description

    def peut_annuler(self) -> bool:
        return not self._annulables.est_vide()

    def peut_retablir(self) -> bool:
        return not self._retablissables.est_vide()
