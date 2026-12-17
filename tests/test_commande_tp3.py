from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.commande import Commande, StatutCommande
from soukconnect.exceptions import PaiementRefuseError, TransitionStatutError
from soukconnect.paiement import (
    PaiementCarte,
    PaiementLivraison,
    PaiementMobile,
    PaiementVirement,
    PasserelleSimulee,
)
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock
from soukconnect.remise import RemisePro, RemiseRamadan


def creer_commande(
    prix=Decimal("80"),
    quantite=2,
    remise=None,
):
    client = Client("Client test", "client@example.com")
    produit = ProduitEnStock(
        "TP3-001",
        "Produit test",
        prix,
        quantite + 5,
    )
    panier = Panier(client)
    panier.ajouter(produit, quantite)
    return Commande.depuis_panier(panier, remise=remise)


def test_paiement_carte_retourne_un_recu_et_encaisse():
    commande = creer_commande()
    passerelle = PasserelleSimulee()
    carte = PaiementCarte("4111111111111111", passerelle)

    recu = commande.payer(carte)

    assert recu.moyen == "Carte bancaire"
    assert recu.montant == commande.total()
    assert recu.encaisse is True
    assert recu.reference.startswith("TX-")
    assert commande.recu == recu
    assert commande.statut == StatutCommande.PAYEE
    assert len(passerelle.operations) == 1


def test_paiement_virement_est_enregistre_sans_encaissement():
    commande = creer_commande()

    recu = commande.payer(PaiementVirement())

    assert recu.moyen == "Virement bancaire"
    assert recu.encaisse is False
    assert recu.reference.startswith("VIR-")
    assert commande.statut == StatutCommande.PAYEE


def test_paiement_a_la_livraison():
    commande = creer_commande()

    recu = commande.payer(PaiementLivraison())

    assert recu.moyen == "Paiement à la livraison"
    assert recu.encaisse is False
    assert commande.statut == StatutCommande.PAYEE


def test_paiement_mobile():
    commande = creer_commande()

    recu = commande.payer(PaiementMobile("0612345678"))

    assert recu.moyen == "Paiement mobile"
    assert recu.encaisse is True
    assert recu.reference.startswith("MOB-")
    assert commande.statut == StatutCommande.PAYEE


def test_paiement_refuse_conserve_commande_en_attente():
    commande = creer_commande(
        prix=Decimal("2000"),
        quantite=2,
    )

    with pytest.raises(PaiementRefuseError):
        commande.payer(PaiementLivraison())

    assert commande.statut == StatutCommande.EN_ATTENTE
    assert commande.recu is None
    assert commande.historique == (StatutCommande.EN_ATTENTE,)


def test_second_paiement_ne_declenche_pas_un_second_debit():
    commande = creer_commande()
    passerelle = PasserelleSimulee()
    carte = PaiementCarte("4111111111111111", passerelle)

    commande.payer(carte)

    with pytest.raises(TransitionStatutError):
        commande.payer(carte)

    assert len(passerelle.operations) == 1


def test_remise_ramadan():
    commande = creer_commande(
        prix=Decimal("100"),
        quantite=2,
        remise=RemiseRamadan(),
    )

    assert commande.sous_total() == Decimal("170.00")
    assert commande.frais_livraison() == Decimal("35")
    assert commande.total() == Decimal("205.00")


def test_remise_professionnelle():
    commande = creer_commande(
        prix=Decimal("149.90"),
        quantite=10,
        remise=RemisePro(),
    )

    assert commande.sous_total() == Decimal("1349.10")
    assert commande.frais_livraison() == Decimal("0")
    assert commande.total() == Decimal("1349.10")


def test_commande_calcule_poids_et_delai():
    commande = creer_commande(
        prix=Decimal("80"),
        quantite=2,
    )

    assert commande.poids_kg() == Decimal("2")
    assert commande.delai_livraison_jours() == 3
