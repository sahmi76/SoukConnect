# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | | | O(…) |
| Préparer les commandes dans l'ordre d'arrivée | | | O(…) |
| Retrouver un produit par sa référence (SKU) | | | O(…) |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | | O(…) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra … unités pour 100 000.

## Resultats experimentaux

Temps medians en millisecondes, sur cinq repetitions.

| n | Recherche lineaire | Recherche indexee | pop(0) | popleft() |
|---:|---:|---:|---:|---:|
| 1 000 | 0.04866 | 0.00011 | 0.08540 | 0.03660 |
| 10 000 | 0.54074 | 0.00011 | 158.76130 | 0.92340 |
| 100 000 | 10.81069 | 0.00019 | 13556.06650 | 5.31220 |

## Comparaison des temps

| Operation | De 1 000 a 10 000 | De 10 000 a 100 000 |
|---|---:|---:|
| Recherche lineaire | x11.11 | x19.99 |
| Recherche indexee | x1.00 | x1.73 |
| Vidage avec pop(0) | x1859.03 | x85.38 |
| Vidage avec popleft() | x25.23 | x5.75 |

## Interpretation

- La recherche lineaire parcourt les produits : O(n).
- La recherche indexee utilise une table de hachage : O(1) en moyenne.
- Chaque pop(0) decale les elements restants. Vider toute la liste coute O(n^2).
- Chaque popleft() coute O(1). Vider toute la deque coute O(n).
- Les temps reels ne suivent pas exactement les rapports theoriques,
  notamment a cause des effets memoire et des conditions d'execution.

## Conclusion

Pour 100 000 produits, la recherche indexee est environ 56 898 fois
plus rapide que la recherche lineaire.

Pour 100 000 elements, vider une deque est environ 2 552 fois
plus rapide que vider une liste avec pop(0).

Le choix du dictionnaire pour le catalogue et de deque pour la file
des commandes est donc justifie par les mesures.
