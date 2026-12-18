"""US-32 : tests d'acceptation et cas limites."""

from decimal import Decimal

import pytest

from soukconnect.alerte_stock import Alerte, AlerteStock
from soukconnect.commande import Commande
from soukconnect.evenements import Evenements
from soukconnect.paiement import PaiementLivraison
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock


@pytest.fixture
def observateur():
    bus = Evenements()
    alerte = AlerteStock()
    bus.abonner("commande_payee", alerte.sur_commande_payee)
    return bus, alerte


def creer_commande(client, produit, quantite=1):
    panier = Panier(client)
    panier.ajouter(produit, quantite)
    return Commande.depuis_panier(panier)


def payer_et_publier(bus, commande):
    commande.payer(PaiementLivraison())
    bus.publier("commande_payee", commande)


def test_scenario_le_stock_passe_sous_le_seuil(youssef, mogador, observateur):
    huile = ProduitEnStock("ARG-250", "Huile d'argan", Decimal("149.90"), 6, mogador)
    bus, alerte = observateur

    commande = creer_commande(youssef, huile, 2)
    payer_et_publier(bus, commande)

    assert alerte.alertes == [Alerte(mogador.nom, "ARG-250", 4)]


def test_scenario_pas_d_alerte_au_dessus_du_seuil(youssef, huile, observateur):
    bus, alerte = observateur

    commande = creer_commande(youssef, huile)
    payer_et_publier(bus, commande)

    assert huile.stock == 19
    assert alerte.alertes == []


def test_stock_exactement_au_seuil(youssef, mogador, observateur):
    produit = ProduitEnStock("P005", "Produit", Decimal("80"), 6, mogador)
    bus, alerte = observateur

    payer_et_publier(bus, creer_commande(youssef, produit))

    assert produit.stock == 5
    assert alerte.alertes == []


def test_stock_epuise(youssef, mogador, observateur):
    produit = ProduitEnStock("P006", "Produit", Decimal("80"), 1, mogador)
    bus, alerte = observateur

    payer_et_publier(bus, creer_commande(youssef, produit))

    assert alerte.alertes == [Alerte(mogador.nom, "P006", 0)]


def test_commande_non_payee(youssef, mogador, observateur):
    produit = ProduitEnStock("P007", "Produit", Decimal("80"), 2, mogador)
    bus, alerte = observateur

    commande = creer_commande(youssef, produit)
    bus.publier("commande_payee", commande)

    assert alerte.alertes == []


@pytest.mark.parametrize("fixture", ["atelier_en_ligne", "tapis_sur_mesure"])
def test_produit_sans_stock_ignore(youssef, observateur, request, fixture):
    produit = request.getfixturevalue(fixture)
    bus, alerte = observateur

    payer_et_publier(bus, creer_commande(youssef, produit))

    assert alerte.alertes == []


def test_produit_sans_cooperative(youssef, observateur):
    produit = ProduitEnStock("P008", "Produit", Decimal("80"), 2)
    bus, alerte = observateur

    payer_et_publier(bus, creer_commande(youssef, produit))

    assert alerte.alertes == []


def test_seuil_personnalise(youssef, huile):
    alerte = AlerteStock(seuil=20)
    bus = Evenements()
    bus.abonner("commande_payee", alerte.sur_commande_payee)

    payer_et_publier(bus, creer_commande(youssef, huile))

    assert alerte.alertes == [Alerte(huile.cooperative.nom, huile.sku, 19)]


@pytest.mark.parametrize("seuil", [0, -1, True, 2.5])
def test_seuil_invalide(seuil):
    with pytest.raises(ValueError):
        AlerteStock(seuil)


def test_bus_plusieurs_abonnes():
    bus = Evenements()
    premier = []
    second = []

    bus.abonner("test", premier.append)
    bus.abonner("test", second.append)
    bus.publier("test", 42)

    assert premier == second == [42]


def test_bus_sans_abonne():
    bus = Evenements()
    bus.publier("inconnu", 42)
