"""Publication et moderation des avis clients."""

from collections.abc import Iterable
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal

from soukconnect.client import Client
from soukconnect.commande import Commande, StatutCommande
from soukconnect.exceptions import SoukConnectError
from soukconnect.produit import Produit


class AvisRefuse(SoukConnectError):  # noqa: N818
    """Avis client refuse."""


@dataclass(frozen=True)
class Avis:
    """Avis publie par un client sur un produit."""

    client: Client
    produit: Produit
    note: int
    commentaire: str
    _signalements: set[str] = field(default_factory=set, init=False, repr=False, compare=False)

    @property
    def signalements(self) -> frozenset[str]:
        return frozenset(self._signalements)

    def _signaler(self, email: str) -> None:
        self._signalements.add(email)

    @property
    def visible(self) -> bool:
        return len(self.signalements) < 3


class ServiceAvis:
    """Gere la publication et la moderation des avis."""

    def __init__(self) -> None:
        self._avis: list[Avis] = []

    def publier(
        self,
        client: Client,
        produit: Produit,
        note: int,
        commentaire: str,
        commandes: Iterable[Commande],
    ) -> Avis:
        """Publie un avis apres verification des conditions."""
        if type(note) is not int or not 1 <= note <= 5:
            raise AvisRefuse("La note doit etre comprise entre 1 et 5.")

        if not isinstance(commentaire, str):
            raise AvisRefuse("Le commentaire est invalide.")

        email = client.email.lower()

        a_recu = any(
            commande.client.email.lower() == email
            and commande.statut == StatutCommande.LIVREE
            and any(ligne.produit.sku == produit.sku for ligne in commande.lignes)
            for commande in commandes
        )

        if not a_recu:
            raise AvisRefuse("Seul un client qui a re\u00e7u ce produit peut le noter")

        if any(
            avis.client.email.lower() == email and avis.produit.sku == produit.sku
            for avis in self._avis
        ):
            raise AvisRefuse("Un seul avis par client et par produit.")

        avis = Avis(client, produit, note, commentaire.strip())
        self._avis.append(avis)
        return avis

    def signaler(self, avis: Avis, client: Client) -> None:
        """Enregistre un signalement unique par adresse email."""
        if not any(element is avis for element in self._avis):
            raise AvisRefuse("Cet avis est inconnu.")

        avis._signaler(client.email.lower())

    def avis_visibles(self, produit: Produit) -> list[Avis]:
        """Retourne les avis visibles du produit."""
        return [avis for avis in self._avis if avis.produit.sku == produit.sku and avis.visible]

    def note_moyenne(self, produit: Produit) -> Decimal | None:
        """Calcule la moyenne des notes visibles au dixieme."""
        avis = self.avis_visibles(produit)

        if not avis:
            return None

        moyenne = Decimal(sum(element.note for element in avis)) / Decimal(len(avis))
        return moyenne.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
