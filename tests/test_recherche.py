"""Tests de recherche et de filtrage."""

from decimal import Decimal

import pytest

from soukconnect.catalogue import Catalogue
from soukconnect.categories import Categorie
from soukconnect.produit import ProduitEnStock
from soukconnect.recherche import IndexTexte
from soukconnect.service_catalogue import ServiceCatalogue


@pytest.fixture
def service():
    catalogue = Catalogue()
    racine = Categorie("Catalogue")
    terroir = racine.ajouter_sous_categorie("Terroir")
    artisanat = racine.ajouter_sous_categorie("Artisanat")

    for sku, nom, prix, categorie in [
        ("ARG-250", "Huile d'argan cosm\u00e9tique", "150", terroir),
        ("ARG-260", "Huile d'argan alimentaire", "180", terroir),
        ("POT-12", "Tajine de Safi \u00e9maill\u00e9", "220", artisanat),
        ("THE-01", "Th\u00e9i\u00e8re en cuivre", "300", artisanat),
    ]:
        produit = ProduitEnStock(sku, nom, Decimal(prix), 10)
        catalogue.ajouter(produit)
        categorie.ajouter_produit(produit)

    return ServiceCatalogue(catalogue, racine)


def test_index(service):
    index = IndexTexte()
    for produit in service.catalogue:
        index.indexer(produit)

    assert [p.sku for p in index.rechercher("argan")] == ["ARG-260", "ARG-250"]


@pytest.mark.parametrize(
    ("texte", "skus"),
    [
        ("argan alimentaire", ["ARG-260"]),
        ("THEIERE", ["THE-01"]),
        ("emaille", ["POT-12"]),
        ("babouches", []),
        ("de la", []),
    ],
)
def test_recherche(service, texte, skus):
    assert [p.sku for p in service.rechercher(texte=texte)] == skus


def test_catalogue_complet(service):
    assert len(service.rechercher()) == 4


def test_categorie(service):
    assert len(service.rechercher(categorie="Terroir")) == 2
    assert service.rechercher(categorie="Inconnue") == []


def test_prix(service):
    produits = service.rechercher(
        prix_min=Decimal("150"),
        prix_max=Decimal("220"),
    )
    assert [p.sku for p in produits] == ["ARG-250", "ARG-260", "POT-12"]


def test_prix_minimum(service):
    assert len(service.rechercher(prix_min=Decimal("220"))) == 2


def test_prix_maximum(service):
    assert len(service.rechercher(prix_max=Decimal("180"))) == 2


def test_intervalle_vide(service):
    assert service.rechercher(prix_min=Decimal("500")) == []


def test_filtres_combines(service):
    produits = service.rechercher(
        texte="argan",
        categorie="Terroir",
        prix_max=Decimal("160"),
    )
    assert [p.sku for p in produits] == ["ARG-250"]


def test_categorie_de(service):
    produit = service.catalogue.trouver("ARG-250")
    assert service.categorie_de(produit) == "Terroir"


def test_reindexation():
    index = IndexTexte()
    index.indexer(ProduitEnStock("P001", "Huile", Decimal("10"), 1))
    index.indexer(ProduitEnStock("P001", "Tajine", Decimal("10"), 1))
    assert index.rechercher("huile") == []
    assert len(index.rechercher("tajine")) == 1
