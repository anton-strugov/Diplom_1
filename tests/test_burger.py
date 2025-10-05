from unittest.mock import Mock
from typing import Callable

import pytest

from praktikum.burger import Burger
from test_data.burger import (
    ADD_INGREDIENT_DATA,
    REMOVE_INGREDIENT_DATA,
    MOVE_INGREDIENT_DATA,
    RECEIPT_MOCKED_BUN_INGREDIENT,
)


class TestBurger:
    def test_set_buns(self, mock_bun: Mock) -> None:
        burger = Burger()
        burger.set_buns(mock_bun)
        assert (
            (burger.bun.get_name(), burger.bun.get_price()) ==
            (mock_bun.get_name(), mock_bun.get_price())
        )

    @pytest.mark.parametrize(
        'already_added_ingredients_count',
        ADD_INGREDIENT_DATA,
    )
    def test_add_ingredient(
        self,
        mock_ingredient: Mock,
        burger_with_ingredients: Callable[[int], Burger],
        already_added_ingredients_count: int,
    ) -> None:
        burger = burger_with_ingredients(already_added_ingredients_count)
        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients[-1] == mock_ingredient

    @pytest.mark.parametrize(
        'already_added_ingredients_count, ingredient_to_remove_index',
        REMOVE_INGREDIENT_DATA,
    )
    def test_remove_ingredient_positive_cases(
        self,
        burger_with_ingredients: Callable[[int], Burger],
        already_added_ingredients_count: int,
        ingredient_to_remove_index: int,
    ) -> None:
        burger = burger_with_ingredients(already_added_ingredients_count)
        burger.remove_ingredient(ingredient_to_remove_index)
        assert len(burger.ingredients) == already_added_ingredients_count - 1

    @pytest.mark.parametrize(
        'ingredients_count,index,new_index',
        MOVE_INGREDIENT_DATA,
    )
    def test_move_ingredient_positive_cases(
        self,
        burger_with_ingredients: Callable[[int], Burger],
        ingredients_count: int,
        index: int,
        new_index: int,
    ) -> None:
        burger = burger_with_ingredients(ingredients_count)
        ingredient_to_move = burger.ingredients[index]
        burger.move_ingredient(index, new_index)
        assert burger.ingredients[new_index] == ingredient_to_move

    def test_get_price(self, mock_bun: Mock, mock_ingredient: Mock) -> None:
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        assert (
            burger.get_price() ==
            mock_bun.get_price() * 2 + mock_ingredient.get_price()
        )

    def test_get_receipt(self, mock_bun: Mock, mock_ingredient: Mock) -> None:
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        assert burger.get_receipt() == RECEIPT_MOCKED_BUN_INGREDIENT
