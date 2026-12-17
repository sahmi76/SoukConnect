from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.commande import (
    Commande,
    LigneCommande,
    StatutCommande,
)
from soukconnect.exceptions import (
    DonneesInvalidesError,
    StockInsuffisantError,
    TransitionStatutError,
)
from soukconnect.paiement import PaiementVirement
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock


@pytest.fixture
def client():
    return Client("Ahmed", "ahmed@gmail.com")


@pytest.fixture
def produit():
    return ProduitEnStock("P001", "Huile", Decimal("80"), 10)


@pytest.fixture
def panier(client, produit):
    resultat = Panier(client)
    resultat.ajouter(produit, 2)
    return resultat


@pytest.fixture
def commande(panier):
    return Commande.depuis_panier(panier)


def test_creation_commande_depuis_panier(commande, panier):
    assert commande.statut == StatutCommande.EN_ATTENTE
    assert len(commande.lignes) == 1
    assert panier.est_vide()


def test_numero_commande_unique(client):
    commande1 = Commande(
        client,
        [
            LigneCommande(
                ProduitEnStock("A", "Produit A", Decimal("10"), 5),
                Decimal("10"),
                1,
            )
        ],
    )
    commande2 = Commande(
        client,
        [
            LigneCommande(
                ProduitEnStock("B", "Produit B", Decimal("20"), 5),
                Decimal("20"),
                1,
            )
        ],
    )

    assert commande1.numero != commande2.numero


def test_refuser_panier_vide(client):
    panier_vide = Panier(client)

    with pytest.raises(DonneesInvalidesError):
        Commande.depuis_panier(panier_vide)


def test_refuser_panier_invalide():
    with pytest.raises(DonneesInvalidesError):
        Commande.depuis_panier("panier")


def test_reservation_stock(commande):
    assert commande.lignes[0].produit.stock == 8


def test_reservation_atomique(client):
    produit1 = ProduitEnStock("P1", "Produit 1", Decimal("10"), 10)
    produit2 = ProduitEnStock("P2", "Produit 2", Decimal("20"), 1)

    panier = Panier(client)
    panier.ajouter(produit1, 5)
    panier.ajouter(produit2, 1)

    # Le stock diminue apres l'ajout au panier.
    produit2.reserver(1)

    with pytest.raises(StockInsuffisantError):
        Commande.depuis_panier(panier)

    # La reservation du premier produit doit avoir ete annulee.
    assert produit1.stock == 10

    # Le stock du deuxieme produit reste a 0.
    assert produit2.stock == 0

    # Le panier doit rester intact.
    assert len(panier.lignes) == 2


def test_prix_unitaire_fige(commande):
    ligne = commande.lignes[0]

    assert ligne.prix_unitaire == Decimal("80")

    ligne.produit._prix = Decimal("100")

    assert ligne.prix_unitaire == Decimal("80")
    assert commande.sous_total() == Decimal("160")


def test_calcul_sous_total(commande):
    assert commande.sous_total() == Decimal("160")


def test_frais_livraison(commande):
    assert commande.frais_livraison() == Decimal("35")


def test_livraison_gratuite(client):
    produit = ProduitEnStock("P2", "Miel", Decimal("250"), 10)
    panier = Panier(client)
    panier.ajouter(produit, 3)

    commande = Commande.depuis_panier(panier)

    assert commande.frais_livraison() == Decimal("0")
    assert commande.total() == Decimal("750")


def test_payer_commande(commande):
    commande.payer(PaiementVirement())

    assert commande.statut == StatutCommande.PAYEE
    assert commande.historique == (
        StatutCommande.EN_ATTENTE,
        StatutCommande.PAYEE,
    )


def test_expedier_commande(commande):
    commande.payer(PaiementVirement())
    commande.expedier()

    assert commande.statut == StatutCommande.EXPEDIEE


def test_livrer_commande(commande):
    commande.payer(PaiementVirement())
    commande.expedier()
    commande.livrer()

    assert commande.statut == StatutCommande.LIVREE


def test_annuler_commande_libere_stock(commande):
    produit = commande.lignes[0].produit

    assert produit.stock == 8

    commande.annuler()

    assert commande.statut == StatutCommande.ANNULEE
    assert produit.stock == 10


def test_annuler_commande_directe_ne_libere_pas_de_stock(client):
    produit = ProduitEnStock("DIRECT", "Produit direct", Decimal("10"), 5)
    commande = Commande(
        client,
        [LigneCommande(produit, Decimal("10"), 1)],
    )

    commande.annuler()

    assert commande.statut == StatutCommande.ANNULEE
    assert produit.stock == 5


def test_refuser_paiement_deux_fois(commande):
    commande.payer(PaiementVirement())

    with pytest.raises(TransitionStatutError):
        commande.payer(PaiementVirement())


def test_refuser_expedition_avant_paiement(commande):
    with pytest.raises(TransitionStatutError):
        commande.expedier()


def test_refuser_livraison_avant_expedition(commande):
    with pytest.raises(TransitionStatutError):
        commande.livrer()


def test_refuser_annulation_apres_livraison(commande):
    commande.payer(PaiementVirement())
    commande.expedier()
    commande.livrer()

    with pytest.raises(TransitionStatutError):
        commande.annuler()


def test_refuser_paiement_apres_annulation(commande):
    commande.annuler()

    with pytest.raises(TransitionStatutError):
        commande.payer(PaiementVirement())


def test_historique_apres_cycle_complet(commande):
    commande.payer(PaiementVirement())
    commande.expedier()
    commande.livrer()

    assert commande.historique == (
        StatutCommande.EN_ATTENTE,
        StatutCommande.PAYEE,
        StatutCommande.EXPEDIEE,
        StatutCommande.LIVREE,
    )
