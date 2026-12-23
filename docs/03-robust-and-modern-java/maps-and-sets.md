# Maps and Sets

*Finding a thing by its key*

<p class="meta"><span class="badge">50 minutes</span><span class="badge">Week 10, session 1</span><span class="badge badge--accent">Needs: Object Equality</span><a class="badge badge--link" href="https://github.com/evisp/java-oop-lectures/tree/main/week-10-maps-and-sets">Lecture code</a></p>

**What you will learn**

- How a map finds a value by its key in one step, and when a list is the wrong choice
- How a set keeps only one of each thing, and why both depend on `equals` and `hashCode`
- How to keep a second way of finding your data, an index, in step with the data itself

## The problem

A city library has forty thousand books. A reader asks for *The Art of Computer Programming*, by Donald Knuth.

If the books stood on the shelves in the order they arrived, the librarian would have to walk along the shelves and look at every spine until the right one turned up. On a good day that is a few hundred books. On a bad day it is all forty thousand. Every reader who asks for a book costs a walk.

The library has a second problem at the desk. Grace Hopper may borrow up to five books, and the desk keeps a list of what she has. When she brings a book to the desk, the librarian has to make sure the same copy is not on her list already. That means reading the whole list again, every time.

Both problems have the same shape. You know exactly what you are looking for, and you still have to look at everything to find it.

How can a library go straight to the one book a reader names, and know at once whether a book is already on a list?

## Building the idea

### A catalogue instead of a walk

Libraries solved this long before computers. They keep a catalogue: for every book, a card that says where it stands.

<svg viewBox="0 0 520 214" role="img" xmlns="http://www.w3.org/2000/svg"><title>Searching the shelves, or asking the catalogue</title><desc>On the left, a row of book spines numbered 1 to 8 and a ninth marked with a question mark: walking the shelves takes one look per book, up to forty thousand looks. On the right, the catalogue: the key, the ISBN 978-0201896831, leads straight to the value, shelf 512, in one look however many books there are.</desc><text x="16" y="22" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Walk the shelves</text><text x="286" y="22" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Ask the catalogue</text><rect x="16" y="42" width="19" height="70" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="25.5" y="128" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">1</text><rect x="41" y="49" width="19" height="63" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="50.5" y="128" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">2</text><rect x="66" y="56" width="19" height="56" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="75.5" y="128" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">3</text><rect x="91" y="45" width="19" height="67" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="100.5" y="128" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">4</text><rect x="116" y="52" width="19" height="60" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="125.5" y="128" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">5</text><rect x="141" y="59" width="19" height="53" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="150.5" y="128" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">6</text><rect x="166" y="48" width="19" height="64" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="175.5" y="128" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">7</text><rect x="191" y="55" width="19" height="57" rx="3" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="200.5" y="128" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">8</text><rect x="216" y="44" width="19" height="68" rx="3" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="225.5" y="128" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-accent)" font-weight="700" text-anchor="middle">?</text><line x1="16" y1="113" x2="240" y2="113" stroke="var(--c-muted)" stroke-width="1.5"/><text x="16" y="152" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)">one look per book,</text><text x="16" y="168" font-family="Inter, sans-serif" font-size="11" fill="var(--c-accent)" font-weight="700">up to 40,000 looks</text><text x="286" y="46" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">key: the ISBN</text><rect x="286" y="52" width="128" height="30" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="350" y="71" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">978-0201896831</text><line x1="414" y1="67" x2="438" y2="67" stroke="var(--c-accent)" stroke-width="2"/><polyline points="431.0,70.8 438,67 431.0,63.2" fill="none" stroke="var(--c-accent)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="440" y="46" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">value</text><rect x="440" y="52" width="64" height="30" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="472" y="71" font-family="Inter, sans-serif" font-size="11" fill="var(--c-accent)" font-weight="700" text-anchor="middle">Shelf 512</text><text x="286" y="152" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)">one look,</text><text x="286" y="168" font-family="Inter, sans-serif" font-size="11" fill="var(--c-accent)" font-weight="700">however many books</text><text x="16" y="204" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">Forty books or forty thousand: the catalogue needs one look.</text></svg>

The reader gives the ISBN, the number printed on every book. The catalogue answers with the shelf. The number of books in the library no longer matters: one book or forty thousand, it is one look.

The catalogue does not hold the books. It holds pairs: a **key**, the ISBN, and a **value**, the shelf. Two rules make it work:

- **Each key appears once.** An ISBN names exactly one book, so there is one card for it. If a book moves, its card is replaced, and the old shelf is forgotten.
- **Values may repeat.** Many books stand on shelf 512.

### How the catalogue finds the card

A catalogue with forty thousand cards in one box would be no better than the shelves. So the cards are kept in ten drawers, numbered 0 to 9, and each card goes into the drawer given by the **last digit** of its ISBN.

<svg viewBox="0 0 520 218" role="img" xmlns="http://www.w3.org/2000/svg"><title>A hash code chooses the drawer, equals finds the card</title><desc>The key, the ISBN 978-0201896831, ends in 1, so the card is in drawer 1 of ten drawers numbered 0 to 9. Inside drawer 1 are three cards whose ISBNs all end in 1. Comparing them one by one, two are not equal and one is equal: found. The hash code picks the drawer, and equals finds the card.</desc><text x="16" y="24" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">key</text><rect x="16" y="30" width="140" height="30" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="41" y="49" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700">978-020189683</text><text x="123.16" y="49" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-accent)" font-weight="700">1</text><text x="16" y="82" font-family="Inter, sans-serif" font-size="11" fill="var(--c-accent)" font-weight="700">last digit 1:</text><text x="16" y="97" font-family="Inter, sans-serif" font-size="11" fill="var(--c-accent)" font-weight="700">open drawer 1</text><text x="16" y="118" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">hashCode picks</text><text x="16" y="131" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">the drawer</text><text x="186" y="24" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">ten drawers</text><rect x="186" y="30" width="28" height="30" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="200.0" y="49" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">0</text><rect x="217" y="30" width="28" height="30" rx="4" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="231.0" y="49" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-accent)" font-weight="700" text-anchor="middle">1</text><rect x="248" y="30" width="28" height="30" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="262.0" y="49" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">2</text><rect x="279" y="30" width="28" height="30" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="293.0" y="49" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">3</text><rect x="310" y="30" width="28" height="30" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="324.0" y="49" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">4</text><rect x="341" y="30" width="28" height="30" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="355.0" y="49" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">5</text><rect x="372" y="30" width="28" height="30" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="386.0" y="49" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">6</text><rect x="403" y="30" width="28" height="30" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="417.0" y="49" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">7</text><rect x="434" y="30" width="28" height="30" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="448.0" y="49" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">8</text><rect x="465" y="30" width="28" height="30" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="479.0" y="49" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">9</text><line x1="156" y1="45" x2="182" y2="45" stroke="var(--c-accent)" stroke-width="2"/><polyline points="175.0,48.8 182,45 175.0,41.2" fill="none" stroke="var(--c-accent)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><line x1="231.0" y1="60" x2="231.0" y2="76" stroke="var(--c-accent)" stroke-width="1.5"/><rect x="186" y="76" width="318" height="104" rx="8" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="200" y="96" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">inside drawer 1</text><rect x="200" y="104" width="150" height="20" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="275" y="118" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-ink)" text-anchor="middle">978-0134685991</text><line x1="363" y1="109" x2="373" y2="119" stroke="var(--c-muted)" stroke-width="2"/><line x1="363" y1="119" x2="373" y2="109" stroke="var(--c-muted)" stroke-width="2"/><text x="380" y="118" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">not equal</text><rect x="200" y="128" width="150" height="20" rx="4" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="275" y="142" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-ink)" font-weight="700" text-anchor="middle">978-0201896831</text><polyline points="362,138 366,142 374,133" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><text x="380" y="142" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="700">equal: found</text><rect x="200" y="152" width="150" height="20" rx="4" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="275" y="166" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-ink)" text-anchor="middle">978-0596009201</text><line x1="363" y1="157" x2="373" y2="167" stroke="var(--c-muted)" stroke-width="2"/><line x1="363" y1="167" x2="373" y2="157" stroke="var(--c-muted)" stroke-width="2"/><text x="380" y="166" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">not equal</text><text x="16" y="160" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">equals finds</text><text x="16" y="173" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">the card</text><text x="16" y="208" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">The other nine drawers are never opened.</text></svg>

To find Knuth's book, you take its ISBN, `978-0201896831`, and look at the last digit: 1. You open drawer 1 and compare the ISBN with the few cards inside. You never open the other nine.

Two things must be true for this to work:

- **The same ISBN must always lead to the same drawer.** If the rule gave a different drawer on Tuesday, the card filed on Monday would never be found.
- **Different ISBNs may share a drawer.** That is why you still compare inside the drawer, card by card, to find the one that is really equal.

You have seen these two steps before. In week 5, `hashCode` gave every object a number, and `equals` decided whether two objects were the same thing. The number chooses the drawer, and `equals` finds the card inside. That is why week 5 insisted that two equal objects must return the same `hashCode`: otherwise they are filed in different drawers, and the second one is never found.

### A list that refuses duplicates

Now the desk. Grace's borrowed books do not need values at all. The desk only needs to know which books she has, each one once.

<svg viewBox="0 0 520 188" role="img" xmlns="http://www.w3.org/2000/svg"><title>A set of borrowed books</title><desc>Grace Hopper has three books: Dune, Emma and Ulysses. Adding Emma again returns false: it is already there, and nothing changes. Adding Beloved returns true: it is new, so it is added.</desc><rect x="16" y="16" width="196" height="132" rx="8" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="2"/><text x="30" y="38" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Grace Hopper has</text><rect x="30" y="50" width="168" height="24" rx="5" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="42" y="66" font-family="Source Serif 4, Georgia, serif" font-size="12" fill="var(--c-ink)">Dune</text><rect x="30" y="80" width="168" height="24" rx="5" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="42" y="96" font-family="Source Serif 4, Georgia, serif" font-size="12" fill="var(--c-ink)">Emma</text><rect x="30" y="110" width="168" height="24" rx="5" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="42" y="126" font-family="Source Serif 4, Georgia, serif" font-size="12" fill="var(--c-ink)">Ulysses</text><rect x="252" y="26" width="120" height="30" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="312" y="45" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">add(Emma)</text><line x1="372" y1="41" x2="396" y2="41" stroke="var(--c-muted)" stroke-width="1.8"/><polyline points="389.0,44.8 396,41 389.0,37.2" fill="none" stroke="var(--c-muted)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><text x="402" y="40" font-family="JetBrains Mono, monospace" font-size="12" fill="var(--c-muted)" font-weight="700">false</text><text x="402" y="55" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)">already there: no change</text><line x1="252" y1="41" x2="216" y2="76" stroke="var(--c-muted)" stroke-width="1.3" stroke-dasharray="4 3"/><polyline points="218.4,68.4 216,76 223.7,73.9" fill="none" stroke="var(--c-muted)" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/><rect x="252" y="88" width="120" height="30" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="312" y="107" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">add(Beloved)</text><line x1="372" y1="103" x2="396" y2="103" stroke="var(--c-accent)" stroke-width="1.8"/><polyline points="389.0,106.8 396,103 389.0,99.2" fill="none" stroke="var(--c-accent)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><text x="402" y="102" font-family="JetBrains Mono, monospace" font-size="12" fill="var(--c-accent)" font-weight="700">true</text><text x="402" y="117" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)">new, so it is added</text><line x1="252" y1="103" x2="216" y2="82" stroke="var(--c-accent)" stroke-width="1.3"/><polyline points="224.0,82.2 216,82 220.1,88.9" fill="none" stroke="var(--c-accent)" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/><text x="16" y="178" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">A set holds each book once, and add says whether anything changed.</text></svg>

Keep only the keys of a catalogue, and you have exactly that: a collection where every item appears once, and asking *is this one here?* takes one look. Adding a book she already has does nothing, and the desk is told so.

The same shapes turn up everywhere:

- **A phone's contacts** find a number by a name: a key and a value.
- **A cloakroom** gives you ticket 47 and finds your coat by it: a key and a value.
- **A conference entrance** keeps the names of everyone who has already checked in, each once: only keys.

## Naming it

!!! abstract "Definitions"

    **Map.** A collection of key-value pairs. Each key appears at most once, and the map finds the value for a key without looking at the other entries. In Java, `Map<K, V>` is an interface. `put(key, value)` adds or replaces an entry, and `get(key)` returns the value, or `null` if the key is not there.

    **`HashMap`.** The usual `Map`. It uses the key's `hashCode` to choose a bucket, like the drawer, and the key's `equals` to find the entry inside the bucket. It keeps no particular order.

    **Set.** A collection in which every element appears at most once. `add` returns `true` if the element was new, and `false` if an equal element was already there. `contains` answers in one step.

    **`HashSet`.** The usual `Set`, built the same way as `HashMap`, with keys and no values.

    **Hash code contract.** Two objects that are `equal` must return the same `hashCode`. Two objects with the same `hashCode` may still be different. Every class used as a key in a `HashMap` or an element of a `HashSet` must keep this contract.

    **Index.** A second way of finding data that is already stored somewhere else, usually a map from a key to the object. It makes finding fast, and it has to be kept up to date whenever the data changes.

## In our bank

### Searching every customer

In week 9, the bank found an account like a librarian walking the shelves:

```java
    public Account findAccount(String accountNumber) {
        for (Customer customer : customers) {
            Account account = customer.findAccount(accountNumber);
            if (account != null) {
                return account;
            }
        }
        return null;
    }
```

The bank asked every customer, and each customer searched its own list. With three customers that is fast enough. A real bank has a million customers, and `findAccount` runs for every transfer, every deposit and every line of an imported file.

### A map from number to account

The bank now keeps two maps:

```java
    private final Map<String, Customer> customers = new LinkedHashMap<>();
    private final Map<String, Account> accountsByNumber = new HashMap<>();
```

The declared type is the interface, `Map`, as with `List` in week 4. The key comes first in the angle brackets, then the value. `LinkedHashMap` is a `HashMap` that also remembers the order of `put`; the next lecture explains why the customers need that.

Finding an account is now one `get`:

```java
    public Account findAccount(String accountNumber) {
        return accountsByNumber.get(accountNumber);
    }
```

`get` returns `null` for a number that is not in the map, exactly as the loop did. So `requireAccount`, from week 9, still turns that `null` into an `AccountNotFoundException`, and everything that called it keeps working unchanged.

`String` already keeps the hash code contract: two strings with the same characters are `equal` and give the same `hashCode`. That makes the account number a good key.

### One key, one value

What happens if you `put` a key that is already in the map? The old value is replaced, without a word. For the catalogue that is right: the book moved. For the bank's saved file it would be a disaster: a file that names customer `C-1001` twice would quietly keep only the second one. So `restoreCustomer` asks first:

```java
    public Customer restoreCustomer(String customerId, String customerName) {
        if (customers.containsKey(customerId)) {
            throw new IllegalArgumentException(
                    "customer " + customerId + " appears twice");
        }
        Customer customer = new Customer(customerId, customerName);
        customers.put(customerId, customer);
        return customer;
    }
```

`containsKey` is the map's version of *is there a card for this?*, and like `get` it takes one look.

### Keeping the index in step

Each customer still keeps a `List<Account>`. So the bank now has two ways to reach every account: through its owner, and through the index.

<svg viewBox="0 0 520 254" role="img" xmlns="http://www.w3.org/2000/svg"><title>The customers&#x27; lists and the bank&#x27;s index point at the same accounts</title><desc>On the left, three customers: C-1001 Ada owns AC-1001 and AC-1002, C-1002 Alan owns AC-1003 and AC-1004, C-1003 Grace owns AC-1005. In the middle, the five account objects. On the right, the bank&#x27;s index, a Map from String to Account, whose five keys AC-1001 to AC-1005 point at the same five account objects.</desc><text x="16" y="22" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" font-weight="600">each owner&#x27;s list</text><text x="262" y="22" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" font-weight="600" text-anchor="middle">the accounts</text><text x="504" y="22" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="700" text-anchor="end">the index</text><rect x="16" y="32" width="118" height="64" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="28" y="49" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700">C-1001</text><text x="84" y="49" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-muted)">Ada</text><line x1="134" y1="46" x2="196" y2="46" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="189.0,49.8 196,46 189.0,42.2" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><line x1="134" y1="82" x2="196" y2="82" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="189.0,85.8 196,82 189.0,78.2" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="16" y="104" width="118" height="64" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="28" y="121" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700">C-1002</text><text x="84" y="121" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-muted)">Alan</text><line x1="134" y1="118" x2="196" y2="118" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="189.0,121.8 196,118 189.0,114.2" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><line x1="134" y1="154" x2="196" y2="154" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="189.0,157.8 196,154 189.0,150.2" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="16" y="176" width="118" height="28" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="28" y="193" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700">C-1003</text><text x="84" y="193" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-muted)">Grace</text><line x1="134" y1="190" x2="196" y2="190" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="189.0,193.8 196,190 189.0,186.2" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="200" y="32" width="124" height="28" rx="6" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.5"/><text x="212" y="50" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700">AC-1001</text><text x="316" y="50" font-family="Inter, sans-serif" font-size="9" fill="var(--c-muted)" text-anchor="end">Current</text><line x1="390" y1="46" x2="328" y2="46" stroke="var(--c-accent)" stroke-width="1.5"/><polyline points="335.0,42.2 328,46 335.0,49.8" fill="none" stroke="var(--c-accent)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="390" y="32" width="114" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="404" y="50" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-accent)" font-weight="700">&quot;AC-1001&quot;</text><rect x="200" y="68" width="124" height="28" rx="6" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.5"/><text x="212" y="86" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700">AC-1002</text><text x="316" y="86" font-family="Inter, sans-serif" font-size="9" fill="var(--c-muted)" text-anchor="end">Savings</text><line x1="390" y1="82" x2="328" y2="82" stroke="var(--c-accent)" stroke-width="1.5"/><polyline points="335.0,78.2 328,82 335.0,85.8" fill="none" stroke="var(--c-accent)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="390" y="68" width="114" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="404" y="86" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-accent)" font-weight="700">&quot;AC-1002&quot;</text><rect x="200" y="104" width="124" height="28" rx="6" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.5"/><text x="212" y="122" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700">AC-1003</text><text x="316" y="122" font-family="Inter, sans-serif" font-size="9" fill="var(--c-muted)" text-anchor="end">Current</text><line x1="390" y1="118" x2="328" y2="118" stroke="var(--c-accent)" stroke-width="1.5"/><polyline points="335.0,114.2 328,118 335.0,121.8" fill="none" stroke="var(--c-accent)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="390" y="104" width="114" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="404" y="122" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-accent)" font-weight="700">&quot;AC-1003&quot;</text><rect x="200" y="140" width="124" height="28" rx="6" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.5"/><text x="212" y="158" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700">AC-1004</text><text x="316" y="158" font-family="Inter, sans-serif" font-size="9" fill="var(--c-muted)" text-anchor="end">Term deposit</text><line x1="390" y1="154" x2="328" y2="154" stroke="var(--c-accent)" stroke-width="1.5"/><polyline points="335.0,150.2 328,154 335.0,157.8" fill="none" stroke="var(--c-accent)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="390" y="140" width="114" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="404" y="158" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-accent)" font-weight="700">&quot;AC-1004&quot;</text><rect x="200" y="176" width="124" height="28" rx="6" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.5"/><text x="212" y="194" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700">AC-1005</text><text x="316" y="194" font-family="Inter, sans-serif" font-size="9" fill="var(--c-muted)" text-anchor="end">Savings</text><line x1="390" y1="190" x2="328" y2="190" stroke="var(--c-accent)" stroke-width="1.5"/><polyline points="335.0,186.2 328,190 335.0,193.8" fill="none" stroke="var(--c-accent)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="390" y="176" width="114" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="404" y="194" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-accent)" font-weight="700">&quot;AC-1005&quot;</text><text x="447" y="214" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">Map&lt;String, Account&gt;</text><text x="16" y="244" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">Two ways in, and one object for each account.</text></svg>

The index holds references, as every collection does since week 2. There is one `Account` object for `AC-1003`, and both arrows point at it. A deposit made through the index changes the balance the customer sees.

What can go wrong is the list of *which* accounts exist. If an account is opened and only the customer's list hears about it, the index cannot find it, and every transfer to it fails with *There is no account*. So the bank is now the only place that opens and closes accounts, and it updates both in the same method:

```java
    public Account openAccount(String customerId, AccountType type,
                               double openingBalance) {
        Customer owner = requireCustomer(customerId);
        Account account = owner.openAccount(type, openingBalance);
        accountsByNumber.put(account.getAccountNumber(), account);
        return account;
    }
```

`Customer.openAccount` still makes the account. It has lost its `public`: with no access modifier, only classes in the same package can call it, and in this program the only caller is `Bank`. Closing works the same way: `Bank.closeAccount` removes the account from its owner's list and from the index together.

A customer's own accounts stay in a `List`. A customer has one to four accounts, and the bank no longer searches that list to find one. Not every list should become a map.

### Importing the same file twice

In week 9, importing `transactions.csv` twice moved every amount twice. Nothing in a line said *this payment was already made*.

Now every line starts with an id, and every movement of money is a `Transaction`, an object with an id, a date, a kind, the accounts and the amount. Its `equals` and `hashCode` use the id only, the same decision as `Account` and `Customer`.

The bank keeps the ids it has applied in a set:

```java
    private final List<Transaction> history = new ArrayList<>();
    private final Set<String> appliedIds = new HashSet<>();
```

And one method, `apply`, is now the only way money moves:

```java
    public void apply(Transaction transaction) throws BankException {
        if (appliedIds.contains(transaction.getId())) {
            throw new DuplicateTransactionException(transaction.getId());
        }
        move(transaction);
        record(transaction);
        undoStack.push(transaction);
    }
```

```java
    private void record(Transaction transaction) {
        appliedIds.add(transaction.getId());
        history.add(transaction);
    }
```

Ignore `undoStack` until the next lecture. Follow the order. The set is checked first. `move` holds the week 9 rules, and it throws if the bank refuses. Only after the money has moved is the id added to the set. A transaction the bank refused was never applied, so its id stays out.

`DuplicateTransactionException` is one more `BankException`. In `importTransactions` it gets its own `catch`, before the parent, and the report counts the line as skipped:

```java
            try {
                bank.apply(toTransaction(line));
                report.recordApplied();
            } catch (DuplicateTransactionException e) {
                report.recordSkipped();
            } catch (BankException e) {
                report.recordRefused(lineNumber, e);
            } catch (IllegalArgumentException e) {
                report.recordBroken(lineNumber, e.getMessage());
            }
```

The file also has three payments that the sender delivered twice, with the same id. The first import, from the three sample customers:

```text
280 applied, 3 skipped, 14 refused, 5 broken
  AccountNotFoundException         2
  InsufficientFundsException       8
  TransactionRefusedException      4
```

The second import, straight after it:

```text
5 applied, 283 skipped, 9 refused, 5 broken
```

Every line the first import applied is skipped: 280, plus the three copies. Why are five lines applied? The set holds the ids that were *applied*. The 14 refused lines were tried again, and by the end of December five of them fit.

### Counting with a map

The three lines under the first report count the refusals by kind. That is a map from the name of the exception to a number, filled with the most common pattern there is for maps:

```java
    public void recordRefused(int lineNumber, BankException reason) {
        refused.add("line " + lineNumber + ": " + reason.getMessage());
        String kind = reason.getClass().getSimpleName();
        refusalsByReason.put(kind, refusalsByReason.getOrDefault(kind, 0) + 1);
    }
```

`getOrDefault(kind, 0)` answers the count so far, or 0 for a kind the map has not seen yet. Add one and put it back. Without `getOrDefault`, the first refusal of each kind would need an `if` of its own.

The parameter is declared as `BankException`, but the object passed in is one of its subclasses. `getClass()` answers the object's actual class, such as `InsufficientFundsException`: the declared type and the actual type from week 7.

## Common mistakes

!!! mistake "`equals` without `hashCode`"

    Suppose `Transaction` overrode `equals` and forgot `hashCode`. Read the same line twice and put both objects in a set:

    ```java
    Set<Transaction> seen = new HashSet<>();
    seen.add(toTransaction(line));    // PAY-0041
    seen.add(toTransaction(line));    // PAY-0041 again
    System.out.println(seen.size());
    ```

    The two objects are `equal`, but each gets the `hashCode` inherited from `Object`, which differs from object to object. They are filed in different buckets, `equals` is never even asked, and the set prints `2`. With both methods it prints `1`. Override both, on the same fields, or neither.

!!! mistake "Using what `get` returned without checking it"

    ```java
    double balance = bank.findAccount(number).getBalance();
    ```

    For a number that is not in the map, `get` returns `null`, and calling `getBalance()` on `null` throws a `NullPointerException`. Check for `null`, as `BankConsole.findAccount` does, or call a method that never returns it, as `requireAccount` does.

## The bigger picture

Maps are everywhere in real software. A phone app keeps your settings as names and values. The JSON a web page receives from a server is, in Java terms, a map from field names to values. A cache is a map that remembers answers so they need not be worked out twice.

Databases have the same idea under the same name. A database index on the account number column is the bank's `accountsByNumber`: a second structure, kept beside the data, that turns a search through every row into one step. And databases pay the same price for it: every insert and every delete must update the index too.

Real payment systems use the idea of the applied ids directly. When a shop sends a payment request, it attaches a unique key. If the network fails and the shop sends the same request again, the payment provider sees a key it has already processed and does not charge the card twice.

??? note "How fast is one look?"

    A `HashMap` finds a key in about the same time with ten entries as with ten million. It grows its array of buckets as entries arrive, so each bucket stays short. That only works when the hash codes spread the keys well. A `hashCode` that returns the same number for every object is legal, because equal objects still get equal codes, but it puts every entry in one bucket, and the map becomes a list again.

??? note "`Optional`: a value that may be missing"

    `get` uses `null` to say *not found*, and the second common mistake above shows the cost. Newer Java methods return an `Optional` instead: a small box that either holds a value or is empty, and has to be opened on purpose. You will meet it with streams next week.

## Summary

- A map stores key-value pairs and finds the value for a key in one step, however many entries it holds. Use one when you find things by a name, a number or an id.
- A set stores each element once. `add` tells you whether the element was new, and `contains` answers in one step.
- `HashMap` and `HashSet` find things with `hashCode` and confirm with `equals`. A class used as a key or element must override both, on the same fields.
- An index is a second copy of the way to find things. Make one class responsible for every change, so the copies cannot disagree.

**Key terms:** map, key, value, `HashMap`, set, `HashSet`, hash code contract, index.

## Practice

**Quick checks.**

1.  `customers` holds Ada under `C-1001`. What does `customers.put("C-1001", grace)` do, and what is left of Ada in the map?
2.  `appliedIds` already holds `PAY-0041`. What does `appliedIds.add("PAY-0041")` return?
3.  Why can `requireAccount` stay exactly as it was in week 9, although `findAccount` changed completely?
4.  A customer's accounts are still in a `List`. Why did the bank not make that a map too?

??? success "Answers"

    1.  It replaces the value. Grace is now stored under `C-1001`, and Ada is no longer in the map. `put` returns the old value, Ada, in case the caller wants it.
    2.  `false`. The element was already there, and the set is unchanged.
    3.  `requireAccount` only calls `findAccount` and checks for `null`. `get` returns `null` for a missing key, exactly as the old loop did, so nothing that depends on `findAccount` notices the change.
    4.  Nobody searches it any more. The index finds accounts by number, and a customer has at most a few accounts, which are only ever listed in order.

!!! verify "Coding exercise"

    A bank can freeze an account: no money may leave it until it is unfrozen.

    1.  Add a `Set<String> frozen` to `Bank`, with `freeze(String number)` and `unfreeze(String number)`. Both throw `AccountNotFoundException` for a number the bank does not have.
    2.  In `move`, refuse any withdrawal or transfer *out of* a frozen account with a `TransactionRefusedException`: *Account AC-1003 is frozen.* Money may still arrive in it.
    3.  Save the frozen numbers in `bank.csv` as `FROZEN,AC-1003` lines, and load them back. Where in the file must they go?
    4.  Freeze `AC-1001` and import `transactions.csv` on a fresh bank. How do the counts in the report change?

**Think about it.**

1.  The second import tries the 14 refused payments again, and five go through. Should a payment the bank refused be tried again at all? Argue both sides, then say what `apply` would need to change for the other choice.

    ??? success "Hint"

        Think about who sent the payment, and what they believe happened after the first refusal. Then look at what the set would have to remember, and whether `bank.csv` would have to save it too.

2.  In the seminar, `University` keeps its students and courses in lists, and each `Person` keeps its courses in a list. Which of these should become maps, which should become sets, and which should stay lists?

    ??? success "Hint"

        For each one, ask how it is used. Is it searched by an id or a code? Must it never hold the same thing twice? Or is it only ever walked through in order?

## Next

A `HashMap` finds things fast, and keeps them in no order at all. Next session is about the order you get back: sorted, as they arrived, or whose turn is next.

<div class="page-nav" markdown>
[Ordered Collections](ordered-collections.md){ .page-nav__next }
</div>
