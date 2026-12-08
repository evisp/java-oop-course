# Block 1. Collections

*Add, find, count and change the products in a shop*

<p class="meta"><span class="badge">Practises weeks 3 and 4</span><span class="badge">6 tasks</span><span class="badge">About 2 hours</span></p>

A small shop keeps its products in an `Inventory`, which holds them in a list. `Product` is finished. You write the methods of `Inventory` that add, find, count, sell and filter, and the report at the end.

**What you practise**

- Walking through a list to find, count and add up
- Giving a clear answer: `true` or `false`, the object, `null`, or an empty list
- Letting each object check its own rules instead of changing it from outside

## Set up

1.  Create a project called `build-it-yourself` and copy the four files below into its `src` folder.
2.  Read `Product` first. It is complete, and `addStock` and `removeStock` already check their amounts.
3.  Run `SelfCheck1`. Every task says `not written yet`. That is your starting point.

=== "Product.java"

    ```java
    /**
     * One product in the shop. Given: you do not need to change this class
     * in Block 1.
     */
    public class Product {

        private final String id;
        private final String name;
        private final String category;
        private final double price;
        private int quantity;

        public Product(String id, String name, String category,
                       double price, int quantity) {
            this.id = id;
            this.name = name;
            this.category = category;
            this.price = price;
            this.quantity = quantity;
        }

        public String getId() {
            return id;
        }

        public String getName() {
            return name;
        }

        public String getCategory() {
            return category;
        }

        public double getPrice() {
            return price;
        }

        public int getQuantity() {
            return quantity;
        }

        // The value of everything on the shelf: price times quantity.
        public double getStockValue() {
            return getPrice() * getQuantity();
        }

        // Adds stock. Returns false, and changes nothing, if amount <= 0.
        public boolean addStock(int amount) {
            if (amount <= 0) {
                return false;
            }
            quantity += amount;
            return true;
        }

        // Removes stock. Returns false, and changes nothing, if amount <= 0
        // or if there is not enough on the shelf.
        public boolean removeStock(int amount) {
            if (amount <= 0 || amount > quantity) {
                return false;
            }
            quantity -= amount;
            return true;
        }

        @Override
        public String toString() {
            return String.format("%s %s: %.2f EUR x %d",
                    id, name, getPrice(), getQuantity());
        }
    }
    ```

=== "Inventory.java"

    ```java
    import java.util.ArrayList;
    import java.util.List;

    /**
     * All the products in the shop. You write the methods marked Task 1.x.
     * Replace each throw line with your code.
     */
    public class Inventory {

        private final List<Product> products = new ArrayList<>();

        // Given. A copy, so callers cannot change the inventory's own list.
        public List<Product> getProducts() {
            return new ArrayList<>(products);
        }

        // Given.
        public int size() {
            return products.size();
        }

        // Task 1.1  Adds the product. False for null or an id already here.
        public boolean addProduct(Product product) {
            throw new UnsupportedOperationException("Task 1.1");
        }

        // Task 1.2  The product with this id, or null.
        public Product findById(String id) {
            throw new UnsupportedOperationException("Task 1.2");
        }

        // Task 1.2  Every product whose name contains the text, any case.
        public List<Product> searchByName(String text) {
            throw new UnsupportedOperationException("Task 1.2");
        }

        // Task 1.3  How many products are in this category, any case.
        public int countInCategory(String category) {
            throw new UnsupportedOperationException("Task 1.3");
        }

        // Task 1.3  The stock value of all products together.
        public double totalStockValue() {
            throw new UnsupportedOperationException("Task 1.3");
        }

        // Task 1.4  Sells from the product with this id.
        public boolean sell(String id, int amount) {
            throw new UnsupportedOperationException("Task 1.4");
        }

        // Task 1.4  Adds stock to the product with this id.
        public boolean restock(String id, int amount) {
            throw new UnsupportedOperationException("Task 1.4");
        }

        // Task 1.4  Removes the product with this id.
        public boolean removeById(String id) {
            throw new UnsupportedOperationException("Task 1.4");
        }

        // Task 1.5  Products with fewer than limit items in stock.
        public List<Product> lowStock(int limit) {
            throw new UnsupportedOperationException("Task 1.5");
        }

        // Task 1.5  The product with the lowest price, or null.
        public Product cheapest() {
            throw new UnsupportedOperationException("Task 1.5");
        }
    }
    ```

=== "Block1.java"

    ```java
    /**
     * Block 1. Runs every task and prints what each call returned.
     * It stops at the first task you have not written yet.
     */
    public class Block1 {

        public static void main(String[] args) {
            Inventory shop = new Inventory();

            System.out.println("Task 1.1 Add");
            show("add P-101", shop.addProduct(new Product(
                    "P-101", "USB-C cable", "Electronics", 6.50, 40)));
            shop.addProduct(new Product(
                    "P-102", "Wireless mouse", "Electronics", 18.90, 12));
            shop.addProduct(new Product(
                    "P-103", "Notebook A5", "Stationery", 2.40, 150));
            shop.addProduct(new Product(
                    "P-104", "Fountain pen", "Stationery", 24.00, 3));
            shop.addProduct(new Product(
                    "P-105", "Clean Code", "Books", 39.90, 5));
            shop.addProduct(new Product(
                    "P-106", "Desk lamp", "Home", 29.00, 0));
            show("add P-101 again", shop.addProduct(new Product(
                    "P-101", "Another cable", "Electronics", 5.00, 1)));
            show("add null", shop.addProduct(null));
            show("size", shop.size());

            System.out.println("\nTask 1.2 Find");
            show("findById P-104", shop.findById("P-104"));
            show("findById P-999", shop.findById("P-999"));
            show("searchByName c", shop.searchByName("c"));
            show("searchByName chair", shop.searchByName("chair"));

            System.out.println("\nTask 1.3 Count and total");
            show("countInCategory electronics",
                    shop.countInCategory("electronics"));
            show("countInCategory Garden", shop.countInCategory("Garden"));
            show("totalStockValue",
                    String.format("%.2f", shop.totalStockValue()));

            System.out.println("\nTask 1.4 Sell, restock, remove");
            show("sell P-104 x2", shop.sell("P-104", 2));
            show("sell P-104 x2", shop.sell("P-104", 2));
            show("sell P-999 x1", shop.sell("P-999", 1));
            show("restock P-106 x10", shop.restock("P-106", 10));
            show("restock P-106 x0", shop.restock("P-106", 0));
            show("removeById P-105", shop.removeById("P-105"));
            show("removeById P-105", shop.removeById("P-105"));
            show("size", shop.size());

            System.out.println("\nTask 1.5 Filter");
            show("lowStock 5", shop.lowStock(5));
            show("lowStock 1", shop.lowStock(1));
            show("cheapest", shop.cheapest());
            show("cheapest, empty", new Inventory().cheapest());

            System.out.println("\nTask 1.6 Report");
            printReport(shop);
        }

        // Given. Prints one call and its result on one line.
        private static void show(String call, Object result) {
            System.out.printf("  %-28s %s%n", call, result);
        }

        // Task 1.6  One line per product, then the total. See the page.
        private static void printReport(Inventory inventory) {
            throw new UnsupportedOperationException("Task 1.6");
        }
    }
    ```

=== "SelfCheck1.java"

    ```java
    /**
     * Block 1 self-check. Run it after each task. Given: do not change it.
     */
    public class SelfCheck1 {

        private static int failed = 0;

        public static void main(String[] args) {
            for (int task = 1; task <= 5; task++) {
                try {
                    run(task);
                } catch (UnsupportedOperationException e) {
                    System.out.println("Task 1." + task + "  not written yet");
                    failed++;
                }
            }
            System.out.println(failed == 0 ? "All checks passed."
                    : failed + " check(s) to look at.");
        }

        private static void run(int task) {
            Inventory shop = new Inventory();
            Product red = new Product("P-1", "Red pen", "Stationery", 1.50, 10);
            Product blue = new Product("P-2", "Blue pen", "Stationery", 1.50, 2);
            Product lamp = new Product("P-3", "Lamp", "Home", 20.00, 0);
            if (task == 1) {
                check("1.1", "adds a new product", shop.addProduct(red));
                check("1.1", "refuses the same id twice", !shop.addProduct(
                        new Product("P-1", "Pen", "Stationery", 1.00, 1)));
                check("1.1", "refuses null", !shop.addProduct(null));
                return;
            }
            shop.addProduct(red);
            shop.addProduct(blue);
            shop.addProduct(lamp);
            switch (task) {
                case 2 -> {
                    check("1.2", "finds by id", shop.findById("P-2") == blue);
                    check("1.2", "null for a missing id",
                            shop.findById("P-9") == null);
                    check("1.2", "search ignores case",
                            shop.searchByName("PEN").size() == 2);
                    check("1.2", "empty list, never null, when nothing matches",
                            shop.searchByName("chair").isEmpty());
                }
                case 3 -> {
                    check("1.3", "count ignores case",
                            shop.countInCategory("STATIONERY") == 2);
                    check("1.3", "total is 18.00",
                            Math.abs(shop.totalStockValue() - 18.00) < 0.001);
                }
                case 4 -> {
                    check("1.4", "cannot sell more than in stock",
                            !shop.sell("P-2", 3) && blue.getQuantity() == 2);
                    check("1.4", "false for a missing id", !shop.sell("P-9", 1));
                    check("1.4", "refuses to restock 0", !shop.restock("P-3", 0));
                    check("1.4", "removes once, then false",
                            shop.removeById("P-3") && !shop.removeById("P-3"));
                }
                default -> {
                    check("1.5", "lowStock means below the limit",
                            shop.lowStock(2).size() == 1);
                    check("1.5", "cheapest: the first of a tie",
                            shop.cheapest() == red);
                    check("1.5", "cheapest of nothing is null",
                            new Inventory().cheapest() == null);
                }
            }
        }

        private static void check(String task, String what, boolean ok) {
            System.out.printf("Task %s  %s  %s%n",
                    task, ok ? "PASS" : "FAIL", what);
            if (!ok) {
                failed++;
            }
        }
    }
    ```

## Tasks

Do them in order. Task 1.1 comes first because the self-check needs it to fill the inventory for every other task.

### Task 1.1 Add a product

```java
public boolean addProduct(Product product)
```

- Return `false`, and change nothing, if `product` is `null` or if a product with the same id is already in the inventory.
- Otherwise add it at the end of the list and return `true`.

??? tip "Hint"

    Task 1.2 asks you to find a product by its id. You can write `findById` first and use it here.

### Task 1.2 Find

```java
public Product findById(String id)
public List<Product> searchByName(String text)
```

- `findById` returns the product with exactly this id, or `null` if there is none.
- `searchByName` returns a new list of every product whose name contains `text`, ignoring upper and lower case, in the order they were added.
- When nothing matches, `searchByName` returns an empty list, never `null`.

??? tip "Hint"

    Turn both the name and the text to lower case before you compare them.

### Task 1.3 Count and total

```java
public int countInCategory(String category)
public double totalStockValue()
```

- `countInCategory` counts the products in a category, ignoring upper and lower case.
- `totalStockValue` adds up `getStockValue()` of every product. Use that method, not your own price times quantity. Block 2 shows why.

### Task 1.4 Sell, restock, remove

```java
public boolean sell(String id, int amount)
public boolean restock(String id, int amount)
public boolean removeById(String id)
```

- All three return `false` if there is no product with that id.
- `sell` and `restock` leave the amount checks to the product: they return what `removeStock` or `addStock` returns.
- `removeById` removes the product and returns `true`.

??? tip "Hint"

    The inventory never changes a quantity itself. It finds the product and asks it. This is the delegation from week 5.

### Task 1.5 Filter

```java
public List<Product> lowStock(int limit)
public Product cheapest()
```

- `lowStock` returns a new list of the products with *fewer than* `limit` items in stock.
- `cheapest` returns the product with the lowest price, or `null` if the inventory is empty. When two products have the same price, return the one added first.

### Task 1.6 The report

Write `printReport` in `Block1`. Print one line per product, then the total:

```java
"  %-6s %-16s %8.2f %5d%n"        // id, name, price, quantity
"  Total stock value: %.2f EUR%n"
```

Use `getProducts()` and `totalStockValue()`. The report never touches the list inside `Inventory`.

## Check your work

`SelfCheck1` should end with `All checks passed.` It checks Tasks 1.1 to 1.5. For Task 1.6, compare your report with the last lines below.

??? success "What `Block1` prints when every task is done"

    ```text
    Task 1.1 Add
      add P-101                    true
      add P-101 again              false
      add null                     false
      size                         6

    Task 1.2 Find
      findById P-104               P-104 Fountain pen: 24.00 EUR x 3
      findById P-999               null
      searchByName c               [P-101 USB-C cable: 6.50 EUR x 40, P-105 Clean Code: 39.90 EUR x 5]
      searchByName chair           []

    Task 1.3 Count and total
      countInCategory electronics  2
      countInCategory Garden       0
      totalStockValue              1118.30

    Task 1.4 Sell, restock, remove
      sell P-104 x2                true
      sell P-104 x2                false
      sell P-999 x1                false
      restock P-106 x10            true
      restock P-106 x0             false
      removeById P-105             true
      removeById P-105             false
      size                         5

    Task 1.5 Filter
      lowStock 5                   [P-104 Fountain pen: 24.00 EUR x 1]
      lowStock 1                   []
      cheapest                     P-103 Notebook A5: 2.40 EUR x 150
      cheapest, empty              null

    Task 1.6 Report
      P-101  USB-C cable          6.50    40
      P-102  Wireless mouse      18.90    12
      P-103  Notebook A5          2.40   150
      P-104  Fountain pen        24.00     1
      P-106  Desk lamp           29.00    10
      Total stock value: 1160.80 EUR
    ```

## Before you go on

1.  Why does `getProducts()` return a copy of the list instead of the list itself?
2.  `sell` could check the quantity and subtract from it directly. Why is it better to call `removeStock`?

??? success "Answers"

    1.  With the list itself, any caller could add, remove or reorder products without going through `Inventory`, and skip every rule in `addProduct`.
    2.  The rule about stock lives in one place, `Product`. If it changes, `Inventory` does not need to know. In Block 2 different kinds of product will have different rules, and `sell` will still be right.

<div class="page-nav" markdown>
[Block 2 · Inheritance and polymorphism](block-2.md){ .page-nav__next }
</div>
