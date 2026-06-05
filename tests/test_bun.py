import pytest
from praktikum.bun import Bun

FIXED_PRICE = 100
FIXED_NAME = "Classic Bun"


class TestBun:
    @pytest.mark.parametrize("name", [
        "Classic Bun",   # только латиница
        "Булочка",       # только кириллица
        "Bun №1",        # латиница + спецсимвол + цифра
    ])
    def test_get_name_returns_correct_name(self, name):
        bun = Bun(name, FIXED_PRICE)
        assert bun.get_name() == name

    @pytest.mark.parametrize("price", [
        100,    # целое положительное число
        200.5,  # дробное число
        0,      # нулевая цена (граница)
    ])
    def test_get_price_returns_correct_price(self, price):
        bun = Bun(FIXED_NAME, price)
        assert bun.get_price() == price
