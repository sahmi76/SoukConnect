# TP3 - Hierarchie et interfaces de SoukConnect

## 1. Hierarchie des produits

```mermaid
classDiagram
    class Produit {
        <<abstract>>
        +sku
        +nom
        +prix
        +cooperative
        +poids_kg()
        +delai_livraison_jours()
        +est_disponible()
        +reserver()
        +liberer()
    }

    class ProduitEnStock {
        +stock
        +reapprovisionner()
        +reserver()
        +liberer()
    }

    class ProduitSurMesure {
        +poids_kg()
        +delai_livraison_jours()
    }

    class ProduitNumerique {
        +poids_kg()
        +delai_livraison_jours()
    }

    Produit <|-- ProduitEnStock
    Produit <|-- ProduitSurMesure
    Produit <|-- ProduitNumerique
```

`Produit` definit le contrat commun. Les trois classes derivees
specialisent le comportement selon le type de produit.

## 2. Hierarchie des moyens de paiement

```mermaid
classDiagram
    class MoyenPaiement {
        <<abstract>>
        +libelle
        +payer(montant) RecuPaiement
        +_verifier_montant(montant)
    }

    class PaiementCarte {
        +payer(montant) RecuPaiement
    }

    class PaiementVirement {
        +payer(montant) RecuPaiement
    }

    class PaiementLivraison {
        +payer(montant) RecuPaiement
    }

    class PaiementMobile {
        +payer(montant) RecuPaiement
    }

    class RecuPaiement {
        +moyen
        +montant
        +reference
        +encaisse
    }

    MoyenPaiement <|-- PaiementCarte
    MoyenPaiement <|-- PaiementVirement
    MoyenPaiement <|-- PaiementLivraison
    MoyenPaiement <|-- PaiementMobile
    MoyenPaiement ..> RecuPaiement : retourne
```

Chaque moyen de paiement implemente `payer()` et retourne un recu.
La commande utilise l'abstraction `MoyenPaiement`, sans devoir
connaitre la classe concrete.

## 3. Strategie de remise et Protocol

```mermaid
classDiagram
    class PolitiqueRemise {
        <<Protocol>>
        +appliquer(montant) Decimal
    }

    class SansRemise {
        +appliquer(montant) Decimal
    }

    class RemiseRamadan {
        +TAUX
        +appliquer(montant) Decimal
    }

    class RemisePro {
        +TAUX
        +appliquer(montant) Decimal
    }

    PolitiqueRemise <|.. SansRemise
    PolitiqueRemise <|.. RemiseRamadan
    PolitiqueRemise <|.. RemisePro
```

`PolitiqueRemise` definit un contrat structurel avec `Protocol`.
Les strategies peuvent etre remplacees ou etendues sans modifier
le fonctionnement interne de la commande.

## 4. Collaboration avec Commande

```mermaid
classDiagram
    class Commande {
        -remise: PolitiqueRemise
        -recu: RecuPaiement
        +sous_total()
        +poids_kg()
        +frais_livraison()
        +total()
        +delai_livraison_jours()
        +payer(moyen) RecuPaiement
    }

    class Produit {
        <<abstract>>
    }

    class MoyenPaiement {
        <<abstract>>
        +payer(montant) RecuPaiement
    }

    class PolitiqueRemise {
        <<Protocol>>
        +appliquer(montant)
    }

    Commande --> Produit : contient des lignes
    Commande --> MoyenPaiement : utilise
    Commande --> PolitiqueRemise : applique
    Commande --> RecuPaiement : conserve
```

## 5. Principes de conception appliques

- **Abstraction :** `Produit` et `MoyenPaiement` definissent des contrats communs.
- **Heritage :** les produits et paiements specialises derivent de leurs abstractions.
- **Polymorphisme :** la commande manipule les abstractions plutot que les classes concretes.
- **Liskov :** chaque produit specialise peut etre utilise comme un `Produit`.
- **Open/Closed :** de nouveaux moyens de paiement ou politiques de remise peuvent etre ajoutes sans modifier le coeur de `Commande`.
- **Protocol :** `PolitiqueRemise` permet le polymorphisme structurel.
- **Strategy :** les regles de remise sont encapsulees dans des classes interchangeables.

## 6. Tests

Les tests TP3 couvrent les moyens de paiement, les refus,
la prevention du double paiement, les politiques de remise,
le poids et le delai de livraison.
