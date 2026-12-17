"""Fixtures partagees entre les tests SoukConnect."""

from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.commande import Commande
from soukconnect.cooperative import Cooperative
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock, ProduitNumerique, ProduitSurMesure


@pytest.fixture
def client():
    return Client("Ahmed", "ahmed@gmail.com")


@pytest.fixture
def produit():
    return ProduitEnStock("P001", "Huile d'olive", Decimal("80.00"), 10)


@pytest.fixture
def panier(client):
    return Panier(client)


@pytest.fixture
def mogador():
    return Cooperative("Cooperative Argan Mogador", "Essaouira")


@pytest.fixture
def youssef():
    return Client("Youssef Alaoui", "youssef@example.ma")


@pytest.fixture
def huile(mogador):
    return ProduitEnStock("ARG-250", "Huile d'argan 250 ml", Decimal("149.90"), 20, mogador)


@pytest.fixture
def tajine():
    return ProduitEnStock(
        "POT-12",
        "Tajine de Safi",
        Decimal("220.00"),
        5,
        poids_kg=Decimal("2.5"),
    )


@pytest.fixture
def tapis_sur_mesure():
    return ProduitSurMesure("TAP-90", "Tapis Azilal sur mesure", Decimal("2400"), 21, Decimal("6"))


@pytest.fixture
def atelier_en_ligne():
    return ProduitNumerique("ATL-01", "Atelier en ligne : initiation au tissage", Decimal("150"))


@pytest.fixture
def panier_rempli(youssef, huile, tajine):
    panier = Panier(youssef)
    panier.ajouter(huile, 2)
    panier.ajouter(tajine, 1)
    return panier


@pytest.fixture
def commande_en_attente(panier_rempli):
    return Commande.depuis_panier(panier_rempli)
