import re

from soukconnect.exceptions import DonneesInvalidesError


class Client:
    """Représente un client de SoukConnect."""

    DOMAINES_PERSONNELS = {
        "gmail.com",
        "hotmail.com",
        "outlook.com",
        "yahoo.com",
        "icloud.com",
    }

    def __init__(self, nom: str, email: str) -> None:
        if not isinstance(nom, str) or not nom.strip():
            raise DonneesInvalidesError("Le nom du client est obligatoire.")

        if not isinstance(email, str) or not email.strip():
            raise DonneesInvalidesError("L'adresse email est obligatoire.")

        email = email.strip()

        if not self._email_valide(email):
            raise DonneesInvalidesError("L'adresse email est invalide.")

        self._nom = nom.strip()
        self._email = email

    @staticmethod
    def _email_valide(email: str) -> bool:
        """Vérifie le format général de l'adresse email."""
        motif = (
            r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@"
            r"[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$"
        )

        if not re.fullmatch(motif, email):
            return False

        partie_locale, domaine = email.rsplit("@", 1)

        if partie_locale.startswith(".") or partie_locale.endswith("."):
            return False

        if ".." in partie_locale:
            return False

        etiquettes_invalides = any(
            len(etiquette) > 63 or etiquette.startswith("-") or etiquette.endswith("-")
            for etiquette in domaine.split(".")
        )

        return not etiquettes_invalides

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def email(self) -> str:
        return self._email

    def est_pro(self) -> bool:
        """Indique si le client utilise un domaine professionnel."""
        domaine = self._email.rsplit("@", 1)[1].lower()
        return domaine not in self.DOMAINES_PERSONNELS
