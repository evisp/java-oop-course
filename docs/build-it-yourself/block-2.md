# Block 2. Inheritance and Polymorphism

*New kinds of product, with their own rules, in the same shop*

<p class="meta"><span class="badge">Practises week 7</span><span class="badge">5 tasks</span><span class="badge">About 2 hours</span><span class="badge badge--accent">Needs: Block 1, Tasks 1.1 to 1.4</span></p>

The shop starts selling things that do not behave like an ordinary product. Milk expires. An e-book never runs out. A bundle is several products sold together. You write each one as a subclass of `Product`, and the `Inventory` from Block 1 works with all of them without a single change.

**What you practise**

- Extending a class, overriding with `@Override`, and reusing the parent's code with `super`
- A class that *is* a product and *has* products at the same time
- Writing subclasses that keep the parent's rules, so code written for the parent never breaks

## Set up

1.  Keep working in the same project. Block 2 uses `addProduct`, `findById`, `sell` and `restock` from Block 1, so finish Tasks 1.1 to 1.4 first.
2.  Add this method to `Product`, just above `toString`:

    ```java
        // Added in Block 2. Each kind of product overrides it.
        public String getKind() {
            return "Product";
        }
    ```

3.  Copy the six new files below into `src`, then run `SelfCheck2`.

=== "PerishableProduct.java"

    ```java
    /**
     * A product that expires, such as food.
     */
    public class PerishableProduct extends Product {

        private int daysLeft;

        // Given.
        public PerishableProduct(String id, String name, String category,
                                 double price, int quantity, int daysLeft) {
            super(id, name, category, price, quantity);
            this.daysLeft = daysLeft;
        }

        // Given.
        public int getDaysLeft() {
            return daysLeft;
        }

        // Task 2.1  One day passes. Days left never go below 0.
        public void nextDay() {
            throw new UnsupportedOperationException("Task 2.1");
        }

        // Task 2.1  30% off with 2 days or fewer left.
        @Override
        public double getPrice() {
            throw new UnsupportedOperationException("Task 2.1");
        }

        // Task 2.1  Nothing can be sold once expired.
        @Override
        public boolean removeStock(int amount) {
            throw new UnsupportedOperationException("Task 2.1");
        }
    }
    ```

=== "DigitalProduct.java"

    ```java
    /**
     * A product that is downloaded, such as an e-book. It never runs out.
     */
    public class DigitalProduct extends Product {

        // Given. A digital product keeps no stock, so its quantity is 0.
        public DigitalProduct(String id, String name, String category,
                              double price) {
            super(id, name, category, price, 0);
        }

        // Task 2.2  Any positive amount sells. The quantity stays 0.
        @Override
        public boolean removeStock(int amount) {
            throw new UnsupportedOperationException("Task 2.2");
        }

        // Task 2.2  There is nothing to restock.
        @Override
        public boolean addStock(int amount) {
            throw new UnsupportedOperationException("Task 2.2");
        }
    }
    ```

=== "Bundle.java"

    ```java
    import java.util.ArrayList;
    import java.util.List;

    /**
     * Several products sold together, for 10% less than buying them apart.
     */
    public class Bundle extends Product {

        private final List<Product> items = new ArrayList<>();

        // Given. A bundle has no price of its own: it comes from its items.
        public Bundle(String id, String name, int quantity) {
            super(id, name, "Bundles", 0.00, quantity);
        }

        // Task 2.3  Adds an item. False for null or for the bundle itself.
        public boolean addItem(Product item) {
            throw new UnsupportedOperationException("Task 2.3");
        }

        // Task 2.3  The prices of the items added up, minus 10%.
        @Override
        public double getPrice() {
            throw new UnsupportedOperationException("Task 2.3");
        }
    }
    ```

=== "FreeSample.java"

    ```java
    /**
     * A sample given away for free. Given, and it has a bug: Task 2.5.
     */
    public class FreeSample extends Product {

        public FreeSample(String id, String name, int quantity) {
            super(id, name, "Samples", 0.00, quantity);
        }

        // Samples are given away, never sold.
        @Override
        public boolean removeStock(int amount) {
            throw new IllegalStateException("Samples are not for sale");
        }

        @Override
        public String getKind() {
            return "Sample";
        }
    }
    ```

=== "Block2.java"

    ```java
    /**
     * Block 2. Runs every task and prints what each call returned.
     * It stops at the first task you have not written yet.
     */
    public class Block2 {

        public static void main(String[] args) {
            Inventory shop = new Inventory();
            Product lamp = new Product("P-202", "Desk lamp", "Home", 29.00, 6);
            Product pen = new Product("P-203", "Fountain pen", "Stationery",
                    24.00, 3);
            shop.addProduct(new Product(
                    "P-201", "Notebook A5", "Stationery", 2.40, 100));
            shop.addProduct(lamp);
            shop.addProduct(pen);

            System.out.println("Task 2.1 Perishable");
            PerishableProduct milk = new PerishableProduct(
                    "F-301", "Fresh milk", "Food", 1.20, 30, 3);
            shop.addProduct(milk);
            show("price, 3 days left", price(milk));
            milk.nextDay();
            show("price, 2 days left", price(milk));
            milk.nextDay();
            milk.nextDay();
            milk.nextDay();
            show("days left after 4 days", milk.getDaysLeft());
            show("sell F-301 x1", shop.sell("F-301", 1));

            System.out.println("\nTask 2.2 Digital");
            DigitalProduct book = new DigitalProduct(
                    "D-401", "Java e-book", "Books", 12.00);
            shop.addProduct(book);
            show("sell D-401 x5", shop.sell("D-401", 5));
            show("quantity", book.getQuantity());
            show("restock D-401 x10", shop.restock("D-401", 10));
            show("stock value", price(book.getStockValue()));

            System.out.println("\nTask 2.3 Bundle");
            Bundle desk = new Bundle("B-501", "Desk set", 4);
            show("add lamp", desk.addItem(lamp));
            show("add pen", desk.addItem(pen));
            show("add null", desk.addItem(null));
            show("add itself", desk.addItem(desk));
            show("price", price(desk));
            shop.addProduct(desk);

            System.out.println("\nTask 2.4 One report for every kind");
            printReport(shop);

            System.out.println("\nTask 2.5 Free sample");
            shop.addProduct(new FreeSample("S-601", "Pen sample", 50));
            show("sell S-601 x1", shop.sell("S-601", 1));
            show("size", shop.size());
        }

        // Given. Prints one call and its result on one line.
        private static void show(String call, Object result) {
            System.out.printf("  %-28s %s%n", call, result);
        }

        // Given.
        private static String price(Product product) {
            return price(product.getPrice());
        }

        // Given.
        private static String price(double amount) {
            return String.format("%.2f", amount);
        }

        // Given. The Block 1 report, with the kind of each product.
        private static void printReport(Inventory inventory) {
            for (Product product : inventory.getProducts()) {
                System.out.printf("  %-6s %-12s %-14s %8.2f %5d%n",
                        product.getId(), product.getKind(), product.getName(),
                        product.getPrice(), product.getQuantity());
            }
            System.out.printf("  Total stock value: %.2f EUR%n",
                    inventory.totalStockValue());
        }
    }
    ```

=== "SelfCheck2.java"

    ```java
    /**
     * Block 2 self-check. Run it after each task. Given: do not change it.
     */
    public class SelfCheck2 {

        private static int failed = 0;

        public static void main(String[] args) {
            for (int task = 1; task <= 5; task++) {
                try {
                    run(task);
                } catch (UnsupportedOperationException e) {
                    System.out.println("Task 2." + task + "  not written yet");
                    failed++;
                } catch (RuntimeException e) {
                    check("2." + task, "crashed: " + e, false);
                }
            }
            System.out.println(failed == 0 ? "All checks passed."
                    : failed + " check(s) to look at.");
        }

        private static void run(int task) {
            switch (task) {
                case 1 -> {
                    PerishableProduct milk = new PerishableProduct(
                            "F", "Milk", "Food", 2.00, 10, 3);
                    check("2.1", "full price with 3 days left",
                            close(milk.getPrice(), 2.00));
                    milk.nextDay();
                    check("2.1", "30% off with 2 days left",
                            close(milk.getPrice(), 1.40));
                    milk.nextDay();
                    milk.nextDay();
                    milk.nextDay();
                    check("2.1", "days left never below 0",
                            milk.getDaysLeft() == 0);
                    check("2.1", "cannot sell once expired",
                            !milk.removeStock(1) && milk.getQuantity() == 10);
                }
                case 2 -> {
                    DigitalProduct book = new DigitalProduct(
                            "D", "E-book", "Books", 5.00);
                    check("2.2", "always sells, quantity stays 0",
                            book.removeStock(3) && book.getQuantity() == 0);
                    check("2.2", "cannot be restocked", !book.addStock(5));
                }
                case 3 -> {
                    Bundle set = new Bundle("B", "Set", 1);
                    set.addItem(new Product("A", "A", "X", 10.00, 1));
                    set.addItem(new Product("C", "C", "X", 20.00, 1));
                    check("2.3", "price is the items minus 10%",
                            close(set.getPrice(), 27.00));
                    check("2.3", "refuses null and itself",
                            !set.addItem(null) && !set.addItem(set));
                }
                case 4 -> check("2.4", "each kind names itself",
                        new PerishableProduct("F", "M", "F", 1, 1, 1).getKind()
                                .equals("Perishable")
                        && new DigitalProduct("D", "E", "B", 1).getKind()
                                .equals("Digital")
                        && new Bundle("B", "S", 1).getKind().equals("Bundle"));
                default -> {
                    Inventory shop = new Inventory();
                    shop.addProduct(new FreeSample("S", "Sample", 5));
                    check("2.5", "selling a sample returns false",
                            !shop.sell("S", 1));
                }
            }
        }

        private static boolean close(double a, double b) {
            return Math.abs(a - b) < 0.001;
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

### Task 2.1 Perishable products

In `PerishableProduct`:

- `nextDay()` takes one day off `daysLeft`. It never goes below 0.
- `getPrice()` gives 30% off the normal price when 2 days or fewer are left.
- `removeStock(amount)` returns `false` once `daysLeft` is 0. Otherwise it follows the normal rule.

??? tip "Hint"

    Do not copy the checks from `Product`. `super.getPrice()` and `super.removeStock(amount)` already do the normal part.

### Task 2.2 Digital products

In `DigitalProduct`:

- `removeStock(amount)` returns `true` for any positive amount and `false` otherwise. The quantity stays 0.
- `addStock(amount)` always returns `false`.

You do not need to override `getStockValue()`. Work out why before you move on.

### Task 2.3 Bundles

In `Bundle`:

- `addItem(item)` adds a product to the bundle. It returns `false` for `null` and for the bundle itself.
- `getPrice()` adds up `getPrice()` of every item and takes 10% off.

A bundle *is* a product, so it extends `Product`. It also *has* products, so it keeps them in a list. Use each item's own `getPrice()`, so that milk close to its date makes the bundle cheaper too.

### Task 2.4 One report for every kind

Override `getKind()` in your three classes, so it returns `"Perishable"`, `"Digital"` and `"Bundle"`. Run `Block2` and look at the report.

Then answer in a comment at the top of `Block2`: you wrote `totalStockValue()` in Block 1, before any of these classes existed. Why is the total still right for all of them?

### Task 2.5 The broken free sample

`FreeSample` is given, and it has a bug. Once Tasks 2.1 to 2.4 work, `Block2` stops here:

```text
Task 2.5 Free sample
Exception in thread "main" java.lang.IllegalStateException: Samples are not for sale
	at FreeSample.removeStock(FreeSample.java:13)
	at Inventory.sell(Inventory.java:75)
	at Block2.main(Block2.java:53)
```

Your line numbers may differ. `Inventory.sell` was written for `Product` and is correct. Find which rule of `Product` the sample breaks, and fix `FreeSample` only. Do not change `Inventory`, and do not use `instanceof`.

??? tip "Hint"

    Read the comment above `removeStock` in `Product`. What does a product do when it cannot give out the stock you asked for?

## Check your work

`SelfCheck2` should end with `All checks passed.`

??? success "What `Block2` prints when every task is done"

    ```text
    Task 2.1 Perishable
      price, 3 days left           1.20
      price, 2 days left           0.84
      days left after 4 days       0
      sell F-301 x1                false

    Task 2.2 Digital
      sell D-401 x5                true
      quantity                     0
      restock D-401 x10            false
      stock value                  0.00

    Task 2.3 Bundle
      add lamp                     true
      add pen                      true
      add null                     false
      add itself                   false
      price                        47.70

    Task 2.4 One report for every kind
      P-201  Product      Notebook A5        2.40   100
      P-202  Product      Desk lamp         29.00     6
      P-203  Product      Fountain pen      24.00     3
      F-301  Perishable   Fresh milk         0.84    30
      D-401  Digital      Java e-book       12.00     0
      B-501  Bundle       Desk set          47.70     4
      Total stock value: 702.00 EUR

    Task 2.5 Free sample
      sell S-601 x1                false
      size                         7
    ```

## Before you go on

1.  `DigitalProduct.addStock` always returns `false`, and `FreeSample.removeStock` used to throw an exception. Both refuse something. Why is one fine and the other a bug?
2.  Could `Bundle` extend `ArrayList<Product>` instead of keeping a list? What would the shop lose?

??? success "Answers"

    1.  The comment in `Product` says that `removeStock` answers `true` or `false`, and `Inventory.sell` relies on that. Returning `false` follows the rule. Throwing an exception breaks code that was written for `Product`. This is the substitution rule from week 7.
    2.  A bundle would no longer be a `Product`, because a class has only one parent. It could not go into the inventory, and every list method, such as `clear` or `remove`, would become part of what a bundle can do.

<div class="page-nav" markdown>
[Back to Build It Yourself](index.md){ .page-nav__next }
</div>
