# Rapport de mesures - TP5

Binome : ...
Date : 2026-12-17
Machine : Intel Core i5-11400H, 16 Go RAM, Python 3.12

## 1. Predictions (avant les mesures, IA eteinte)

| Operation | Complexite predite | Temps predit pour n = 100 000 si n = 1 000 prend 1 unite |
|---|---|---|
| Filtre lineaire d'une fourchette de prix | O(...) | ... unites |
| Recherche dans l'arbre binaire (prix aleatoires) | O(...) | ... unites |
| Liste triee + bisect | O(...) | ... unites |
| Construction de l'arbre avec des prix deja tries | O(...) | Doubler n multiplie le temps par ... |

## 2. Mesures

Mediane de cinq series de vingt requetes.

| n | Hauteur de l'arbre | Lineaire (ms) | Arbre (ms) | Bisect (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 23 | 0.20691 | 0.00562 | 0.00120 |
| 10 000 | 30 | 2.95328 | 0.01425 | 0.00169 |
| 100 000 | 39 | 15.33706 | 0.00391 | 0.00120 |

![Courbe temps = f(n)](courbe_tp5.png)

### Construction d'un arbre degenere

| n | Hauteur | Construction (ms) |
|---:|---:|---:|
| 1 000 | 1 000 | 110.8 |
| 2 000 | 2 000 | 422.7 |
| 4 000 | 4 000 | 1647.9 |

## 3. Interpretation

### Filtre lineaire

Entre 1 000 et 100 000 produits, le temps est multiplie
par 74.12. Cette croissance est compatible avec un parcours
lineaire O(n), lorsque le nombre de resultats reste faible.

### Arbre binaire

La hauteur passe de 23 a 39 lorsque le nombre de produits
est multiplie par 100. La recherche exploite cette faible
hauteur pour eliminer des branches entieres.
Les temps ne progressent pas regulierement : les variations
peuvent notamment provenir du cache, des donnees et du bruit
de mesure.

### Liste triee et bisect

Le temps reste tres faible, entre 0.00120 et 0.00169 ms.
La recherche dichotomique est particulierement efficace
sur un catalogue deja trie.

### Arbre degenere

Lorsque les prix sont inseres dans l'ordre croissant,
la hauteur devient egale au nombre de produits.
Doubler n multiplie le temps de construction par 3.82,
puis par 3.90. Ces mesures sont compatibles avec O(n^2).

### Recommandation

Pour un catalogue relativement stable, la liste triee
avec bisect offre les meilleures performances mesurees.
Pour un catalogue dynamique, un arbre binaire equilibre
constitue une alternative permettant des insertions et
des recherches efficaces.

Les couts de construction et de mise a jour doivent aussi
etre pris en compte dans le choix final.
