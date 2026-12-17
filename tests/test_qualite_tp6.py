import pytest

from soukconnect.exceptions import DonneesInvalidesError
from soukconnect.file_commandes import FileChainee, FileCommandes, FileVide
from soukconnect.paiement import PaiementMobile
from soukconnect.panier import LignePanier


def test_ligne_panier_produit_invalide():
    with pytest.raises(DonneesInvalidesError, match=r"Le produit est invalide\."):
        LignePanier(None, 1)


def test_panier_ajouter_produit_invalide(panier):
    with pytest.raises(DonneesInvalidesError, match=r"Le produit est invalide\."):
        panier.ajouter(None, 1)


def test_panier_retirer_produit_invalide(panier):
    with pytest.raises(DonneesInvalidesError, match=r"Le produit est invalide\."):
        panier.retirer(None, 1)


def test_file_chainee_defiler_vide():
    with pytest.raises(FileVide, match="La file est vide"):
        FileChainee().defiler()


def test_file_chainee_tete_vide():
    with pytest.raises(FileVide, match="La file est vide"):
        FileChainee().tete()


def test_file_commandes_prochaine_vide():
    with pytest.raises(FileVide, match="La file est vide"):
        FileCommandes().prochaine()


@pytest.mark.parametrize(
    "telephone",
    [
        "0612345678",
        "0712345678",
        "06 12 34 56 78",
    ],
)
def test_paiement_mobile_numero_valide(telephone):
    assert isinstance(PaiementMobile(telephone), PaiementMobile)


@pytest.mark.parametrize(
    "telephone",
    [
        "0512345678",
        "061234567",
        "06123456789",
        "06abcdefgh",
        "06" + "\u0661" * 8,
    ],
)
def test_paiement_mobile_numero_invalide(telephone):
    with pytest.raises(ValueError):
        PaiementMobile(telephone)
