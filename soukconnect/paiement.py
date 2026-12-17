"""Moyens de paiement polymorphiques pour SoukConnect."""

import itertools
import re
from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal
from typing import Protocol

from soukconnect.exceptions import PaiementRefuseError


@dataclass(frozen=True)
class RecuPaiement:
    """Reçu décrivant le résultat d’un paiement."""

    moyen: str
    montant: Decimal
    reference: str
    encaisse: bool


class MoyenPaiement(ABC):
    """Contrat commun à tous les moyens de paiement."""

    libelle = "Moyen de paiement"

    @abstractmethod
    def payer(self, montant: Decimal) -> RecuPaiement:
        """Effectue ou enregistre un paiement."""

    @staticmethod
    def _verifier_montant(montant: Decimal) -> None:
        if not isinstance(montant, Decimal) or not montant.is_finite() or montant <= 0:
            raise ValueError("Le montant doit être un Decimal strictement positif.")


class PasserelleBancaire(Protocol):
    """Contrat d'une passerelle bancaire."""

    def debiter(self, jeton: str, montant: Decimal) -> str:
        """Débite un jeton et retourne la référence de transaction."""


class PasserelleSimulee:
    """Passerelle bancaire fictive réservée aux tests et démonstrations."""

    def __init__(self, plafond: Decimal = Decimal("20000")) -> None:
        self._plafond = plafond
        self._numeros = itertools.count(1)
        self.operations: list[tuple[str, Decimal]] = []

    def debiter(self, jeton: str, montant: Decimal) -> str:
        if montant > self._plafond:
            raise PaiementRefuseError("Plafond bancaire dépassé.")

        self.operations.append((jeton, montant))
        return f"TX-{next(self._numeros):06d}"


def numero_carte_valide(numero: str) -> bool:
    """Vérifie la cohérence du numéro avec l’algorithme de Luhn."""

    chiffres = numero.replace(" ", "")

    if not chiffres.isdigit() or not 13 <= len(chiffres) <= 19:
        return False

    total = 0
    for position, caractere in enumerate(reversed(chiffres)):
        chiffre = int(caractere)

        if position % 2 == 1:
            chiffre *= 2
            if chiffre > 9:
                chiffre -= 9

        total += chiffre

    return total % 10 == 0


class PaiementCarte(MoyenPaiement):
    """Paiement par carte via une passerelle injectable."""

    libelle = "Carte bancaire"

    def __init__(self, numero_carte: str, passerelle: PasserelleBancaire) -> None:
        if not numero_carte_valide(numero_carte):
            raise ValueError("Numéro de carte invalide (contrôle de Luhn).")
        self._fin = numero_carte.replace(" ", "")[-4:]
        self._jeton = f"tok-{self._fin}"
        self._passerelle = passerelle

    def payer(self, montant: Decimal) -> RecuPaiement:
        self._verifier_montant(montant)
        reference = self._passerelle.debiter(self._jeton, montant)
        return RecuPaiement(self.libelle, montant, reference, encaisse=True)

    def __repr__(self) -> str:
        return f"PaiementCarte(**** {self._fin})"


class PaiementVirement(MoyenPaiement):
    """Paiement par virement bancaire, à encaisser ultérieurement."""

    libelle = "Virement bancaire"
    _references = itertools.count(1)

    def payer(self, montant: Decimal) -> RecuPaiement:
        self._verifier_montant(montant)
        reference = f"VIR-{next(self._references):06d}"
        return RecuPaiement(self.libelle, montant, reference, encaisse=False)


class PaiementLivraison(MoyenPaiement):
    """Paiement en espèces au moment de la livraison."""

    libelle = "Paiement \u00e0 la livraison"
    PLAFOND = Decimal("3000")

    def payer(self, montant: Decimal) -> RecuPaiement:
        self._verifier_montant(montant)

        if montant > self.PLAFOND:
            raise PaiementRefuseError("Le paiement à la livraison est limité à 3000 DH.")

        return RecuPaiement(
            self.libelle,
            montant,
            "\u00c0 encaisser par le livreur",
            encaisse=False,
        )


class PaiementMobile(MoyenPaiement):
    """Paiement mobile avec numéro marocain."""

    libelle = "Paiement mobile"
    _references = itertools.count(1)

    def __init__(self, telephone: str) -> None:
        numero = telephone.replace(" ", "")

        if not re.fullmatch(r"0[67]\d{8}", numero, flags=re.ASCII):
            raise ValueError("Numéro marocain attendu : 06… ou 07…")

        self._telephone = numero

    def payer(self, montant: Decimal) -> RecuPaiement:
        self._verifier_montant(montant)
        reference = f"MOB-{next(self._references):06d}"
        return RecuPaiement(self.libelle, montant, reference, encaisse=True)
