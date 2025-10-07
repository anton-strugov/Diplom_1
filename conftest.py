import pytest
from unittest.mock import Mock
from typing import Callable

from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import (
    INGREDIENT_TYPE_SAUCE,
)


@pytest.fixture
def mock_bun() -> Mock:
    mock = Mock(Bun)
    mock.get_name.return_value = 'Mocked bun'
    mock.get_price.return_value = 10
    return mock


@pytest.fixture
def mock_ingredient() -> Mock:
    mock = Mock(Ingredient)
    mock.get_type.return_value = INGREDIENT_TYPE_SAUCE
    mock.get_name.return_value = 'Mocked ingredient'
    mock.get_price.return_value = 10
    return mock


@pytest.fixture
def burger_with_ingredients() -> Callable[[int], Burger]:
    def create_burger_with_ingredients(ingredients_count: int) -> Burger:
        burger = Burger()
        for i in range(ingredients_count):
            ingredient = Mock(Ingredient)
            ingredient.get_type.return_value = INGREDIENT_TYPE_SAUCE
            ingredient.get_name.return_value = f'Preadded ingredient {i}'
            ingredient.get_price.return_value = 100 + i
            burger.ingredients.append(ingredient)
        return burger
    return create_burger_with_ingredients
