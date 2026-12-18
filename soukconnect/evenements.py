"""Bus d'evenements minimal : pattern Observer."""

from collections.abc import Callable
from typing import Any

Abonne = Callable[[Any], None]


class Evenements:
    """Distribue les evenements aux abonnes."""

    def __init__(self) -> None:
        self._abonnes: dict[str, list[Abonne]] = {}

    def abonner(self, nom: str, fonction: Abonne) -> None:
        self._abonnes.setdefault(nom, []).append(fonction)

    def publier(self, nom: str, donnee: Any) -> None:
        """Publie un evenement sans connaitre ses abonnes."""
        for fonction in self._abonnes.get(nom, []):
            fonction(donnee)
