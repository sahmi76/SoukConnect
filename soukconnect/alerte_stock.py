"""Alertes de stock bas apres paiement."""

from dataclasses import dataclass

from soukconnect.commande import Commande, StatutCommande
from soukconnect.produit import ProduitEnStock


@dataclass(frozen=True)
class Alerte:
    """Alerte destinee a une cooperative."""

    cooperative: str
    sku: str
    stock_restant: int


class AlerteStock:
    """Observe les commandes payees et detecte les stocks bas."""

    def __init__(self, seuil: int = 5) -> None:
        if type(seuil) is not int or seuil <= 0:
            raise ValueError("Le seuil doit etre un entier positif.")

        self.seuil = seuil
        self.alertes: list[Alerte] = []

    def sur_commande_payee(self, commande: Commande) -> None:
        """Enregistre les alertes des produits physiques concernes."""
        if commande.statut != StatutCommande.PAYEE:
            return

        for ligne in commande.lignes:
            produit = ligne.produit

            if not isinstance(produit, ProduitEnStock):
                continue

            if produit.cooperative is None:
                continue

            if produit.stock < self.seuil:
                self.alertes.append(
                    Alerte(
                        cooperative=produit.cooperative.nom,
                        sku=produit.sku,
                        stock_restant=produit.stock,
                    )
                )
