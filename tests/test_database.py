from praktikum.database import Database
from test_data.database import DEFAULT_BUNS, DEFAULT_INGREDIENTS


class TestDatabase:
    def test_available_buns_correct_buns_count(self) -> None:
        db = Database()
        assert len(db.available_buns()) == len(DEFAULT_BUNS)

    def test_available_buns_correct_buns_list(self) -> None:
        db = Database()
        buns_list = db.available_buns()
        buns_list = [tuple(i.__dict__.values()) for i in buns_list]
        assert buns_list == DEFAULT_BUNS

    def test_available_ingredients_correct_ingredients_count(self) -> None:
        db = Database()
        assert len(db.available_ingredients()) == len(DEFAULT_INGREDIENTS)

    def test_available_buns_correct_ingredients_list(self) -> None:
        db = Database()
        ingredients_list = db.available_ingredients()
        ingredients_list = [
            tuple(i.__dict__.values()) for i in ingredients_list
        ]
        assert ingredients_list == DEFAULT_INGREDIENTS
