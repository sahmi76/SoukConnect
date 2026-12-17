from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.exceptions import (
    DonneesInvalidesError,
    StockInsuffisantError,
)
from soukconnect.panier import LignePanier, Panier
from soukconnect.produit import ProduitEnStock


@pytest.fixture
def client():
    return Client("Ahmed", "ahmed@gmail.com")


@pytest.fixture
def produit():
    return ProduitEnStock("P001", "Huile d'olive", Decimal("80.00"), 10)


@pytest.fixture
def panier(client):
    return Panier(client)


def test_creer_ligne_panier_valide(produit):
    ligne = LignePanier(produit, 2)

    assert ligne.produit is produit
    assert ligne.quantite == 2
    assert ligne.sous_total() == Decimal("160.00")


@pytest.mark.parametrize("quantite", [0, -1, True, 1.5])
def test_ligne_refuse_quantite_invalide(produit, quantite):
    with pytest.raises(DonneesInvalidesError):
        LignePanier(produit, quantite)


def test_augmenter_ligne(produit):
    ligne = LignePanier(produit, 2)

    ligne.augmenter(3)

    assert ligne.quantite == 5


def test_diminuer_ligne(produit):
    ligne = LignePanier(produit, 5)

    ligne.diminuer(2)

    assert ligne.quantite == 3


def test_refuser_diminution_superieure_a_quantite(produit):
    ligne = LignePanier(produit, 2)

    with pytest.raises(DonneesInvalidesError):
        ligne.diminuer(3)

    assert ligne.quantite == 2


def test_creer_panier_valide(panier, client):
    assert panier.client is client
    assert panier.lignes == ()
    assert panier.sous_total() == Decimal("0")


def test_refuser_client_invalide():
    with pytest.raises(DonneesInvalidesError):
        Panier("Ahmed")


def test_ajouter_produit(panier, produit):
    panier.ajouter(produit, 2)

    assert len(panier.lignes) == 1
    assert panier.lignes[0].quantite == 2
    assert panier.sous_total() == Decimal("160.00")


def test_ajouter_meme_produit_augmente_quantite(panier, produit):
    panier.ajouter(produit, 2)
    panier.ajouter(produit, 3)

    assert len(panier.lignes) == 1
    assert panier.lignes[0].quantite == 5
    assert panier.sous_total() == Decimal("400.00")


def test_refuser_ajout_stock_insuffisant(panier, produit):
    with pytest.raises(StockInsuffisantError):
        panier.ajouter(produit, 11)

    assert panier.lignes == ()


def test_refuser_ajout_quantite_cumulee_superieure_stock(panier, produit):
    panier.ajouter(produit, 7)

    with pytest.raises(StockInsuffisantError):
        panier.ajouter(produit, 4)

    assert panier.lignes[0].quantite == 7


def test_retirer_partiellement_produit(panier, produit):
    panier.ajouter(produit, 5)

    panier.retirer(produit, 2)

    assert panier.lignes[0].quantite == 3
    assert panier.sous_total() == Decimal("240.00")


def test_retirer_totalement_produit(panier, produit):
    panier.ajouter(produit, 3)

    panier.retirer(produit, 3)

    assert panier.lignes == ()
    assert panier.sous_total() == Decimal("0")


def test_refuser_retrait_produit_absent(panier, produit):
    with pytest.raises(DonneesInvalidesError):
        panier.retirer(produit, 1)


def test_refuser_retrait_superieur_quantite(panier, produit):
    panier.ajouter(produit, 2)

    with pytest.raises(DonneesInvalidesError):
        panier.retirer(produit, 3)

    assert panier.lignes[0].quantite == 2


def test_stock_non_reserve_par_le_panier(panier, produit):
    panier.ajouter(produit, 4)

    assert produit.stock == 10
