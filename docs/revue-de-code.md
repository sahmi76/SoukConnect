# Revue de code - TP7

## US-31 - PR #6

| Critere | Observation |
|---|---|
| Lisibilite | Service de publication et moderation dedie |
| Correction | Verification de la livraison, note et unicite |
| Conception | Avis immutable publiquement, signalements encapsules |
| Securite | Validation des notes et controle des signalements |
| Tests | 19 tests, couverture du module a 100 % |

La revue assistee par IA a identifie la mutabilite des avis
et le besoin de tester la moyenne apres masquage.

Corrections integrees dans le commit 4ddf5e4.

## US-32 - PR #7

| Critere | Observation |
|---|---|
| Lisibilite | Bus et observateur dans deux modules distincts |
| Correction | Seuil strict, commande payee, produits physiques |
| Conception | Pattern Observer, evenement commande_payee |
| Securite | Validation du seuil |
| Tests | 15 tests, couverture des deux modules a 100 % |

## Limites identifiees

- Publication explicite de l'evenement apres paiement.
- Alertes et avis conserves en memoire.
- Une publication repetee peut dupliquer les alertes.
- Pas de revue humaine independante confirmee.

## Contribution de l'IA

ChatGPT a participe a l'implementation, aux tests et a la revue.
Les resultats ont ete verifies par pytest, Ruff et la CI.

La revue IA ne remplace pas les approbations humaines.
Aucune comparaison entre relecteurs humains et IA ne peut etre
etablie dans le cadre du travail individuel actuel.
