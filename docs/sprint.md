# Sprint du TP7

## Objectif du sprint

Ameliorer SoukConnect avec les avis clients et les alertes de stock bas.
Objectif propose, validation du Product Owner non confirmee.

## Backlog du sprint

| US | Titre | Points | Developpeur | Relecteur binome | Relecteur croise | Branche | PR | Etat |
|---|---|---:|---|---|---|---|---|---|
| US-31 | Avis clients | 3 | Yassine Sahmi | Non applicable | Non realise | feature/us31-avis-clients | #6 | Fusionnee |
| US-32 | Alerte de stock bas | 2 | Yassine Sahmi | Non applicable | Non realise | feature/us32-alerte-stock | #7 | Fusionnee |

## Definition of Done

- [x] Tests des scenarios d'acceptation.
- [x] Tests locaux et lint valides.
- [x] CI et Quality Gate de la PR 7 valides.
- [x] Deux fonctionnalites fusionnees.
- [x] Journal IA actualise.
- [ ] Approbation par deux relecteurs humains.
- [ ] Protection de main confirmee.

## Daily

| Membre | Travail realise | Travail restant | Blocage |
|---|---|---|---|
| Yassine Sahmi | US-31 et US-32, tests et integration | Documentation et exercice Git | Travail individuel, revue croisee non realisee |

## Retrospective proposee

| Commencer | Arreter | Continuer |
|---|---|---|
| Documenter les decisions avant les fusions | Reporter la documentation en fin de sprint | Tester chaque fonctionnalite et verifier la CI |

## Indicateurs

- Points implementes : 5.
- User stories fusionnees : 2.
- Nombre de fusions fonctionnelles sur main : 2.
- Tests : 220.
- Couverture locale : 95,15 %.
- Travail individuel avec assistance IA.

## Resolution de conflit Git

Exercice individuel simulant deux contributions sur le README.

- Branche A : exercice/tp7-conflit-a, commit ab1a4ab.
- Branche B : exercice/tp7-conflit-b, commit fa0cee0.
- Conflit constate : UU README.md.
- Resolution : conservation des deux descriptions et suppression des marqueurs.
- Commit de fusion : fc1c1c6.
- Resultat : conflit resolu, repertoire de travail propre.

Exercice realise avec assistance ChatGPT.

## Protection de main

- Ruleset Protect main configure sur GitHub.
- Application des regles indisponible pour le depot prive avec l'offre actuelle.
- Approbations obligatoires : 0, adaptation au travail individuel.
- Respect manuel du processus Pull Request et des controles CI.
- Revue humaine et protection effective non validees.

## Bilan technique final

- Pull request documentaire : #8.
- Tests : 220/220.
- Couverture : 95.15 %.
- Ruff : aucune erreur.
- Formatage : 49 fichiers conformes.
