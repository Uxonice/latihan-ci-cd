import pytest

from main import bagi, kali, kurang, tambah


def test_tambah():
    assert tambah(1, 2) == 3


def test_kurang():
    assert kurang(5, 3) == 2


def test_kali():
    assert kali(4, 3) == 12


def test_bagi():
    assert bagi(10, 2) == 5


def test_bagi_nol():
    with pytest.raises(ValueError, match="Pembagi tidak boleh nol"):
        bagi(10, 0)
