"""ByteBites model classes.

Customer tracks a user's name and purchase history.
FoodItem stores the details for each menu item.
Menu manages the collection of food items and category filtering.
Transaction groups selected items and computes the total cost.
"""


class Customer:
	def __init__(self, name, purchase_history=None):
		self.name = name
		self.purchase_history = purchase_history or []

	def verify_user(self):
		return bool(self.purchase_history)


class FoodItem:
	def __init__(self, name, price, category, popularity_rating):
		self.name = name
		self.price = price
		self.category = category
		self.popularity_rating = popularity_rating


class Menu:
	def __init__(self, items=None):
		self.items = items or []

	def add_item(self, item):
		self.items.append(item)

	def filter_by_category(self, category):
		return [item for item in self.items if item.category == category]

	def sort_by_price(self, descending=False):
		return sorted(self.items, key=lambda item: item.price, reverse=descending)


class Transaction:
	def __init__(self, selected_items=None):
		self.selected_items = selected_items or []

	def compute_total(self):
		return sum(item.price for item in self.selected_items)


if __name__ == "__main__":
	burger = FoodItem("Spicy Burger", 8.99, "Entrees", 4.8)
	soda = FoodItem("Large Soda", 2.49, "Drinks", 4.2)
	ice_cream = FoodItem("Vanilla Ice Cream", 3.75, "Desserts", 4.5)

	menu = Menu()
	menu.add_item(burger)
	menu.add_item(soda)
	menu.add_item(ice_cream)

	print([item.name for item in menu.sort_by_price()])
	print([item.name for item in menu.filter_by_category("Drinks")])

	transaction = Transaction([burger, soda])
	print(transaction.compute_total())