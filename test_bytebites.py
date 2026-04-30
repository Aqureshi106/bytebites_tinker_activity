from models import FoodItem, Menu, Transaction


def test_calculate_total_with_multiple_items():
	burger = FoodItem("Spicy Burger", 10.0, "Entrees", 4.8)
	soda = FoodItem("Large Soda", 5.0, "Drinks", 4.2)

	transaction = Transaction([burger, soda])

	assert transaction.compute_total() == 15.0


def test_order_total_is_zero_when_empty():
	transaction = Transaction([])

	assert transaction.compute_total() == 0


def test_filtering_menu_items_by_category():
	burger = FoodItem("Spicy Burger", 10.0, "Entrees", 4.8)
	soda = FoodItem("Large Soda", 5.0, "Drinks", 4.2)
	dessert = FoodItem("Chocolate Cake", 6.0, "Desserts", 4.7)

	menu = Menu([burger, soda, dessert])

	drinks = menu.filter_by_category("Drinks")

	assert drinks == [soda]
