import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestBurger:
    def test_set_buns(self):
        burger = Burger()
        bun = Bun("shrimp bun", 130)
        burger.set_buns(bun)
        assert burger.bun == bun

    def test_add_ingredient(self):
        burger = Burger()
        ingredient = Ingredient("sauce", "hellriver", 20)
        burger.add_ingredient(ingredient)
        assert ingredient in burger.ingredients

    @pytest.mark.parametrize("index", [0, 1, 2])
    def test_remove_ingredient(self, index):
        burger = Burger()
        ingredient_a = Ingredient("SAUCE", "sauce a", 50)
        ingredient_b = Ingredient("FILLING", "filling b", 100)
        ingredient_c = Ingredient("SAUCE", "sauce c", 70)
        burger.add_ingredient(ingredient_a)
        burger.add_ingredient(ingredient_b)
        burger.add_ingredient(ingredient_c)

        expected_ingredients = [ingredient_a, ingredient_b, ingredient_c]
        burger.remove_ingredient(index)

        assert expected_ingredients[index] not in burger.ingredients
        assert len(burger.ingredients) == 2

    @pytest.mark.parametrize("index, new_index", [(0, 2), (2, 0), (1, 1)])
    def test_move_ingredient(self, index, new_index):
        burger = Burger()
        ingredient_a = Ingredient("SAUCE", "sauce a", 50)
        ingredient_b = Ingredient("FILLING", "filling b", 100)
        ingredient_c = Ingredient("SAUCE", "sauce c", 70)
        ingredients = [ingredient_a, ingredient_b, ingredient_c]
        for ingredient in ingredients:
            burger.add_ingredient(ingredient)

        burger.move_ingredient(index, new_index)

        assert burger.ingredients[new_index] == ingredients[index]

    def test_get_price(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100
        burger.set_buns(mock_bun)

        mock_ingredient_1 = Mock()
        mock_ingredient_1.get_price.return_value = 50
        mock_ingredient_2 = Mock()
        mock_ingredient_2.get_price.return_value = 30
        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)

        assert burger.get_price() == 280

    def test_get_receipt(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = "black bun"
        mock_bun.get_price.return_value = 100
        burger.set_buns(mock_bun)

        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = "SAUCE"
        mock_ingredient.get_name.return_value = "hot sauce"
        mock_ingredient.get_price.return_value = 50
        burger.add_ingredient(mock_ingredient)

        receipt = burger.get_receipt()

        expected_receipt = (
            "(==== black bun ====)\n"
            "= sauce hot sauce =\n"
            "(==== black bun ====)\n"
            "\n"
            "Price: 250"
        )
        assert receipt == expected_receipt
        