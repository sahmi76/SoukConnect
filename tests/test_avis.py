"""Tests d'acceptation et cas limites de l'US-31."""

from dataclasses import FrozenInstanceError
from decimal import Decimal

import pytest

from soukconnect.avis import AvisRefuse, ServiceAvis
from soukconnect.client import Client
from soukconnect.commande import Commande
from soukconnect.paiement import PaiementVirement
from soukconnect.panier import Panier


@pytest.fixture
def service():
    return ServiceAvis()


def livrer_commande(client, produit):
    panier = Panier(client)
    panier.ajouter(produit, 1)
    commande = Commande.depuis_panier(panier)
    commande.payer(PaiementVirement())
    commande.expedier()
    commande.livrer()
    return commande


@pytest.fixture
def commande_livree(youssef, huile):
    return livrer_commande(youssef, huile)


def test_client_livre_peut_publier(service, youssef, huile, commande_livree):
    avis = service.publier(youssef, huile, 5, "Excellent", [commande_livree])

    assert avis.commentaire == "Excellent"
    assert service.avis_visibles(huile) == [avis]
    assert service.note_moyenne(huile) == Decimal("5.0")


def test_client_non_livre_refuse(service, youssef, huile):
    with pytest.raises(AvisRefuse, match="Seul un client"):
        service.publier(youssef, huile, 5, "Excellent", [])


@pytest.mark.parametrize("note", [0, 6, True, 2.5])
def test_note_invalide(service, youssef, huile, commande_livree, note):
    with pytest.raises(AvisRefuse):
        service.publier(youssef, huile, note, "Avis", [commande_livree])


def test_avis_en_double_refuse(service, youssef, huile, commande_livree):
    service.publier(youssef, huile, 5, "Premier", [commande_livree])

    with pytest.raises(AvisRefuse, match="Un seul avis"):
        service.publier(youssef, huile, 4, "Second", [commande_livree])


def test_trois_signalements_masquent_avis(service, youssef, huile, commande_livree):
    avis = service.publier(youssef, huile, 5, "Avis", [commande_livree])

    for i in range(3):
        service.signaler(avis, Client(f"Client {i}", f"client{i}@example.ma"))

    assert not avis.visible
    assert service.avis_visibles(huile) == []
    assert service.note_moyenne(huile) is None


def test_signalements_repetes_comptent_une_fois(service, youssef, huile, commande_livree, client):
    avis = service.publier(youssef, huile, 5, "Avis", [commande_livree])

    for _ in range(3):
        service.signaler(avis, client)

    assert len(avis.signalements) == 1
    assert avis.visible


def test_commande_non_livree_refusee(service, youssef, huile, commande_en_attente):
    with pytest.raises(AvisRefuse):
        service.publier(youssef, huile, 5, "Avis", [commande_en_attente])


def test_commande_autre_client_refusee(service, client, huile, commande_livree):
    with pytest.raises(AvisRefuse):
        service.publier(client, huile, 5, "Avis", [commande_livree])


def test_produit_non_recu_refuse(service, youssef, tajine, commande_livree):
    with pytest.raises(AvisRefuse):
        service.publier(youssef, tajine, 5, "Avis", [commande_livree])


def test_moyenne_de_plusieurs_avis(service, youssef, client, huile, commande_livree):
    autre_commande = livrer_commande(client, huile)

    service.publier(youssef, huile, 5, "Excellent", [commande_livree])
    service.publier(client, huile, 4, "Bien", [autre_commande])

    assert service.note_moyenne(huile) == Decimal("4.5")


def test_aucun_avis(service, huile):
    assert service.note_moyenne(huile) is None


def test_commentaire_invalide(service, youssef, huile, commande_livree):
    with pytest.raises(AvisRefuse):
        service.publier(youssef, huile, 5, None, [commande_livree])


def test_signalement_avis_inconnu(service, youssef, huile, commande_livree):
    autre_service = ServiceAvis()
    avis = autre_service.publier(youssef, huile, 5, "Avis", [commande_livree])

    with pytest.raises(AvisRefuse):
        service.signaler(avis, youssef)


def test_note_immutable(service, youssef, huile, commande_livree):
    avis = service.publier(youssef, huile, 5, "Avis", [commande_livree])

    with pytest.raises(FrozenInstanceError):
        avis.note = 100


def test_signalements_proteges(service, youssef, huile, commande_livree):
    avis = service.publier(youssef, huile, 5, "Avis", [commande_livree])

    assert isinstance(avis.signalements, frozenset)


def test_moyenne_apres_masquage(service, youssef, client, huile, commande_livree):
    autre_commande = livrer_commande(client, huile)
    avis = service.publier(youssef, huile, 5, "Avis", [commande_livree])
    service.publier(client, huile, 3, "Correct", [autre_commande])

    assert service.note_moyenne(huile) == Decimal("4.0")

    for i in range(3):
        service.signaler(avis, Client(f"Client {i}", f"client{i}@example.ma"))

    assert service.note_moyenne(huile) == Decimal("3.0")
