import pytest

from praktikum.bun import Bun
from test_data.bun import BUNS


class TestBun:
    @pytest.mark.parametrize('name,price', BUNS)
    def test_get_name(self, name: str, price: float) -> None:
        bun = Bun(name, price)
        assert bun.get_name() == name

    @pytest.mark.parametrize('name,price', BUNS)
    def test_get_price(self, name: str, price: float) -> None:
        bun = Bun(name, price)
        assert bun.get_price() == price
