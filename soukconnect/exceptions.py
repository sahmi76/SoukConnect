class SoukConnectError(Exception):
    """Exception de base du projet SoukConnect."""


class DonneesInvalidesError(SoukConnectError):
    """Données fournies invalides."""


class StockInsuffisantError(SoukConnectError):
    """Stock insuffisant pour effectuer l'opération."""


class TransitionStatutError(SoukConnectError):
    """Transition de statut de commande interdite."""


class PaiementRefuseError(SoukConnectError):
    """Payment refused by the selected payment method."""
