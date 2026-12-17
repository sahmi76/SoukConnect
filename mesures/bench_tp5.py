"""TP5 : comparaison des performances de recherche par prix."""

import bisect
import csv
import random
import sys
import time
from decimal import Decimal
from pathlib import Path

from mesures.outils_mesure import mediane_ms, sku_numero
from soukconnect.arbre_prix import ArbrePrix, filtrer_lineaire
from soukconnect.produit import ProduitEnStock

DOSSIER_RESULTATS = Path("docs/mesures")
NB_REQUETES = 20
RESULTATS_ATTENDUS = 10


def generer_produits(n, hasard):
    return [
        ProduitEnStock(
            sku_numero(i),
            f"Article {i}",
            Decimal(hasard.randint(1000, 90000)) / 100,
            1,
        )
        for i in range(n)
    ]


def generer_fourchettes(n, hasard):
    largeur = Decimal(890 * RESULTATS_ATTENDUS) / n
    fourchettes = []

    for _ in range(NB_REQUETES):
        bas = Decimal(hasard.randint(1000, 80000)) / 100
        fourchettes.append((bas, bas + largeur))

    return fourchettes


def requetes_lineaires(produits, fourchettes):
    for bas, haut in fourchettes:
        filtrer_lineaire(produits, bas, haut)


def requetes_arbre(arbre, fourchettes):
    for bas, haut in fourchettes:
        arbre.rechercher_intervalle(bas, haut)


def requetes_dichotomie(tries, prix_tries, fourchettes):
    for bas, haut in fourchettes:
        debut = bisect.bisect_left(prix_tries, bas)
        fin = bisect.bisect_right(prix_tries, haut)
        _ = tries[debut:fin]


def construire_arbre(produits):
    arbre = ArbrePrix()
    for produit in produits:
        arbre.inserer(produit)
    return arbre


def par_requete(duree_ms):
    return duree_ms / NB_REQUETES


def mesurer_taille(n):
    hasard = random.Random(n)
    produits = generer_produits(n, hasard)
    fourchettes = generer_fourchettes(n, hasard)

    debut = time.perf_counter()
    arbre = construire_arbre(produits)
    construction_ms = (time.perf_counter() - debut) * 1000

    tries = sorted(produits, key=lambda p: p.prix)
    prix_tries = [p.prix for p in tries]

    return {
        "n": n,
        "hauteur_arbre": arbre.hauteur(),
        "construction_arbre_ms": round(construction_ms, 1),
        "lineaire_ms": par_requete(mediane_ms(requetes_lineaires, produits, fourchettes)),
        "arbre_ms": par_requete(mediane_ms(requetes_arbre, arbre, fourchettes)),
        "dichotomie_ms": par_requete(
            mediane_ms(requetes_dichotomie, tries, prix_tries, fourchettes)
        ),
    }


def mesurer_arbre_degenere():
    lignes = []

    for n in [1000, 2000, 4000]:
        produits = [
            ProduitEnStock(sku_numero(i), f"Article {i}", Decimal(i + 1), 1) for i in range(n)
        ]

        debut = time.perf_counter()
        arbre = construire_arbre(produits)
        duree = (time.perf_counter() - debut) * 1000

        lignes.append((n, arbre.hauteur(), duree))

    return lignes


def tracer(resultats, fichier):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    tailles = [r["n"] for r in resultats]
    figure, axe = plt.subplots(figsize=(7, 4.5))

    for cle, etiquette in [
        ("lineaire_ms", "Filtre lineaire"),
        ("arbre_ms", "Arbre binaire"),
        ("dichotomie_ms", "Liste triee + bisect"),
    ]:
        axe.plot(
            tailles,
            [r[cle] for r in resultats],
            marker="o",
            label=etiquette,
        )

    axe.set_xscale("log")
    axe.set_yscale("log")
    axe.set_xlabel("Nombre de produits (echelle log)")
    axe.set_ylabel("Temps par requete en ms (echelle log)")
    axe.set_title("Recherche par fourchette de prix")
    axe.grid(True, which="both", alpha=0.3)
    axe.legend()

    figure.tight_layout()
    figure.savefig(fichier, dpi=150)
    plt.close(figure)

    print(f"Courbe enregistree : {fichier}")


def main():
    tailles = [1000, 10000, 100000]

    if "--grand" in sys.argv:
        tailles.append(1000000)

    DOSSIER_RESULTATS.mkdir(parents=True, exist_ok=True)
    resultats = []

    print(f"{'n':>9} | {'h':>4} | {'lineaire':>10} | {'arbre':>10} | {'bisect':>10} (ms/requete)")

    for n in tailles:
        r = mesurer_taille(n)
        resultats.append(r)

        print(
            f"{n:>9} | {r['hauteur_arbre']:>4} | "
            f"{r['lineaire_ms']:>10.5f} | "
            f"{r['arbre_ms']:>10.5f} | "
            f"{r['dichotomie_ms']:>10.5f}"
        )

    fichier = DOSSIER_RESULTATS / "resultats_tp5.csv"

    with fichier.open("w", newline="", encoding="utf-8") as f:
        ecrivain = csv.DictWriter(f, fieldnames=list(resultats[0]))
        ecrivain.writeheader()
        ecrivain.writerows(resultats)

    print("\nArbre degenere (prix inseres dans l'ordre croissant) :")

    for n, hauteur, duree in mesurer_arbre_degenere():
        print(f"n = {n:>5} | hauteur = {hauteur:>5} | construction = {duree:>10.1f} ms")

    tracer(resultats, DOSSIER_RESULTATS / "courbe_tp5.png")


if __name__ == "__main__":
    main()
