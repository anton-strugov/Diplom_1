import pytest

from praktikum.ingredient import Ingredient
from test_data.ingredient import INGREDIENTS


class TestIngredient:
    @pytest.mark.parametrize('type, name, price', INGREDIENTS)
    def test_get_name(self, type: str, name: str, price: float) -> None:
        ingredient = Ingredient(type, name, price)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize('type, name, price', INGREDIENTS)
    def test_get_price(self, type: str, name: str, price: float) -> None:
        ingredient = Ingredient(type, name, price)
        assert ingredient.get_price() == price

    @pytest.mark.parametrize('type, name, price', INGREDIENTS)
    def test_get_type(self, type: str, name: str, price: float) -> None:
        ingredient = Ingredient(type, name, price)
        assert ingredient.get_type() == type
