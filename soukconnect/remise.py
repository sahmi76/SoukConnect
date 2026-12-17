"""Politiques de remise : le pattern Strategy."""

from decimal import Decimal
from typing import Protocol

from soukconnect.outils import arrondir


class PolitiqueRemise(Protocol):
    """Contrat commun des politiques de remise."""

    def appliquer(self, montant: Decimal) -> Decimal:
        """Retourne le montant après application de la remise."""
        ...


class SansRemise:
    """Aucune remise."""

    def appliquer(self, montant: Decimal) -> Decimal:
        return montant


class RemiseRamadan:
    """Remise de 15 %."""

    TAUX = Decimal("0.15")

    def appliquer(self, montant: Decimal) -> Decimal:
        return arrondir(montant * (Decimal("1") - self.TAUX))


class RemisePro:
    """Remise de 10 % pour les clients professionnels."""

    TAUX = Decimal("0.10")

    def appliquer(self, montant: Decimal) -> Decimal:
        return arrondir(montant * (Decimal("1") - self.TAUX))
