
# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.

Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

## Équipe

| Nom | Compte GitHub | Rôle au TP1 |
|---|---|---|
| Yassine Sahmi | @sahmi76 | Pilote (travail individuel) |

## Installer le projet

```bash
git clone https://github.com/sahmi76/SoukConnect.git
cd SoukConnect
python -m venv .venv
```

Windows (PowerShell) :

```powershell
.\.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```bash
python -m pip install -r requirements.txt
```

## Lancer les tests

```bash
python -m pytest
```

## Structure du dépôt

```text
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           pages web (ateliers A1 à A3, interface du TP8)
docs/          conception, mesures, documentation
mesures/       scripts de mesure et evaluation RAG
donnees/       catalogue, FAQ et jeu d'evaluation
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git
- [x] TP2 · Modèle objet
- [x] TP3 · Héritage et interfaces
- [x] TP4 · Structures linéaires
- [x] TP5 · Arbres et complexité
- [x] TP6 · Tests et qualité
- [ ] TP7 · Travail collaboratif
- [x] TP8 · API web et volet IA

## Qualité du code - TP6

| Indicateur | Résultat |
|---|---:|
| Tests automatisés locaux | 186 réussis |
| Couverture globale initiale | 92,41 % |
| Couverture globale actuelle | 93,94 % |
| Couverture du nouveau code | 100 % |
| Duplication du nouveau code | 0 % |
| Nouveaux problèmes SonarQube | 0 |
| Security Hotspots | 0 |
| Quality Gate | Passed |
| GitHub Actions | Successful |

La CI utilise SonarQube Cloud avec authentification OIDC,
des actions GitHub verrouillées par SHA et des dépendances
vérifiées par SHA-256.

[Tableau de bord SonarQube](https://sonarcloud.io/dashboard?id=sahmi76_SoukConnect&pullRequest=5)

Les codes promotionnels sont implementes avec assistance IA. Les 14 tests sont valides et le module est couvert a 100 %. Le Kata TDD sans IA reste non valide.

![Tableau de bord SonarQube TP6](docs/mesures/sonarqube_tp6.png)

## Qualite du code - TP7

| Indicateur | Resultat |
|---|---:|
| User stories fusionnees | 2 |
| Points implementes | 5 |
| Tests automatises locaux | 220 |
| Couverture globale locale | 95,15 % |
| Couverture des nouveaux modules | 100 % |
| Duplication du nouveau code - PR 7 | 0 % |
| Nouveaux problemes - PR 7 | 0 |
| Security Hotspots - PR 7 | 0 |
| Quality Gate - PR 7 | Passed |
| GitHub Actions - PR 7 | Successful |

- [US-31 - Avis clients](https://github.com/sahmi76/SoukConnect/pull/6)
- [US-32 - Alerte de stock bas](https://github.com/sahmi76/SoukConnect/pull/7)
- [Sprint TP7](docs/sprint.md)
- [Revue de code](docs/revue-de-code.md)

Travail individuel avec assistance IA.
Les exigences de revue humaine restent non validees.

## Fonctionnalites

- US-31 : Avis clients.
- US-32 : Alerte de stock bas.


## Livraison TP8 - API Web et assistant IA

### Choix techniques (mini-ADR)

- FastAPI : reutilisation du domaine Python et documentation OpenAPI.
- Pydantic : validation des donnees et contrat API.
- HTML, CSS et JavaScript : interface sans framework supplementaire.
- TF-IDF : recherche documentaire locale sans service IA payant.
- Depots en memoire : separation du stockage et du domaine.

### Installation reproductible

```powershell
python -m pip install --require-hashes --only-binary=:all: -r requirements-lock.txt
```

### Lancement

```powershell
python -m uvicorn soukconnect.api:app --reload
```

- Boutique : http://127.0.0.1:8000/
- Swagger : http://127.0.0.1:8000/docs

### Contrat API REST

Prefixe : /api/v1. Montants exprimes en centimes.

| Methode | Ressource | Action | Succes |
|---|---|---|---|
| GET | /produits | Catalogue et filtres | 200 |
| GET | /produits/{sku} | Detail produit | 200 |
| GET | /categories | Arbre des categories | 200 |
| POST | /paniers | Creation panier | 201 |
| GET | /paniers/{id} | Consultation panier | 200 |
| POST | /paniers/{id}/lignes | Ajouter un article | 200 |
| DELETE | /paniers/{id}/lignes/{sku} | Retirer un article | 200 |
| POST | /commandes | Commander et payer | 201 |
| GET | /commandes/{numero} | Detail commande | 200 |
| POST | /commandes/{numero}/expedition | Expedier | 200 |
| DELETE | /commandes/{numero} | Annuler | 204 |
| POST | /assistant/questions | Interroger la FAQ | 200 |

Erreurs HTTP : 400, 402, 403, 404, 409 et 422.

### Architecture

```mermaid
flowchart TD
    Web[Interface web] --> API[FastAPI et DTO]
    API --> Services[Services applicatifs]
    Services --> Domaine[Domaine metier]
    Services --> Depots[Depots en memoire]
    API --> RAG[Assistant RAG]
    RAG --> FAQ[Documents FAQ]
```

Patterns : Strategy, Factory, Facade, Observer, Command,
Composite, Repository et DTO.

### Verification et evaluation

```powershell
python -m pytest --cov --cov-report=html
python -m ruff check .
python -m mesures.evaluer_assistant
```

| Indicateur | Resultat local |
|---|---:|
| Tests reussis | 282 |
| Couverture globale | 96.55 % |
| Couverture API | 97 % |
| Couverture assistant | 99 % |
| Hit@1 | 86.67 % |
| Hit@3 | 100 % |
| Questions evaluees | 15 |
| Couverture script evaluation | 93.10 % |
| Quality Gate PR 10 | Passed |
| GitHub Actions PR 10 | Successful |

La FAQ distingue les tapis standards des tapis sur mesure.
Les resultats des 14 questions initiales sont conserves.

### Limites connues

- Persistance en memoire uniquement.
- Paiements simules.
- Absence d'authentification reelle.
- Acces concurrents au stock non proteges.
- Assistant extractif limite aux documents disponibles.
- Protection contre les injections non exhaustive.
- Ollama optionnel et non necessaire au fonctionnement.
- Travail individuel avec assistance IA.
- Interface validee manuellement, sans couverture JavaScript automatisee.
- Avertissement scanner sur l'encodage non explique ; audit UTF-8 local valide.

### Validation finale du TP8

- 282 tests reussis apres fusion de la PR 10.
- Six verifications fonctionnelles apres correction JavaScript.
- Validation des routes API et des identifiants de panier.
- Gestion des promesses asynchrones.
- Trois tests supplementaires pour le script d'evaluation.
- Seuil de couverture SonarQube conserve a 80 %.
- [Pull Request TP8](https://github.com/sahmi76/SoukConnect/pull/10)
- [Quality Gate TP8](https://sonarcloud.io/dashboard?id=sahmi76_SoukConnect&pullRequest=10)
