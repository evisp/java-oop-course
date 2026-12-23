# Ordered Collections

*When the order matters*

<p class="meta"><span class="badge">50 minutes</span><span class="badge">Week 10, session 2</span><span class="badge badge--accent">Needs: Maps and Sets, Interfaces</span><a class="badge badge--link" href="https://github.com/evisp/java-oop-lectures/tree/main/week-10-maps-and-sets">Lecture code</a></p>

**What you will learn**

- What order `HashMap`, `LinkedHashMap` and `TreeMap` give back, and how to choose between them
- How `TreeMap` and `TreeSet` keep their contents sorted, with `Comparable` or a `Comparator`
- How a queue and a stack decide what comes next, and how `ArrayDeque` gives you both

## The problem

The library from last session has its catalogue now. Three new requests arrive in the same week.

The head librarian wants a list of how many books each author lent this week, in alphabetical order, to pin on the noticeboard. The librarian keeps the counts in the catalogue's way, by key, and prints them. They come out in an order nobody chose.

Knuth's book is out on loan, and three readers ask for it: Ada on Monday, Alan on Tuesday, Grace on Wednesday. When the book comes back, who gets it? Everyone at the desk agrees: Ada, because she asked first.

Returned books are put on a cart, one on top of the other. The person shelving them takes the book on top, which is the one that was returned last. Nobody digs to the bottom of the cart.

Three collections of the same kind of thing, and three different rules for what comes out first: sorted, first come, last come.

How does a collection know which order you want, and what does it cost to keep it?

## Building the idea

### Three orders for the same entries

The librarian records the loans of five authors as they come in: Turing, Hopper, Knuth, Liskov, Dijkstra. Then prints them three times, from three kinds of map.

<svg viewBox="0 0 520 242" role="img" xmlns="http://www.w3.org/2000/svg"><title>The same entries printed from three kinds of map</title><desc>Five authors are put in this order: Turing, Hopper, Knuth, Liskov, Dijkstra. A HashMap prints Liskov, Knuth, Hopper, Turing, Dijkstra: no promised order. A LinkedHashMap prints them in the order of put. A TreeMap prints them sorted: Dijkstra, Hopper, Knuth, Liskov, Turing.</desc><text x="16" y="22" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)">put, in this order:</text><text x="130" y="22" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" font-weight="700">Turing, Hopper, Knuth, Liskov, Dijkstra</text><rect x="16" y="38" width="156" height="168" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="94" y="60" font-family="JetBrains Mono, monospace" font-size="12" fill="var(--c-ink)" font-weight="700" text-anchor="middle">HashMap</text><text x="94" y="76" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)" text-anchor="middle">no promised order</text><rect x="30" y="88" width="128" height="18" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="40" y="101" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">1</text><text x="56" y="101" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Liskov</text><rect x="30" y="110" width="128" height="18" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="40" y="123" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">2</text><text x="56" y="123" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Knuth</text><rect x="30" y="132" width="128" height="18" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="40" y="145" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">3</text><text x="56" y="145" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Hopper</text><rect x="30" y="154" width="128" height="18" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="40" y="167" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">4</text><text x="56" y="167" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Turing</text><rect x="30" y="176" width="128" height="18" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="40" y="189" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">5</text><text x="56" y="189" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Dijkstra</text><rect x="182" y="38" width="156" height="168" rx="8" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="2"/><text x="260" y="60" font-family="JetBrains Mono, monospace" font-size="12" fill="var(--c-ink)" font-weight="700" text-anchor="middle">LinkedHashMap</text><text x="260" y="76" font-family="Inter, sans-serif" font-size="10" fill="var(--c-accent)" font-weight="700" text-anchor="middle">the order of put</text><rect x="196" y="88" width="128" height="18" rx="4" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="206" y="101" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">1</text><text x="222" y="101" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Turing</text><rect x="196" y="110" width="128" height="18" rx="4" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="206" y="123" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">2</text><text x="222" y="123" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Hopper</text><rect x="196" y="132" width="128" height="18" rx="4" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="206" y="145" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">3</text><text x="222" y="145" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Knuth</text><rect x="196" y="154" width="128" height="18" rx="4" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="206" y="167" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">4</text><text x="222" y="167" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Liskov</text><rect x="196" y="176" width="128" height="18" rx="4" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="206" y="189" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">5</text><text x="222" y="189" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Dijkstra</text><rect x="348" y="38" width="156" height="168" rx="8" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="2"/><text x="426" y="60" font-family="JetBrains Mono, monospace" font-size="12" fill="var(--c-ink)" font-weight="700" text-anchor="middle">TreeMap</text><text x="426" y="76" font-family="Inter, sans-serif" font-size="10" fill="var(--c-accent)" font-weight="700" text-anchor="middle">sorted</text><rect x="362" y="88" width="128" height="18" rx="4" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="372" y="101" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">1</text><text x="388" y="101" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Dijkstra</text><rect x="362" y="110" width="128" height="18" rx="4" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="372" y="123" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">2</text><text x="388" y="123" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Hopper</text><rect x="362" y="132" width="128" height="18" rx="4" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="372" y="145" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">3</text><text x="388" y="145" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Knuth</text><rect x="362" y="154" width="128" height="18" rx="4" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="372" y="167" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">4</text><text x="388" y="167" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Liskov</text><rect x="362" y="176" width="128" height="18" rx="4" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="372" y="189" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">5</text><text x="388" y="189" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)">Turing</text><text x="16" y="232" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">The same five entries. The class decides the order you get back.</text></svg>

The first map files every author by hash code, like the drawers last session. To print, it walks the buckets from first to last, so the order depends on the hash codes and on the size of the map. It is not random, but nobody chose it, and it can change when the map grows.

The second map files the authors the same way, and also links each new entry to the one before it, like a string tied from card to card in the order they were filed. Printing follows the string: the order they arrived.

The third map keeps its keys sorted. Every new key is put in its place among the others as it arrives, so printing is already in alphabetical order.

### Sorted means compared

To keep authors sorted, the map has to ask, again and again: *does this name come before that one?* For names the answer is alphabetical order. For your own classes, you decide.

You decided it in week 8. `Comparable` gave a class its own order, through `compareTo`, and a `Comparator` supplied any other order from outside. A sorted map or set uses exactly these. And it trusts them completely: if `compareTo` says two keys are equal, by returning 0, the sorted map treats them as the same key.

### Whose turn is next

The reservation list and the returns cart are different. Nobody looks things up in them by a key. They answer only one question: *which one next?*

<svg viewBox="0 0 520 206" role="img" xmlns="http://www.w3.org/2000/svg"><title>A queue and a stack</title><desc>On the left, the reservation list for a book is a queue: Ada at the front, then Alan, then Grace at the back. New readers join at the back with offer, and the next reader is taken from the front with poll. First in, first out. On the right, the returns cart is a stack: Emma was returned first and is at the bottom, then Dune, then Ulysses on top, returned last. Books go on with push and come off the top with pop. Last in, first out.</desc><text x="16" y="22" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Reservations: a queue</text><text x="300" y="22" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Returns cart: a stack</text><rect x="62" y="66" width="52" height="32" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="88" y="86" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Ada</text><rect x="120" y="66" width="52" height="32" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="146" y="86" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" text-anchor="middle">Alan</text><rect x="178" y="66" width="52" height="32" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="204" y="86" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" text-anchor="middle">Grace</text><text x="88" y="58" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">front</text><text x="204" y="58" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">back</text><line x1="62" y1="82" x2="22" y2="82" stroke="var(--c-accent)" stroke-width="2"/><polyline points="29.0,78.2 22,82 29.0,85.8" fill="none" stroke="var(--c-accent)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="20" y="116" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="700">poll: next reader</text><line x1="268" y1="82" x2="236" y2="82" stroke="var(--c-muted)" stroke-width="1.8"/><polyline points="243.0,78.2 236,82 243.0,85.8" fill="none" stroke="var(--c-muted)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><text x="258" y="116" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">offer: join</text><text x="258" y="129" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">at the back</text><text x="16" y="160" font-family="Inter, sans-serif" font-size="11" fill="var(--c-ink)" font-weight="600">First in, first out</text><rect x="330" y="54" width="110" height="26" rx="5" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="385" y="71" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Ulysses</text><text x="448" y="71" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)">returned last</text><rect x="330" y="84" width="110" height="26" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="385" y="101" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" text-anchor="middle">Dune</text><rect x="330" y="114" width="110" height="26" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="385" y="131" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" text-anchor="middle">Emma</text><text x="448" y="131" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)">returned first</text><line x1="322" y1="146" x2="448" y2="146" stroke="var(--c-muted)" stroke-width="2"/><line x1="358" y1="32" x2="358" y2="50" stroke="var(--c-muted)" stroke-width="1.8"/><polyline points="354.2,43.0 358,50 361.8,43.0" fill="none" stroke="var(--c-muted)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><text x="352" y="40" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="end">push</text><line x1="412" y1="50" x2="412" y2="32" stroke="var(--c-accent)" stroke-width="2"/><polyline points="415.8,39.0 412,32 408.2,39.0" fill="none" stroke="var(--c-accent)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="418" y="40" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="700">pop: shelve next</text><text x="300" y="160" font-family="Inter, sans-serif" font-size="11" fill="var(--c-ink)" font-weight="600">Last in, first out</text><text x="16" y="196" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">A queue serves whoever waited longest. A stack serves whatever came last.</text></svg>

The reservation list is a **queue**: new names join at the back, and the next reader is taken from the front. First in, first out. The returns cart is a **stack**: books go on the top and come off the top. Last in, first out.

The same two shapes appear wherever things wait:

- **Queues:** a printer printing jobs in the order they were sent, a support line answering calls in order, messages waiting to be processed.
- **Stacks:** the back button of a browser, undo in an editor, and the stack trace from week 9, where the newest call is on top and `main` at the bottom.
- **Sorted:** a leaderboard, an exam timetable, a dictionary.

## Naming it

!!! abstract "Definitions"

    **Iteration order.** The order in which a collection hands back its contents when you loop over it. A `List` keeps the order you added in. For maps and sets, the class decides.

    **`LinkedHashMap` and `LinkedHashSet`.** A `HashMap` or `HashSet` that also remembers the order of insertion, and loops over its contents in that order.

    **`TreeMap` and `TreeSet`.** A map or set that keeps its keys sorted, using their `compareTo`, or a `Comparator` given to the constructor. Keys that compare as 0 count as the same key.

    **Queue.** A collection that hands out its elements first in, first out. `offer` adds at the back, `poll` removes from the front, and `peek` looks at the front without removing it.

    **Stack.** A collection that hands out its elements last in, first out. `push` adds on top, `pop` removes from the top, and `peek` looks at the top.

    **`Deque` and `ArrayDeque`.** A *double-ended queue*, which can add and remove at both ends. `ArrayDeque` is the class to use for both a queue and a stack.

## In our bank

### Customers in the order they joined

Last session the bank's customers moved into a map. Here is the line again:

```java
    private final Map<String, Customer> customers = new LinkedHashMap<>();
```

*Customers and accounts > List customers* has printed Ada, Alan and Grace in that order since week 4. With a plain `HashMap`, the order would be whatever the hash codes give. `LinkedHashMap` keeps it, and the customers still come out in the order they joined.

The accounts made the other choice:

```java
    // In no particular order: a HashMap keeps none. The caller sorts.
    public List<Account> getAllAccounts() {
        return new ArrayList<>(accountsByNumber.values());
    }
```

`values()` gives the accounts in the map's order, which is none. The method copies them into a new `ArrayList`, and the two reports that need an order sort that list: by `Account.compareTo`, smallest balance first, or by the `ByAccountNumber` comparator. Both have been in the bank since week 8.

### Totals, sorted

*Reports > Totals by account type* adds up the money in each kind of account. It is the counting pattern from last session, with sums instead of counts, in a `TreeMap`:

```java
    public Map<AccountType, Double> totalsByType() {
        Map<AccountType, Double> totals = new TreeMap<>();
        for (Account account : accountsByNumber.values()) {
            AccountType type = account.getType();
            totals.put(type, totals.getOrDefault(type, 0.0)
                    + account.getBalance());
        }
        return totals;
    }
```

The keys are `AccountType` constants. Every enum is `Comparable`, and its order is the order the constants are declared in. So the report always lists current accounts, then savings, then term deposits, however the accounts were opened.

To print a map, the console loops over its **entries**. Each entry is one key and its value:

```java
    private void totalsByType() {
        Map<AccountType, Double> totals = bank.totalsByType();
        for (Map.Entry<AccountType, Double> entry : totals.entrySet()) {
            System.out.printf("%-16s %10.2f EUR%n",
                    entry.getKey().getLabel(), entry.getValue());
        }
    }
```

From the three sample customers, after the transfers in the next two sections:

```text
Current account     2900.00 EUR
Savings account     3200.00 EUR
Term deposit        5100.00 EUR
```

The counts by reason in the import report are kept the same way, in a `TreeMap<String, Integer>`, so they print in alphabetical order.

### Scheduled transfers: a queue

*Money > Schedule a transfer* does not move money. It puts a transfer in a queue, to run later:

```java
    private final Queue<Transaction> scheduled = new ArrayDeque<>();
```

```java
    public Transaction schedule(String fromNumber, String toNumber,
                                double amount, LocalDate date)
            throws AccountNotFoundException {
        requireAccount(fromNumber);
        requireAccount(toNumber);
        Transaction transaction =
                Transaction.transfer(nextId(), date, fromNumber, toNumber,
                        amount);
        scheduled.offer(transaction);
        return transaction;
    }
```

Both accounts must exist when the transfer is scheduled, so a typing mistake is reported at once. `offer` adds the transfer at the back of the queue.

*Run scheduled transfers* takes them from the front, one by one, until the queue is empty:

```java
    public Map<Transaction, String> runScheduled() {
        Map<Transaction, String> refused = new LinkedHashMap<>();
        while (!scheduled.isEmpty()) {
            Transaction transaction = scheduled.poll();
            try {
                apply(transaction);
            } catch (BankException e) {
                refused.put(transaction, e.getMessage());
            }
        }
        return refused;
    }
```

The method returns the transfers the bank refused, each with its reason. That is a map from `Transaction` to `String`, and it works because `Transaction` keeps the hash code contract from last session. A `LinkedHashMap` keeps them in the order they ran.

Ada's current account holds 500 EUR. Schedule two transfers out of it, 400 EUR and then 200 EUR, and run them:

<svg viewBox="0 0 520 206" role="img" xmlns="http://www.w3.org/2000/svg"><title>Two scheduled transfers out of one account</title><desc>The queue holds TX-1001, 400 EUR from AC-1001 to AC-1003, at the front, and TX-1002, 200 EUR from AC-1001 to AC-1005, behind it. AC-1001 holds 500 EUR. TX-1001 runs first and is applied, leaving 100 EUR. TX-1002 runs next and is refused, so the balance stays at 100 EUR.</desc><text x="16" y="20" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" font-weight="600">the queue, front first</text><rect x="16" y="28" width="170" height="46" rx="7" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="28" y="46" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" font-weight="700">TX-1001</text><text x="174" y="46" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" font-weight="700" text-anchor="end">400.00</text><text x="28" y="64" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">AC-1001 -&gt; AC-1003</text><rect x="198" y="28" width="170" height="46" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="210" y="46" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" font-weight="700">TX-1002</text><text x="356" y="46" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" font-weight="700" text-anchor="end">200.00</text><text x="210" y="64" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">AC-1001 -&gt; AC-1005</text><text x="380" y="46" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">poll takes</text><text x="380" y="61" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">from the front</text><text x="16" y="108" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-muted)" font-weight="700">AC-1001</text><rect x="16" y="116" width="128" height="34" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="80" y="138" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" font-weight="700" text-anchor="middle">500.00 EUR</text><text x="80" y="166" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">before</text><rect x="196" y="116" width="128" height="34" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="260" y="138" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" font-weight="700" text-anchor="middle">100.00 EUR</text><text x="260" y="166" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">after TX-1001</text><rect x="376" y="116" width="128" height="34" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="440" y="138" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" font-weight="700" text-anchor="middle">100.00 EUR</text><text x="440" y="166" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">after TX-1002</text><line x1="144" y1="133" x2="192" y2="133" stroke="var(--c-accent)" stroke-width="2"/><polyline points="185.0,136.8 192,133 185.0,129.2" fill="none" stroke="var(--c-accent)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polyline points="162,122 166,126 174,117" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><text x="168" y="104" font-family="Inter, sans-serif" font-size="10" fill="var(--c-accent)" font-weight="700" text-anchor="middle">applied</text><line x1="324" y1="133" x2="372" y2="133" stroke="var(--c-muted)" stroke-width="1.8" stroke-dasharray="4 3"/><polyline points="365.0,136.8 372,133 365.0,129.2" fill="none" stroke="var(--c-muted)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><line x1="343" y1="117" x2="353" y2="127" stroke="var(--c-muted)" stroke-width="2"/><line x1="343" y1="127" x2="353" y2="117" stroke="var(--c-muted)" stroke-width="2"/><text x="348" y="104" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)" font-weight="700" text-anchor="middle">refused</text><text x="16" y="196" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">The first in line gets the money. The second no longer fits.</text></svg>

```text
Running, first in, first out:
  TX-1001   2026-12-23  Transfer    AC-1001 -> AC-1003     400.00 EUR
  TX-1002   2026-12-23  Transfer    AC-1001 -> AC-1005     200.00 EUR
1 ran, 1 refused.
  TX-1002: Current account AC-1001 holds 100.00 EUR, and this needs 200.00 EUR.
```

The two transfers do not both fit, and the queue decides which one gets the money: the one scheduled first, like Ada and Knuth's book. Schedule them the other way round, and the 400 EUR transfer is the one refused.

### Undo: a stack

Every transaction `apply` makes is pushed onto a second `ArrayDeque`, used as a stack:

```java
    private final Deque<Transaction> undoStack = new ArrayDeque<>();
```

You saw the line in `apply` last session: `undoStack.push(transaction)`. *Money > Undo the last transaction* takes back the newest one:

```java
    public Transaction undoLast(LocalDate date) throws BankException {
        Transaction last = undoStack.peek();
        if (last == null) {
            throw new TransactionRefusedException(
                    "There is nothing to undo.");
        }
        Transaction reversal = last.reversed(nextId(), date);
        move(reversal);
        undoStack.pop();
        record(reversal);
        return reversal;
    }
```

`peek` looks at the top without taking it, and returns `null` when the stack is empty. The money goes back through a new transaction, the reversal, which obeys every rule of the bank. Only after `move` has succeeded does `pop` take the transaction off the stack. If the bank refuses the reversal, the exception leaves the method before `pop`, and the transaction stays on top.

Can an undo be refused? Transfer 100 EUR from Alan's current account into his term deposit, then undo it. The reversal is a transfer *out of* the term deposit:

```text
Sent 100.00 EUR (TX-1003).
Term deposit AC-1004 refused: a term deposit is locked until the end of its term.
```

A bank cannot pretend money never moved. It can only move it back, and moving it back must follow the same rules.

The reversal is recorded in the history, but it is not pushed. Otherwise the next undo would take back the undo, and pressing undo twice would leave everything as it was.

## Common mistakes

!!! mistake "A `compareTo` that returns 0 for different things"

    `Account.compareTo` sorts by balance, and then by number:

    ```java
        @Override
        public int compareTo(Account other) {
            int byBalance = Double.compare(balance, other.balance);
            if (byBalance != 0) {
                return byBalance;
            }
            return accountNumber.compareTo(other.accountNumber);
        }
    ```

    Delete the last part, so that it compares balances only, and put the accounts in a `TreeSet`. Two different accounts that hold the same amount now compare as 0, and the `TreeSet` keeps the one added first: the other account disappears from the set without an error. A sorted collection uses `compareTo` in place of `equals`, so `compareTo` must return 0 only for the same thing.

!!! mistake "Taking from an empty queue or stack"

    `poll` and `peek` return `null` when there is nothing there. `pop` and `remove` throw a `NoSuchElementException`. Decide which you want, and check first, as `undoLast` does with `peek`, or as `runScheduled` does with `isEmpty`.

## The bigger picture

Queues hold real systems together. A shop's website does not send every email the moment you order. It puts the job in a queue, and another program takes the jobs out in order and sends them. When too many orders arrive at once, the queue gets longer, and nothing is lost.

Not every queue is first come, first served. A hospital's emergency room treats the most serious case first, whoever arrived earlier. Java has a `PriorityQueue` for this: `poll` always returns the smallest element according to `compareTo`, the same method a `TreeMap` uses.

Every running Java program has a stack of its own, the call stack. Each method call is pushed on top and popped when the method returns. When an exception travels up through the calls, as in week 9, each method it leaves is popped off this stack. The stack trace is a picture of the stack at the moment of the throw, newest call first.

`TreeMap` can do more than keep keys in order. Because the keys are sorted, it can answer questions a `HashMap` cannot, such as *the first key after this one* (`higherKey`) or *all the keys between these two* (`subMap`). That is how a calendar finds the next appointment.

??? note "Why not `java.util.Stack`?"

    Java has a class called `Stack`. It dates from Java 1.0, before the collection interfaces existed. It extends `Vector`, an old list class, so a `Stack` also lets you insert or remove anywhere in the middle, which a stack should never allow. Java's own documentation recommends `ArrayDeque` instead, used through the `Deque` interface.

## Summary

- A `HashMap` or `HashSet` gives its contents back in no promised order. `LinkedHashMap` and `LinkedHashSet` keep the order of insertion. `TreeMap` and `TreeSet` keep their keys sorted.
- A sorted collection compares with `compareTo` or a `Comparator`, and treats two keys that compare as 0 as the same key.
- A queue hands things out first in, first out. A stack hands them out last in, first out. `ArrayDeque` does both.
- Choose a collection by what you will ask it: *where is this one?* (a map), *is this one here?* (a set), *in what order?* (a list, or a linked or sorted map), *which one next?* (a queue or a stack).

**Key terms:** iteration order, `LinkedHashMap`, `TreeMap`, `TreeSet`, queue, stack, `Deque`, `ArrayDeque`.

## Practice

**Quick checks.**

1.  You put `C-1003`, `C-1001` and `C-1002`, in that order, into a `TreeMap`, and then into a `LinkedHashMap`. In which order does each print them?
2.  A queue receives `offer(A)`, `offer(B)`, `offer(C)`, then `poll()` twice. What is left? A stack receives `push(A)`, `push(B)`, `push(C)`, then `pop()` twice. What is left?
3.  `undoLast` calls `peek` first and `pop` only after `move`. What would go wrong if it called `pop` first?
4.  Why is the reversal not pushed onto the undo stack?

??? success "Answers"

    1.  The `TreeMap` prints `C-1001`, `C-1002`, `C-1003`: sorted. The `LinkedHashMap` prints `C-1003`, `C-1001`, `C-1002`: the order they were put in.
    2.  The queue holds `C`: `A` and `B` left from the front. The stack holds `A`: `C` and `B` left from the top.
    3.  If the bank refused the reversal, the transaction would already be off the stack. It would be lost from the undo list although its money never moved back.
    4.  The next undo would take back the undo. Pressing undo twice would put everything back where it was, instead of undoing the transaction before.

!!! verify "Coding exercise"

    The bank wants to see how much money arrived on each day of December.

    1.  Add `Map<LocalDate, Double> depositsByDay()` to `Bank`. It goes through the history and adds up the amount of every deposit, by its date. Use a `TreeMap`.
    2.  Add *Deposits by day* to the *Reports* menu. Print one line per day: the date, then the total.
    3.  Import `transactions.csv` on a fresh bank and run the report. Are the days in order? Why? `LocalDate` is a class from Java, not one of yours.
    4.  Change the `TreeMap` to a `HashMap` and run it again. What changed, and what did not?

**Think about it.**

1.  The scheduled transfers and the undo stack are not saved. After a restart, nothing is scheduled and nothing can be undone. Should scheduled transfers survive a restart? If so, how would you save the queue so that the order comes back the same?

    ??? success "Hint"

        Look at how `bank.csv` keeps the history in order. Then decide whether a scheduled transfer is a `TX` line, or needs a kind of line of its own, and where in the file it has to go.

2.  In the seminar, a full course gets a waiting list. Is that a queue or a stack? When a place opens and the first student on the list can no longer take it, what should happen to that student, and to the place?

    ??? success "Hint"

        Think of the reservations for Knuth's book. Then think of what the library does when the reader at the front of the list has already left the city.

## Next

The bank finds accounts by number, refuses a payment it has already made, and keeps things in the order each one needs. In the seminar, the university gets the same collections.

<div class="page-nav" markdown>
[Seminar 10. The right collection](seminar-10.md){ .page-nav__next }
</div>
