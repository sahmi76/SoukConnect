"""Facade du processus de commande."""

from soukconnect.commande import Commande
from soukconnect.depots import DepotCommandes, DepotPaniers
from soukconnect.evenements import Evenements
from soukconnect.exceptions import SoukConnectError
from soukconnect.paiement import MoyenPaiement
from soukconnect.remise import PolitiqueRemise


class ServiceCommande:
    def __init__(
        self,
        paniers: DepotPaniers,
        commandes: DepotCommandes,
        evenements: Evenements,
    ) -> None:
        self._paniers = paniers
        self._commandes = commandes
        self._evenements = evenements

    def passer_commande(
        self,
        identifiant_panier: str,
        moyen: MoyenPaiement,
        remise: PolitiqueRemise | None = None,
    ) -> Commande:
        panier = self._paniers.obtenir(identifiant_panier)
        lignes = panier.lignes
        commande = Commande.depuis_panier(panier, remise)

        try:
            commande.payer(moyen)
        except (SoukConnectError, ValueError):
            commande.annuler()
            for ligne in lignes:
                panier.ajouter(ligne.produit, ligne.quantite)
            raise

        self._commandes.ajouter(commande)
        self._evenements.publier("commande_payee", commande)
        return commande
