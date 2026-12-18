"""Tests des services du TP8."""

from decimal import Decimal

import pytest

from soukconnect.commande import StatutCommande
from soukconnect.depots import DepotCommandes, DepotPaniers, RessourceIntrouvable
from soukconnect.evenements import Evenements
from soukconnect.exceptions import PaiementRefuseError
from soukconnect.fabrique_paiement import FabriquePaiement
from soukconnect.outils import mots_normalises, sans_accents
from soukconnect.paiement import (
    PaiementCarte,
    PaiementLivraison,
    PaiementMobile,
    PaiementVirement,
    PasserelleSimulee,
)
from soukconnect.services import ServiceCommande


@pytest.fixture
def contexte(client, produit):
    paniers = DepotPaniers()
    commandes = DepotCommandes()
    evenements = Evenements()
    identifiant, panier = paniers.creer(client)
    panier.ajouter(produit, 2)
    service = ServiceCommande(paniers, commandes, evenements)
    return paniers, commandes, evenements, identifiant, panier, service


def test_depot_panier(contexte):
    paniers, _, _, identifiant, panier, _ = contexte
    assert paniers.obtenir(identifiant) is panier


def test_panier_introuvable():
    with pytest.raises(RessourceIntrouvable):
        DepotPaniers().obtenir("absent")


def test_commande_introuvable():
    with pytest.raises(RessourceIntrouvable):
        DepotCommandes().obtenir("absente")


def test_identifiants_distincts(client):
    depot = DepotPaniers()
    premier, _ = depot.creer(client)
    second, _ = depot.creer(client)
    assert premier != second


@pytest.mark.parametrize(
    ("code", "classe"),
    [
        ("carte", PaiementCarte),
        ("livraison", PaiementLivraison),
        ("virement", PaiementVirement),
        ("mobile", PaiementMobile),
    ],
)
def test_fabrique(code, classe):
    fabrique = FabriquePaiement(PasserelleSimulee())
    moyen = fabrique.creer(
        code,
        numero_carte="4111111111111111",
        telephone="0612345678",
    )
    assert isinstance(moyen, classe)


def test_moyen_inconnu():
    fabrique = FabriquePaiement(PasserelleSimulee())
    with pytest.raises(ValueError):
        fabrique.creer("inconnu")


def test_commande_reussie(contexte, produit):
    _, commandes, evenements, identifiant, panier, service = contexte
    recus = []
    evenements.abonner("commande_payee", recus.append)
    stock_initial = produit.stock

    commande = service.passer_commande(identifiant, PaiementLivraison())

    assert commande.statut == StatutCommande.PAYEE
    assert panier.est_vide()
    assert produit.stock == stock_initial - 2
    assert commandes.obtenir(commande.numero) is commande
    assert recus == [commande]


def test_paiement_refuse(contexte, produit):
    _, _, evenements, identifiant, panier, service = contexte
    recus = []
    evenements.abonner("commande_payee", recus.append)
    stock_initial = produit.stock

    moyen = PaiementCarte(
        "4111111111111111",
        PasserelleSimulee(plafond=Decimal("1")),
    )

    with pytest.raises(PaiementRefuseError):
        service.passer_commande(identifiant, moyen)

    assert produit.stock == stock_initial
    assert panier.quantite_de(produit) == 2
    assert recus == []


def test_sans_accents():
    assert sans_accents("Th\u00e9i\u00e8re") == "Theiere"


def test_mots_normalises():
    assert mots_normalises("L'Huile d'Argan") == ["l", "huile", "d", "argan"]
