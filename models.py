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
		pass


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
		pass

	def filter_by_category(self, category):
		pass


class Transaction:
	def __init__(self, selected_items=None):
		self.selected_items = selected_items or []

	def compute_total(self):
		pass