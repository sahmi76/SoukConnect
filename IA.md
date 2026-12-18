# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commit.

Une entrée par usage en zone orange et par usage notable en zone verte.

|Date|TP|Outil|Prompt (résumé)|Gardé|Modifié ou rejeté, et pourquoi|Vérifié par|
|-|-|-|-|-|-|-|
|2026-12-16|TP1|ChatGPT|Accompagnement pour configurer l'environnement Python, organiser le paquet, créer les tests et documenter le projet.|Structure de base, exemples de code et explications techniques après vérification.|Commandes adaptées à Windows/PowerShell et README adapté au travail individuel.|Tests pytest : 4 réussis ; Ruff : aucune erreur ; formatage validé.|
| 2026-12-16 | TP2 | ChatGPT | Accompagnement pour concevoir le modèle objet et élaborer les squelettes des classes Produit, Client, Cooperative, Panier, LignePanier, Commande et LigneCommande, ainsi que leurs tests. | Structure et code proposés après compréhension et vérification. | Adaptations réalisées progressivement, corrections après exécution des tests et formatage avec Ruff. | Tests pytest : 84 réussis ; Ruff : aucune erreur ; formatage validé. |
| 2026-12-17 | TP4 | ChatGPT | Implementation des structures lineaires, historique, catalogue et mesures | Code adapte du support, 16 tests et benchmark | Cooperative conservee car deja indexee, adaptation des API existantes et correction du constructeur Client | 117 tests pytest, Ruff et mesures locales |
| 2026-12-17 | TP5 | ChatGPT | Arbres, parcours, tests, benchmark et rapport | Composite, ABR, DFS, BFS, bisect, 35 tests et graphique | Hauteur iterative, tests renforces, precision CSV conservee. Predictions realisees personnellement | 152 tests pytest, Ruff et mesures locales |
| 2026-12-16 | TP3 | ChatGPT | Heritage, interfaces, paiements et remises | Classes abstraites, protocoles et tests | Adaptation des classes existantes et correction des imports et de l'encodage | 100 tests pytest lors de la validation TP3, Ruff |
| 2026-12-17 | TP6 | ChatGPT | Coverage, fixtures, doublures, SonarQube et CI | Tests cibles, workflow OIDC, verrouillage des actions et dependances avec SHA-256 | Correction de la syntaxe YAML et ajout de require-hashes. Kata TDD sans IA reporte | 172 tests, couverture globale 93.72 %, nouveau code 100 %, Quality Gate Passed |
| 2026-12-17 | TP6 | ChatGPT | Implementation assistee des codes promo | CodePromo, RemiseCodePromo et 14 tests | Adaptation a SoukConnectError. Kata autonome non realise | 186 tests, couverture 93.94 %, module promo 100 %, Ruff OK |

| 2026-12-18 | TP7 | ChatGPT | US-31, tests et revue technique | ServiceAvis et 19 tests | Protection des notes et des signalements, test de moyenne apres masquage | 205 tests, couverture 94.35 %, module 100 %, Ruff OK |
| 2026-12-18 | TP7 | ChatGPT | US-32 et pattern Observer | Evenements, AlerteStock et 15 tests | Adaptation au cycle de paiement et exclusion des produits sans stock physique | 220 tests, couverture 95.15 %, modules 100 %, CI et Quality Gate valides |
| 2026-12-18 | TP7 | ChatGPT | Documentation du sprint et revue | Sprint, revue technique et README | Adaptation au travail individuel sans inventer de validation humaine | Creation des documents et verification Git |

| 2026-12-18 | TP7 | ChatGPT | Exercice de conflit Git | Deux branches locales et resolution README | Simulation individuelle des deux contributions | Conflit UU constate, commit de fusion fc1c1c6 |
| 2026-12-18 | TP8 | ChatGPT | Architecture, services et API REST | Services, DTO, FastAPI, interface web et tests | Adaptation au domaine existant et stockage en memoire | 268 tests avant integration RAG |
| 2026-12-18 | TP8 | ChatGPT | Integration et amelioration du RAG | TF-IDF, FAQ enrichie et tests HTTP | Correction des doublons et ajout du cas tapis standard ou sur mesure | 279 tests, couverture 96.55 %, Ruff OK, hit@1 86.67 %, hit@3 100 % |

| 2026-12-18 | TP8 | ChatGPT | Corrections SonarQube | Validation des routes, identifiants et promesses JavaScript, trois tests evaluation | Couverture etendue au script evaluation sans exclusion ni baisse du seuil | 282 tests, 96.55 %, CI et Quality Gate PR 10 valides |
