
# Modèle objet de SoukConnect (TP2)

```mermaid
classDiagram
    class Cooperative {
        -nom: str
        -ville: str
        +publier(produit)
        +valeur_stock() Decimal
    }
    class Produit {
        -sku: str
        -nom: str
        -prix: Decimal
        -stock: int
        +reserver(quantite)
        +liberer(quantite)
        +est_disponible(quantite) bool
    }
    class Client {
        -nom: str
        -email: str
        +est_pro() bool
    }
    class Panier {
        +ajouter(produit, quantite)
        +retirer(produit, quantite)
        +sous_total() Decimal
    }
    class LignePanier {
        +quantite: int
        +sous_total() Decimal
    }
    class Commande {
        -numero: str
        -statut: StatutCommande
        +depuis_panier(panier)$ Commande
        +payer()
        +expedier()
        +annuler()
        +total() Decimal
    }
    class LigneCommande {
        +prix_unitaire: Decimal
        +quantite: int
    }
    Cooperative "1" o-- "*" Produit : publie
    Panier "1" *-- "*" LignePanier
    LignePanier --> Produit
    Panier --> Client
    Commande "1" *-- "1..*" LigneCommande
    LigneCommande --> Produit
    Commande --> Client
```

## Choix de conception

- Le stock ne se modifie que par `reserver()`, `liberer()` et `reapprovisionner()` : il ne devient jamais négatif.
- Les prix sont des `Decimal`, jamais des `float`.
- Le panier vérifie la disponibilité avant d'ajouter.
- La commande réserve le stock de toutes ses lignes, ou d'aucune : pas de réservation partielle.
- Le prix unitaire est figé dans `LigneCommande` à la création de la commande.
- Le cycle de vie de la commande est piloté par une table `TRANSITIONS`.
