import pytest

from soukconnect.client import Client
from soukconnect.exceptions import DonneesInvalidesError


def test_creer_client_valide() -> None:
    client = Client("Ahmed", "ahmed@gmail.com")

    assert client.nom == "Ahmed"
    assert client.email == "ahmed@gmail.com"


@pytest.mark.parametrize(
    ("nom", "email"),
    [
        ("", "ahmed@gmail.com"),
        ("Ahmed", ""),
        ("Ahmed", "adresse-invalide"),
        ("Ahmed", "ahmed@"),
        ("Ahmed", "@gmail.com"),
        ("Ahmed", "ahmed@gmail"),
        ("Ahmed", "ahmed..test@gmail.com"),
        ("Ahmed", "ahmed@gmail..com"),
    ],
)
def test_creation_refuse_donnees_invalides(
    nom: str,
    email: str,
) -> None:
    with pytest.raises(DonneesInvalidesError):
        Client(nom, email)


def test_client_particulier() -> None:
    client = Client("Ahmed", "ahmed@gmail.com")
    assert client.est_pro() is False


def test_client_professionnel() -> None:
    client = Client("Fatima", "fatima@entreprise.ma")
    assert client.est_pro() is True


def test_email_est_nettoye() -> None:
    client = Client("Ahmed", "  ahmed@gmail.com  ")
    assert client.email == "ahmed@gmail.com"


def test_nom_est_nettoye() -> None:
    client = Client("  Ahmed  ", "ahmed@gmail.com")
    assert client.nom == "Ahmed"
