"""TP6 : structure AAA et doublures de test."""

from decimal import Decimal
from unittest.mock import Mock

import pytest

from soukconnect.commande import StatutCommande
from soukconnect.exceptions import PaiementRefuseError
from soukconnect.paiement import PaiementCarte, PasserelleBancaire, PasserelleSimulee

CARTE = "4111 1111 1111 1111"


def test_parcours_complet_aaa(commande_en_attente, huile, tajine):
    # Arrange
    passerelle = PasserelleSimulee()

    # Act
    recu = commande_en_attente.payer(PaiementCarte(CARTE, passerelle))
    commande_en_attente.expedier()

    # Assert
    assert commande_en_attente.statut is StatutCommande.EXPEDIEE
    assert recu.montant == Decimal("519.80")
    assert recu.encaisse is True
    assert (huile.stock, tajine.stock) == (18, 4)


def test_mock_la_passerelle_est_appelee_une_fois_avec_le_bon_montant(
    commande_en_attente,
):
    passerelle = Mock(spec=PasserelleBancaire)
    passerelle.debiter.return_value = "TX-TEST"

    recu = commande_en_attente.payer(PaiementCarte(CARTE, passerelle))

    passerelle.debiter.assert_called_once_with("tok-1111", Decimal("519.80"))
    assert recu.reference == "TX-TEST"


def test_stub_un_refus_de_la_banque_laisse_la_commande_en_attente(
    commande_en_attente,
):
    passerelle = Mock(spec=PasserelleBancaire)
    passerelle.debiter.side_effect = PaiementRefuseError("Carte refusee")

    with pytest.raises(PaiementRefuseError):
        commande_en_attente.payer(PaiementCarte(CARTE, passerelle))

    assert commande_en_attente.statut is StatutCommande.EN_ATTENTE
    assert commande_en_attente.recu is None


@pytest.mark.parametrize(
    "plafond, montant, accepte",
    [
        ("1000", "999.99", True),
        ("1000", "1000", True),
        ("1000", "1000.01", False),
    ],
    ids=["sous-le-plafond", "au-plafond", "au-dessus"],
)
def test_bornes_du_plafond_de_la_passerelle(plafond, montant, accepte):
    passerelle = PasserelleSimulee(plafond=Decimal(plafond))

    if accepte:
        reference = passerelle.debiter("tok-0000", Decimal(montant))
        assert reference.startswith("TX-")
    else:
        with pytest.raises(PaiementRefuseError):
            passerelle.debiter("tok-0000", Decimal(montant))
        assert passerelle.operations == []
