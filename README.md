# ByteBites

Backend data models for a food ordering app. Built as a tinker/learning activity.

## Overview

ByteBites manages customers, menu items, and transactions for a simple food ordering system.

## Models

| Class | Description |
|-------|-------------|
| `Customer` | Tracks a user's name and purchase history |
| `FoodItem` | Stores name, price, category, and popularity rating for a menu item |
| `Menu` | Holds all food items; supports filtering by category and sorting by price |
| `Transaction` | Groups selected items and computes the total cost |

## Usage

```python
from models import Customer, FoodItem, Menu, Transaction

burger = FoodItem("Spicy Burger", 8.99, "Entrees", 4.8)
soda = FoodItem("Large Soda", 2.49, "Drinks", 4.2)

menu = Menu()
menu.add_item(burger)
menu.add_item(soda)

print(menu.sort_by_price())           # sorted by price ascending
print(menu.filter_by_category("Drinks"))

transaction = Transaction([burger, soda])
print(transaction.compute_total())    # 11.48
```

## Running Tests

```bash
pytest test_bytebites.py
```

## Project Structure

```
bytebites_tinker_activity/
├── models.py           # Core data model classes
├── test_bytebites.py   # Pytest test suite
├── bytebites_spec.md   # Original feature spec
└── bytebites_design.md # Design notes
```
