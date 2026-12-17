from decimal import Decimal

import pytest

from soukconnect.cooperative import Cooperative
from soukconnect.exceptions import DonneesInvalidesError
from soukconnect.produit import ProduitEnStock


def creer_produit(
    sku: str = "P001",
    nom: str = "Huile d'olive",
    prix: str = "80.00",
    stock: int = 10,
) -> ProduitEnStock:
    return ProduitEnStock(
        sku=sku,
        nom=nom,
        prix=Decimal(prix),
        stock=stock,
    )


def test_creer_cooperative_valide():
    cooperative = Cooperative("Coopérative Atlas", "Agadir")

    assert cooperative.nom == "Coopérative Atlas"
    assert cooperative.ville == "Agadir"
    assert cooperative.produits == ()


@pytest.mark.parametrize(
    ("nom", "ville"),
    [
        ("", "Agadir"),
        ("   ", "Agadir"),
        ("Atlas", ""),
        ("Atlas", "   "),
    ],
)
def test_creation_refuse_donnees_invalides(nom, ville):
    with pytest.raises(DonneesInvalidesError):
        Cooperative(nom, ville)


def test_publier_produit():
    cooperative = Cooperative("Atlas", "Agadir")
    produit = creer_produit()

    cooperative.publier(produit)

    assert len(cooperative.produits) == 1
    assert cooperative.produits[0] is produit


def test_refuser_publication_objet_invalide():
    cooperative = Cooperative("Atlas", "Agadir")

    with pytest.raises(DonneesInvalidesError):
        cooperative.publier("Huile d'olive")


def test_refuser_double_publication_meme_sku():
    cooperative = Cooperative("Atlas", "Agadir")
    produit1 = creer_produit()
    produit2 = creer_produit(nom="Huile bio")

    cooperative.publier(produit1)

    with pytest.raises(DonneesInvalidesError):
        cooperative.publier(produit2)

    assert len(cooperative.produits) == 1


def test_calculer_valeur_stock():
    cooperative = Cooperative("Atlas", "Agadir")

    cooperative.publier(creer_produit(prix="80.00", stock=10))
    cooperative.publier(
        creer_produit(
            sku="P002",
            nom="Miel",
            prix="120.00",
            stock=5,
        )
    )

    assert cooperative.valeur_stock() == Decimal("1400.00")


def test_valeur_stock_cooperative_vide():
    cooperative = Cooperative("Atlas", "Agadir")

    assert cooperative.valeur_stock() == Decimal("0")
