# ByteBites UML Design

```mermaid
classDiagram
    class Customer {
        +String name
        +List~Transaction~ purchaseHistory
        +verifyUser() bool
    }

    class FoodItem {
        +String name
        +float price
        +String category
        +float popularityRating
    }

    class Menu {
        +List~FoodItem~ items
        +addItem(item: FoodItem) void
        +filterByCategory(category: String) List~FoodItem~
    }

    class Transaction {
        +List~FoodItem~ selectedItems
        +computeTotal() float
    }

    Customer "1" --> "0..*" Transaction : purchase history
    Transaction "1" --> "1..*" FoodItem : contains
    Menu "1" --> "0..*" FoodItem : manages
```

The design stays within the four core classes from the spec and keeps the relationships aligned with the request: customers have purchase history, the menu manages the catalog, and transactions collect selected items and compute totals.