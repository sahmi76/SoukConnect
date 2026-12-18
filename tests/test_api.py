"""Tests HTTP de l'API SoukConnect."""

import pytest
from fastapi.testclient import TestClient

from soukconnect.api import creer_app

BASE = "/api/v1"


@pytest.fixture
def http():
    with TestClient(creer_app()) as client:
        yield client


@pytest.fixture
def panier_id(http):
    reponse = http.post(f"{BASE}/paniers")
    assert reponse.status_code == 201
    return reponse.json()["id"]


def ajouter(http, panier_id, sku="ARG-250", quantite=1):
    return http.post(
        f"{BASE}/paniers/{panier_id}/lignes",
        json={"sku": sku, "quantite": quantite},
    )


@pytest.fixture
def commande(http, panier_id):
    assert ajouter(http, panier_id).status_code == 200
    reponse = http.post(
        f"{BASE}/commandes",
        json={"panier_id": panier_id, "moyen": "livraison"},
    )
    assert reponse.status_code == 201
    return reponse.json()


def test_catalogue(http):
    reponse = http.get(f"{BASE}/produits")
    assert reponse.status_code == 200
    assert len(reponse.json()) == 12


def test_detail_produit(http):
    reponse = http.get(f"{BASE}/produits/ARG-250")
    assert reponse.status_code == 200
    assert reponse.json()["prix"] == 14990


def test_produit_absent(http):
    assert http.get(f"{BASE}/produits/ABSENT").status_code == 404


def test_recherche(http):
    reponse = http.get(f"{BASE}/produits", params={"q": "argan alimentaire"})
    assert reponse.status_code == 200
    assert [p["sku"] for p in reponse.json()] == ["ARG-260"]


def test_filtre_prix(http):
    reponse = http.get(f"{BASE}/produits", params={"prixMax": 15000})
    assert reponse.status_code == 200
    assert reponse.json()
    assert all(p["prix"] <= 15000 for p in reponse.json())


def test_categories(http):
    reponse = http.get(f"{BASE}/categories")
    assert reponse.status_code == 200
    assert reponse.json()["nombre_produits"] == 12


def test_panier(http, panier_id):
    reponse = http.get(f"{BASE}/paniers/{panier_id}")
    assert reponse.status_code == 200
    assert reponse.json()["lignes"] == []


def test_panier_absent(http):
    assert http.get(f"{BASE}/paniers/absent").status_code == 404


def test_ajout(http, panier_id):
    reponse = ajouter(http, panier_id, quantite=2)
    assert reponse.status_code == 200
    assert reponse.json()["sous_total"] == 29980


@pytest.mark.parametrize("quantite", [0, -1, 100, True])
def test_quantite_invalide(http, panier_id, quantite):
    assert ajouter(http, panier_id, quantite=quantite).status_code == 422


def test_stock_insuffisant(http, panier_id):
    assert ajouter(http, panier_id, quantite=99).status_code == 409


def test_retrait(http, panier_id):
    assert ajouter(http, panier_id).status_code == 200
    reponse = http.delete(f"{BASE}/paniers/{panier_id}/lignes/ARG-250")
    assert reponse.status_code == 200
    assert reponse.json()["lignes"] == []


def test_commande(http, commande):
    assert commande["total"] == 18490
    assert commande["frais_livraison"] == 3500
    numero = commande["numero"]
    assert http.get(f"{BASE}/commandes/{numero}").status_code == 200


def test_acces_refuse(http, commande):
    numero = commande["numero"]
    reponse = http.get(
        f"{BASE}/commandes/{numero}",
        headers={"X-Client-Email": "autre@example.ma"},
    )
    assert reponse.status_code == 403


def test_expedition(http, commande):
    numero = commande["numero"]
    url = f"{BASE}/commandes/{numero}/expedition"
    assert http.post(url).status_code == 200
    assert http.post(url).status_code == 409


def test_annulation(http, commande):
    numero = commande["numero"]
    assert http.delete(f"{BASE}/commandes/{numero}").status_code == 204
    reponse = http.get(f"{BASE}/produits/ARG-250")
    assert reponse.json()["stock"] == 40


def test_paiement_refuse(http, panier_id):
    assert ajouter(http, panier_id, quantite=30).status_code == 200

    reponse = http.post(
        f"{BASE}/commandes",
        json={"panier_id": panier_id, "moyen": "livraison"},
    )

    assert reponse.status_code == 402
    assert http.get(f"{BASE}/produits/ARG-250").json()["stock"] == 40
    panier = http.get(f"{BASE}/paniers/{panier_id}").json()
    assert panier["nombre_articles"] == 30


def test_assistant_tapis(http):
    reponse = http.post(
        f"{BASE}/assistant/questions",
        json={"question": "Puis-je retourner un tapis ?"},
    )
    assert reponse.status_code == 200
    resultat = reponse.json()
    assert "sur mesure" in resultat["reponse"]
    assert "ni repris" in resultat["reponse"]
    assert resultat["sources"]
    assert resultat["score"] >= 0.12


def test_assistant_hors_sujet(http):
    reponse = http.post(
        f"{BASE}/assistant/questions",
        json={"question": "Quelle est la capitale de Jupiter ?"},
    )
    assert reponse.status_code == 200
    assert reponse.json()["sources"] == []


def test_assistant_question_vide(http):
    reponse = http.post(
        f"{BASE}/assistant/questions",
        json={"question": ""},
    )
    assert reponse.status_code == 422
