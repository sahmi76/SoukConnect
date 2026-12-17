"""Files FIFO et preparation des commandes."""

from __future__ import annotations

from collections import deque
from collections.abc import Iterator

from soukconnect.commande import Commande, StatutCommande

_FILE_VIDE = "La file est vide"


class FileVide(Exception):  # noqa: N818
    """La file est vide."""


class _Noeud[T]:
    __slots__ = ("suivant", "valeur")

    def __init__(self, valeur: T):
        self.valeur = valeur
        self.suivant: _Noeud[T] | None = None


class FileChainee[T]:
    """File FIFO implementee avec une liste chainee."""

    def __init__(self) -> None:
        self._tete: _Noeud[T] | None = None
        self._queue: _Noeud[T] | None = None
        self._taille = 0

    def enfiler(self, valeur: T) -> None:
        noeud = _Noeud(valeur)

        if self._queue is None:
            self._tete = noeud
        else:
            self._queue.suivant = noeud

        self._queue = noeud
        self._taille += 1

    def defiler(self) -> T:
        if self._tete is None:
            raise FileVide(_FILE_VIDE)

        noeud = self._tete
        self._tete = noeud.suivant

        if self._tete is None:
            self._queue = None

        self._taille -= 1
        return noeud.valeur

    def tete(self) -> T:
        if self._tete is None:
            raise FileVide(_FILE_VIDE)
        return self._tete.valeur

    def est_vide(self) -> bool:
        return self._taille == 0

    def __len__(self) -> int:
        return self._taille

    def __iter__(self) -> Iterator[T]:
        noeud = self._tete

        while noeud is not None:
            yield noeud.valeur
            noeud = noeud.suivant


class FileCommandes:
    """Commandes payees a preparer dans leur ordre d'arrivee."""

    def __init__(self) -> None:
        self._file: deque[Commande] = deque()

    def ajouter(self, commande: Commande) -> None:
        if commande.statut != StatutCommande.PAYEE:
            raise ValueError("La commande doit etre payee.")
        self._file.append(commande)

    def prochaine(self) -> Commande:
        if not self._file:
            raise FileVide(_FILE_VIDE)
        return self._file.popleft()

    def consulter(self) -> Commande | None:
        return self._file[0] if self._file else None

    def position(self, numero: str) -> int:
        for rang, commande in enumerate(self._file, start=1):
            if commande.numero == numero:
                return rang
        raise KeyError(numero)

    def __len__(self) -> int:
        return len(self._file)
