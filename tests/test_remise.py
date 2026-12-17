from decimal import Decimal

from soukconnect.remise import RemisePro, RemiseRamadan, SansRemise


def test_sans_remise():
    assert SansRemise().appliquer(Decimal("100")) == Decimal("100")


def test_remise_ramadan_de_15_pourcent():
    assert RemiseRamadan().appliquer(Decimal("200")) == Decimal("170.00")


def test_remise_pro_arrondie_au_centime():
    assert RemisePro().appliquer(Decimal("149.95")) == Decimal("134.96")
