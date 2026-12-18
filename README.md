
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
mesures/       scripts de mesure de performance (TP4, TP5)
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git
- [x] TP2 · Modèle objet
- [x] TP3 · Héritage et interfaces
- [x] TP4 · Structures linéaires
- [x] TP5 · Arbres et complexité
- [ ] TP6 · Tests et qualité
- [ ] TP7 · Travail collaboratif
- [ ] TP8 · API web et volet IA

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
