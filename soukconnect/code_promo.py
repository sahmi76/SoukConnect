"""Gestion des codes promotionnels."""

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import SoukConnectError
from soukconnect.outils import arrondir


class CodePromoInvalide(SoukConnectError):  # noqa: N818
    """Code promotionnel inutilisable."""


@dataclass(frozen=True)
class CodePromo:
    """Code promotionnel avec conditions de validite."""

    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = Decimal("0")

    def __post_init__(self) -> None:
        code = self.code.strip().upper()

        if not re.fullmatch(r"[A-Z0-9]{4,20}", code):
            raise ValueError("Code promotionnel invalide.")

        if not 1 <= self.pourcentage <= 50:
            raise ValueError("Le pourcentage doit etre compris entre 1 et 50.")

        object.__setattr__(self, "code", code)

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        """Calcule le montant de la remise."""
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide("Le code a expir\u00e9.")

        if sous_total < self.montant_minimum:
            raise CodePromoInvalide("Le montant minimum n'est pas atteint.")

        return arrondir(sous_total * Decimal(self.pourcentage) / Decimal("100"))


@dataclass(frozen=True)
class RemiseCodePromo:
    """Adaptateur compatible avec PolitiqueRemise."""

    code: CodePromo
    aujourd_hui: date

    def appliquer(self, montant: Decimal) -> Decimal:
        return arrondir(montant - self.code.remise(montant, self.aujourd_hui))
