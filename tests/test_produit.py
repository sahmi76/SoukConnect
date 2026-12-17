from decimal import Decimal

import pytest

from soukconnect.exceptions import (
    DonneesInvalidesError,
    StockInsuffisantError,
)
from soukconnect.produit import (
    Produit,
    ProduitEnStock,
    ProduitNumerique,
    ProduitSurMesure,
)


def creer_produit() -> ProduitEnStock:
    return ProduitEnStock("P001", "Miel", Decimal("45.50"), 10)


def test_produit_est_abstrait() -> None:
    with pytest.raises(TypeError):
        Produit("P001", "Miel", Decimal("45.50"))


def test_creer_produit_en_stock_valide() -> None:
    produit = creer_produit()

    assert produit.sku == "P001"
    assert produit.nom == "Miel"
    assert produit.prix == Decimal("45.50")
    assert produit.stock == 10


@pytest.mark.parametrize(
    ("sku", "nom", "prix", "stock"),
    [
        ("", "Miel", Decimal("45.50"), 10),
        ("P001", "", Decimal("45.50"), 10),
        ("P001", "Miel", 45.50, 10),
        ("P001", "Miel", Decimal("0"), 10),
        ("P001", "Miel", Decimal("-5"), 10),
        ("P001", "Miel", Decimal("NaN"), 10),
        ("P001", "Miel", Decimal("45.50"), -1),
        ("P001", "Miel", Decimal("45.50"), True),
    ],
)
def test_creation_refuse_donnees_invalides(
    sku: str,
    nom: str,
    prix: Decimal,
    stock: int,
) -> None:
    with pytest.raises(DonneesInvalidesError):
        ProduitEnStock(sku, nom, prix, stock)


def test_reserver_diminue_le_stock() -> None:
    produit = creer_produit()

    produit.reserver(3)

    assert produit.stock == 7


def test_reserver_refuse_stock_insuffisant() -> None:
    produit = creer_produit()

    with pytest.raises(StockInsuffisantError):
        produit.reserver(11)

    assert produit.stock == 10


def test_liberer_augmente_le_stock() -> None:
    produit = creer_produit()
    produit.reserver(3)

    produit.liberer(3)

    assert produit.stock == 10


def test_reapprovisionner_augmente_le_stock() -> None:
    produit = creer_produit()

    produit.reapprovisionner(5)

    assert produit.stock == 15


@pytest.mark.parametrize("quantite", [0, -1, True, 1.5])
def test_operations_refusent_quantite_invalide(quantite: int) -> None:
    produit = creer_produit()

    with pytest.raises(DonneesInvalidesError):
        produit.reserver(quantite)


def test_est_disponible() -> None:
    produit = creer_produit()

    assert produit.est_disponible(5) is True
    assert produit.est_disponible(11) is False


def test_produit_sur_mesure_est_toujours_disponible() -> None:
    produit = ProduitSurMesure(
        "TAP-90",
        "Tapis Azilal",
        Decimal("2400"),
        21,
        Decimal("6"),
    )

    assert produit.est_disponible(50) is True


def test_delai_produit_sur_mesure() -> None:
    produit = ProduitSurMesure(
        "TAP-90",
        "Tapis Azilal",
        Decimal("2400"),
        21,
        Decimal("6"),
    )

    assert produit.delai_livraison_jours() == 24


def test_produit_numerique_ne_pese_rien() -> None:
    produit = ProduitNumerique(
        "ATL-01",
        "Atelier en ligne",
        Decimal("150"),
    )

    assert produit.poids_kg == 0
    assert produit.delai_livraison_jours() == 0
    assert produit.est_disponible() is True
