"""Factory des moyens de paiement."""

from soukconnect.paiement import (
    MoyenPaiement,
    PaiementCarte,
    PaiementLivraison,
    PaiementMobile,
    PaiementVirement,
    PasserelleBancaire,
)


class FabriquePaiement:
    def __init__(self, passerelle: PasserelleBancaire) -> None:
        self._passerelle = passerelle

    def creer(
        self,
        moyen: str,
        numero_carte: str = "",
        telephone: str = "",
    ) -> MoyenPaiement:
        match moyen:
            case "carte":
                return PaiementCarte(numero_carte, self._passerelle)
            case "livraison":
                return PaiementLivraison()
            case "virement":
                return PaiementVirement()
            case "mobile":
                return PaiementMobile(telephone)
            case _:
                raise ValueError("Moyen de paiement inconnu.")
