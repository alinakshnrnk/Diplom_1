import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

FIXED_TYPE = INGREDIENT_TYPE_SAUCE
FIXED_NAME = "hot sauce"
FIXED_PRICE = 100


class TestIngredient:
    @pytest.mark.parametrize("price", [
        100,    # целое положительное число
        50.5,   # дробное число
        0,      # нулевая цена (граница)
    ])
    def test_get_price_returns_correct_price(self, price):
        ingredient = Ingredient(FIXED_TYPE, FIXED_NAME, price)
        assert ingredient.get_price() == price

    @pytest.mark.parametrize("name", [
        "hot sauce",    # только латиница
        "Острый соус",  # только кириллица
        "Sauce №1",     # латиница + спецсимвол + цифра
    ])
    def test_get_name_returns_correct_name(self, name):
        ingredient = Ingredient(FIXED_TYPE, name, FIXED_PRICE)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize("ingredient_type", [
        INGREDIENT_TYPE_SAUCE,
        INGREDIENT_TYPE_FILLING,
    ])
    def test_get_type_returns_correct_type(self, ingredient_type):
        ingredient = Ingredient(ingredient_type, FIXED_NAME, FIXED_PRICE)
        assert ingredient.get_type() == ingredient_type
