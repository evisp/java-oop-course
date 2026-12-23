# Exceptions

*Failing with a clear message*

<p class="meta"><span class="badge">50 minutes</span><span class="badge">Week 9, session 1</span><span class="badge badge--accent">Needs: Inheritance</span><a class="badge badge--link" href="https://github.com/evisp/java-oop-lectures/tree/main/week-09-exceptions-and-files">Lecture code</a></p>

**What you will learn**

- How a method reports a failure it cannot fix, and which code should deal with it
- The difference between problems a program expects and mistakes in the program, and how Java marks each
- How to write your own exceptions that carry the reason, and the data, with them

## The problem

You order a desk lamp from an online shop. At checkout the page says *Something went wrong.* You try again, and get the same message.

What do you do now? If your card was declined, you should try another card. If the lamp is out of stock, you should pick another one. If the shop does not deliver to your town, no card will help. If your coupon has expired, you should remove it. Four problems, four different fixes, and the page gives you the same sentence for all of them.

Somewhere inside the shop's software, one part knew exactly what happened. The card network knew the card was declined. By the time the answer reached the page you were looking at, all that was left of it was *no*.

How can a failure travel from the place that knows why to the place that can do something about it, without losing the reason on the way?

## Building the idea

### A reason instead of a no

Put the two kinds of checkout side by side.

<svg viewBox="0 0 520 220" role="img" xmlns="http://www.w3.org/2000/svg"><title>One answer for every failure, or a reason for each</title><desc>On the left, four different checkout problems, card declined, out of stock, address not served and coupon expired, all lead to the same message: something went wrong. On the right, each problem leads to its own reason and what to do about it: try another card, pick another item, change the address, remove the coupon.</desc><text x="16" y="22" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">A yes or a no</text><text x="272" y="22" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">A reason</text><rect x="16" y="40" width="118" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="75" y="58" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-ink)" text-anchor="middle">Card declined</text><line x1="134" y1="54" x2="156" y2="111" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="149.9,105.8 156,111 157.1,103.1" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="16" y="78" width="118" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="75" y="96" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-ink)" text-anchor="middle">Out of stock</text><line x1="134" y1="92" x2="156" y2="111" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="148.2,109.3 156,111 153.2,103.5" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="16" y="116" width="118" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="75" y="134" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-ink)" text-anchor="middle">Address not served</text><line x1="134" y1="130" x2="156" y2="111" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="153.2,118.5 156,111 148.2,112.7" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="16" y="154" width="118" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="75" y="172" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-ink)" text-anchor="middle">Coupon expired</text><line x1="134" y1="168" x2="156" y2="111" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="157.1,118.9 156,111 149.9,116.2" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="158" y="92" width="92" height="38" rx="6" fill="var(--c-raised)" stroke="var(--c-muted)" stroke-width="1.5"/><text x="204" y="108" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" font-weight="600" text-anchor="middle">Something</text><text x="204" y="121" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" font-weight="600" text-anchor="middle">went wrong.</text><rect x="272" y="40" width="106" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="325" y="58" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-ink)" text-anchor="middle">Card declined</text><line x1="378" y1="54" x2="392" y2="54" stroke="var(--c-accent)" stroke-width="1.5"/><polyline points="385.0,57.8 392,54 385.0,50.2" fill="none" stroke="var(--c-accent)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="394" y="40" width="112" height="28" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="450" y="58" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="600" text-anchor="middle">Try another card</text><rect x="272" y="78" width="106" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="325" y="96" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-ink)" text-anchor="middle">Out of stock</text><line x1="378" y1="92" x2="392" y2="92" stroke="var(--c-accent)" stroke-width="1.5"/><polyline points="385.0,95.8 392,92 385.0,88.2" fill="none" stroke="var(--c-accent)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="394" y="78" width="112" height="28" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="450" y="96" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="600" text-anchor="middle">Pick another item</text><rect x="272" y="116" width="106" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="325" y="134" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-ink)" text-anchor="middle">Address not served</text><line x1="378" y1="130" x2="392" y2="130" stroke="var(--c-accent)" stroke-width="1.5"/><polyline points="385.0,133.8 392,130 385.0,126.2" fill="none" stroke="var(--c-accent)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="394" y="116" width="112" height="28" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="450" y="134" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="600" text-anchor="middle">Change the address</text><rect x="272" y="154" width="106" height="28" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="325" y="172" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-ink)" text-anchor="middle">Coupon expired</text><line x1="378" y1="168" x2="392" y2="168" stroke="var(--c-accent)" stroke-width="1.5"/><polyline points="385.0,171.8 392,168 385.0,164.2" fill="none" stroke="var(--c-accent)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="394" y="154" width="112" height="28" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="450" y="172" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="600" text-anchor="middle">Remove the coupon</text><text x="16" y="210" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">With only a no, nobody knows what to fix. With a reason, the right person can.</text></svg>

On the left, every problem ends in the same box. On the right, each problem keeps its reason, and the reason tells someone what to do. The customer can try another card. The warehouse can restock. Nobody can act on *something went wrong*.

A method that answers `true` or `false` is the checkout on the left. It can say that something failed, and nothing more.

### Passing it up

The checkout page does not charge the card itself. It asks the order service, which asks the payment service, which asks the card network. Each one calls the one below and waits for the answer.

<svg viewBox="0 0 520 286" role="img" xmlns="http://www.w3.org/2000/svg"><title>An exception travelling up the calls until someone can handle it</title><desc>Four layers, each calling the one below: checkout page, order service, payment service, card network. The card network throws card declined. The payment service and the order service cannot fix it and pass it on. The checkout page catches it and asks the customer for another card.</desc><rect x="110" y="30" width="220" height="40" rx="7" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="220" y="48" font-family="Source Serif 4, Georgia, serif" font-size="12.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Checkout page</text><text x="220" y="62" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">talks to the customer</text><line x1="96" y1="52" x2="96" y2="108" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="92.2,101.0 96,108 99.8,101.0" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="110" y="90" width="220" height="40" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="220" y="108" font-family="Source Serif 4, Georgia, serif" font-size="12.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Order service</text><text x="220" y="122" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">builds the order</text><line x1="96" y1="112" x2="96" y2="168" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="92.2,161.0 96,168 99.8,161.0" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="110" y="150" width="220" height="40" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="220" y="168" font-family="Source Serif 4, Georgia, serif" font-size="12.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Payment service</text><text x="220" y="182" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">charges the card</text><line x1="96" y1="172" x2="96" y2="228" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="92.2,221.0 96,228 99.8,221.0" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="110" y="210" width="220" height="40" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="220" y="228" font-family="Source Serif 4, Georgia, serif" font-size="12.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Card network</text><text x="220" y="242" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">asks the customer&#x27;s bank</text><text x="88" y="42" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)" text-anchor="end">calls</text><line x1="346" y1="230" x2="346" y2="50" stroke="var(--c-accent)" stroke-width="2.2"/><polyline points="349.8,57.0 346,50 342.2,57.0" fill="none" stroke="var(--c-accent)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><text x="356" y="234" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="700">throws: card declined</text><text x="356" y="54" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="700">caught: asks for another card</text><text x="356" y="114" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">passes it on</text><text x="356" y="174" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">passes it on</text><text x="16" y="276" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">Each layer passes it on until it reaches one that can do something.</text></svg>

When the card network finds that the card is declined, it cannot ask the customer for another card. It does not talk to the customer. So it stops what it was doing and hands the problem back to whoever called it, with the reason attached.

The payment service cannot fix a declined card either, and neither can the order service. Each one passes the problem up. The checkout page is the first layer that talks to the customer, so it is the one that handles it: it shows the reason and asks for another card.

Two things follow from this picture:

- **Handle a problem where something can be done about it.** That is usually higher up than the place where it happened.
- **When the problem is handed up, the rest of each method is skipped.** The order service never gets to the line that sends *Your order is on its way*. Nothing half-finished is left behind.

### Two kinds of problem

Not every failure is the same kind of failure.

<svg viewBox="0 0 520 212" role="img" xmlns="http://www.w3.org/2000/svg"><title>Problems a program expects, and mistakes in the program</title><desc>Two columns. Problems you expect: the card is declined, an item is out of stock, the address is not served. Plan for them, with checked exceptions. Mistakes in the program: a quantity of minus two, a total added up wrong, an order with no address at all. Fix the code; these are unchecked exceptions.</desc><rect x="16" y="12" width="232" height="168" rx="8" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="2"/><text x="30" y="38" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Problems you expect</text><circle cx="36" cy="62" r="3" fill="var(--c-accent)"/><text x="48" y="66" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">The card is declined</text><circle cx="36" cy="88" r="3" fill="var(--c-accent)"/><text x="48" y="92" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">An item is out of stock</text><circle cx="36" cy="114" r="3" fill="var(--c-accent)"/><text x="48" y="118" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">The address is not served</text><rect x="28" y="138" width="208" height="30" rx="6" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="132" y="158" font-family="Inter, sans-serif" font-size="11" fill="var(--c-accent)" font-weight="700" text-anchor="middle">Plan for them: checked</text><rect x="272" y="12" width="232" height="168" rx="8" fill="var(--c-surface)" stroke="var(--c-muted)" stroke-width="2"/><text x="286" y="38" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Mistakes in the program</text><circle cx="292" cy="62" r="3" fill="var(--c-muted)"/><text x="304" y="66" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">A quantity of -2</text><circle cx="292" cy="88" r="3" fill="var(--c-muted)"/><text x="304" y="92" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">A total added up wrong</text><circle cx="292" cy="114" r="3" fill="var(--c-muted)"/><text x="304" y="118" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">An order with no address at all</text><rect x="284" y="138" width="208" height="30" rx="6" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1"/><text x="388" y="158" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)" font-weight="700" text-anchor="middle">Fix the code: unchecked</text><text x="16" y="202" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">The first kind is part of running a shop. The second kind should never happen.</text></svg>

A declined card is part of running a shop. It will happen every day, and the program needs a plan for it. A quantity of -2 is different. No customer can type that if the program is correct, so when it happens, the program itself is wrong. There is nothing to plan for: someone has to find the mistake and fix the code.

Java treats these two kinds differently, and the compiler helps with the first.

The same shape appears outside software:

- **A lift** shows *Overloaded* and refuses to move. The reason reaches the only people who can fix it: the ones standing inside.
- **A printer** shows *Paper jam in tray 2*, not *Error*.
- **A ticket machine** says *Card not accepted, please pay with cash*, and offers you the other way.

## Naming it

!!! abstract "Definitions"

    **Exception.** An object that describes a failure. It carries a message, and it can carry data about what went wrong. Java has many exception classes, and you can write your own.

    **`throw`.** Stops the method at once and hands an exception to the code that called it. The rest of the method does not run.

    **`throws`.** Part of a method's header. It lists the checked exceptions the method can throw, so that every caller knows to expect them.

    **`try` and `catch`.** Code that may fail runs inside `try`. If it throws an exception of the type a `catch` names, the rest of `try` is skipped and that `catch` runs. With several `catch` blocks, the first one that matches runs, so the most specific comes first.

    **Checked exception.** A subclass of `Exception` that is not a `RuntimeException`. The compiler insists that every caller either catches it or declares it with `throws`. Used for problems a program expects.

    **Unchecked exception.** A subclass of `RuntimeException`, such as `IllegalArgumentException`. The compiler does not check it. Used for mistakes in the program.

    **Stack trace.** The list of method calls Java prints when an exception reaches the top of the program without being caught. The first line names the exception, and the lines below show where it happened and who called whom.

## In our bank

### Five reasons, one false

In week 8, `Bank.transfer` answered `true` or `false`. These lines from the week 8 code all answer `false`:

```java
        if (from == null || to == null) {
            return false;
        }
        if (from.equals(to)) {
            return false;
        }
        if (!from.withdraw(amount)) {
            return false;
        }
```

That is five different reasons: the first account does not exist, the second does not exist, both are the same account, the money is not there, or the account's own rule says no. The console received one `false` and had to look both accounts up again to guess which. That is the checkout page on the left.

### The bank's own exceptions

The bank's problems are the kind a bank expects, so they are checked. They share one parent:

```java
public class BankException extends Exception {

    // Exception can be saved to a file, so every subclass carries a
    // version number. Week 9, session 2 explains why.
    private static final long serialVersionUID = 1L;

    public BankException(String message) {
        super(message);
    }
}
```

`extends Exception` is what makes it checked. `super(message)` hands the message to `Exception`, which keeps it and returns it from `getMessage()`. Ignore `serialVersionUID` for now: the next lecture needs it.

Three subclasses name the three kinds of refusal:

<svg viewBox="0 0 520 232" role="img" xmlns="http://www.w3.org/2000/svg"><title>The bank&#x27;s exceptions</title><desc>Java&#x27;s checked Exception class at the top. Below it BankException, every refusal a bank expects. Below that three subclasses: AccountNotFoundException keeps the number, InsufficientFundsException keeps how much was needed and how much was available, and TransactionRefusedException keeps the reason.</desc><rect x="190" y="10" width="140" height="34" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5" stroke-dasharray="5 4"/><text x="260" y="32" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-muted)" font-weight="700" text-anchor="middle">Exception</text><text x="340" y="32" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)">Java&#x27;s, checked</text><line x1="260" y1="55" x2="260" y2="62.5" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="260" y1="62.5" x2="260" y2="62.5" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="260" y1="62.5" x2="260" y2="70" stroke="var(--c-muted)" stroke-width="1.5"/><polygon points="260,44 253,55 267,55" fill="var(--c-surface)" stroke="var(--c-muted)" stroke-width="1.5"/><rect x="180" y="70" width="160" height="40" rx="7" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="260" y="88" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">BankException</text><text x="260" y="102" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">every refusal a bank expects</text><line x1="260" y1="121" x2="260" y2="130.5" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="90" y1="130.5" x2="430" y2="130.5" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="90" y1="130.5" x2="90" y2="140" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="260" y1="130.5" x2="260" y2="140" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="430" y1="130.5" x2="430" y2="140" stroke="var(--c-muted)" stroke-width="1.5"/><polygon points="260,110 253,121 267,121" fill="var(--c-surface)" stroke="var(--c-muted)" stroke-width="1.5"/><rect x="8" y="140" width="164" height="58" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="90" y="158" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">AccountNotFound</text><text x="90" y="171" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Exception</text><text x="90" y="189" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-accent)" text-anchor="middle">keeps: the number</text><rect x="178" y="140" width="164" height="58" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="260" y="158" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">InsufficientFunds</text><text x="260" y="171" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Exception</text><text x="260" y="189" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-accent)" text-anchor="middle">keeps: needed, available</text><rect x="348" y="140" width="164" height="58" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="430" y="158" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">TransactionRefused</text><text x="430" y="171" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Exception</text><text x="430" y="189" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-accent)" text-anchor="middle">keeps: the reason</text><text x="16" y="222" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">Catch BankException, and you catch all three kinds.</text></svg>

An exception is an object, so it can hold fields like any other object. `InsufficientFundsException` keeps both amounts, so the code that catches it can calculate with them instead of only printing a sentence:

```java
    public InsufficientFundsException(String accountLabel, double needed,
                                      double available) {
        super(String.format("%s holds %.2f EUR, and this needs %.2f EUR.",
                accountLabel, available, needed));
        this.needed = needed;
        this.available = available;
    }
```

```java
    public double getShortfall() {
        return needed - available;
    }
```

### Throwing

`withdraw` keeps the steps from week 8, written once and `final`. Where it used to return `false`, it now throws, and it returns nothing when it works:

```java
    public final void withdraw(double amount)
            throws InsufficientFundsException, TransactionRefusedException {
        if (amount <= 0) {
            throw new IllegalArgumentException(
                    "A withdrawal must be positive: " + amount);
        }
        double total = amount + feeFor(amount);
        if (total > balance) {
            throw new InsufficientFundsException(getLabel(), total, balance);
        }
        if (!allowsWithdrawal(total)) {
            throw new TransactionRefusedException(
                    getLabel() + " refused: " + refusalReason() + ".");
        }
        balance -= total;
        recordWithdrawal();
    }
```

Follow a refused withdrawal. `throw` leaves the method at once, so `balance -= total` never runs. If `withdraw` returns at all, the money has moved. If it throws, nothing has.

The header lists both checked exceptions after `throws`. `IllegalArgumentException` is not listed, because it is unchecked: a negative amount is a mistake in the caller, not a refusal.

The reason comes from a new hook, `refusalReason()`. It is an ordinary method with a default, like `feeFor` in week 8. A savings account gives its own:

```java
    @Override
    protected String refusalReason() {
        return String.format("a savings account must keep %.2f EUR",
                MINIMUM_BALANCE);
    }
```

In week 7 a version of `TermDepositAccount` threw an exception from `withdraw`, and code written for `Account` crashed. Throwing was not the mistake. The mistake was throwing something the method had never declared, so no caller was ready for it. Now the refusal is declared, and the compiler makes every caller ready.

### Declaring and passing it on

`Bank.transfer` calls `withdraw`, so it has to deal with what `withdraw` can throw. It cannot do anything useful about a missing account or an empty balance: it does not talk to anyone. So it does not catch them. It declares them, and they pass through it to its caller:

```java
    public Account requireAccount(String accountNumber)
            throws AccountNotFoundException {
        Account account = findAccount(accountNumber);
        if (account == null) {
            throw new AccountNotFoundException(accountNumber);
        }
        return account;
    }
```

```java
    public void transfer(String fromNumber, String toNumber, double amount)
            throws AccountNotFoundException, InsufficientFundsException,
                   TransactionRefusedException {
        if (amount <= 0) {
            throw new IllegalArgumentException(
                    "A transfer must be positive: " + amount);
        }

        Account from = requireAccount(fromNumber);
        Account to = requireAccount(toNumber);

        if (from.equals(to)) {
            throw new TransactionRefusedException(
                    "A transfer needs two different accounts.");
        }
        from.withdraw(amount);
        to.deposit(amount);
    }
```

`requireAccount` never returns `null`: it returns an account or throws. Code that calls it cannot forget the check.

The order of the last two lines matters. If `withdraw` throws, the exception leaves `transfer` straight away, and `deposit` never runs. No money is created out of nothing.

What if `Bank.deposit` called `requireAccount` and forgot to declare its exception? The compiler stops it:

```text
Bank.java:138: error: unreported exception AccountNotFoundException; must be caught or declared to be thrown
        requireAccount(accountNumber).deposit(amount);
                      ^
```

That is what *checked* means. The compiler follows every checked exception up the calls and makes sure each method either catches it or declares it.

<svg viewBox="0 0 520 226" role="img" xmlns="http://www.w3.org/2000/svg"><title>The same path in the bank</title><desc>Three layers: BankConsole.transfer calls Bank.transfer, which calls Account.withdraw. Account.withdraw throws InsufficientFundsException. Bank.transfer declares it and passes it on. BankConsole.transfer catches it and prints why.</desc><rect x="110" y="30" width="220" height="40" rx="7" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="220" y="48" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">BankConsole.transfer</text><text x="220" y="62" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">talks to the person</text><line x1="96" y1="52" x2="96" y2="108" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="92.2,101.0 96,108 99.8,101.0" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="110" y="90" width="220" height="40" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="220" y="108" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Bank.transfer</text><text x="220" y="122" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">finds both accounts</text><line x1="96" y1="112" x2="96" y2="168" stroke="var(--c-muted)" stroke-width="1.5"/><polyline points="92.2,161.0 96,168 99.8,161.0" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="110" y="150" width="220" height="40" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><text x="220" y="168" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Account.withdraw</text><text x="220" y="182" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">checks the balance</text><text x="88" y="42" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)" text-anchor="end">calls</text><line x1="346" y1="170" x2="346" y2="50" stroke="var(--c-accent)" stroke-width="2.2"/><polyline points="349.8,57.0 346,50 342.2,57.0" fill="none" stroke="var(--c-accent)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><text x="356" y="174" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="700">throws: not enough money</text><text x="356" y="54" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="700">caught: prints why</text><text x="356" y="114" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">declares it, passes it on</text><text x="16" y="216" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">The checkout, again: the layer that talks to a person catches it.</text></svg>

### Catching

The console is the checkout page. It talks to the person, so it is the one that catches:

```java
    private void transfer() {
        System.out.print("From account number: ");
        String from = input.nextLine().trim().toUpperCase();
        System.out.print("To account number: ");
        String to = input.nextLine().trim().toUpperCase();
        double amount = askForAmount("Amount: ");

        if (amount <= 0) {
            System.out.println("A transfer has to be a positive amount.");
            return;
        }

        try {
            bank.transfer(from, to, amount);
            System.out.printf("Sent %.2f EUR.%n", amount);
        } catch (InsufficientFundsException e) {
            System.out.println(e.getMessage());
            System.out.printf("It is %.2f EUR short.%n", e.getShortfall());
        } catch (BankException e) {
            System.out.println(e.getMessage());
        }
    }
```

If `bank.transfer` throws, `Sent ...` is skipped and Java looks at the `catch` blocks in order. A shortfall gets its own message with the missing amount. Every other refusal is caught by the parent, `BankException`, in the same way that a `List<Account>` holds every kind of account. The console no longer looks anything up. It asks, and it reports what the bank says.

Five transfers, five reasons:

```text
Current account AC-1001 holds 500.00 EUR, and this needs 600.00 EUR.
It is 100.00 EUR short.
Savings account AC-1002 refused: a savings account must keep 100.00 EUR.
Term deposit AC-1004 refused: a term deposit is locked until the end of its term.
A transfer needs two different accounts.
There is no account AC-1099.
```

The console still checks the amount itself, before it asks the bank. A negative amount typed by a person is something the console can explain on the spot, and it never reaches the bank.

### Mistakes stay unchecked

What if that check were missing? Delete it from `BankConsole.transfer` and type `-50`. The bank throws an `IllegalArgumentException`, nobody catches it, and the program stops with a stack trace:

```text
Exception in thread "main" java.lang.IllegalArgumentException: A transfer must be positive: -50.0
	at Bank.transfer(Bank.java:122)
	at BankConsole.transfer(BankConsole.java:166)
	at BankConsole.run(BankConsole.java:49)
	at ConsoleApp.main(ConsoleApp.java:29)
```

Read it from the top. The first line says what went wrong. The next line says where: line 122 of `Bank.java`, in `transfer`. Each line after that is the method that called the one above it, all the way down to `main`. This crash is correct. It points straight at the missing check, which is a mistake in the program, and the fix is to put the check back.

## Common mistakes

!!! mistake "Catching an exception and doing nothing"

    ```java
    } catch (BankException e) {
    }
    ```

    The compiler is satisfied, and the problem disappears without a trace. The person types a transfer, sees nothing, and cannot tell whether the money moved. This is worse than `false`, which at least said *no*. If a method cannot do anything useful with an exception, it should declare it and let it pass on.

!!! mistake "Catching the parent before the child"

    ```java
    } catch (BankException e) {
        System.out.println(e.getMessage());
    } catch (InsufficientFundsException e) {
    ```

    ```text
    BankConsole.java:175: error: exception InsufficientFundsException has already been caught
    ```

    `InsufficientFundsException` is a `BankException`, so the first block already catches it, and the second could never run. Put the most specific `catch` first.

## The bigger picture

You have met Java's own exceptions before. `Integer.parseInt("abc")` throws `NumberFormatException`, which `BankConsole` has caught since week 6 when a person types something that is not a number. `List.get(10)` on a list of three throws `IndexOutOfBoundsException`. Both are unchecked: in both cases the caller could have checked first.

The next lecture brings the most common checked exception in Java, `IOException`. Files live outside the program, and a missing file or a full disk is something a program has to expect.

A `try` can also have a `finally` block. It runs whether the `try` ended normally or with an exception, and it is used to clean up, for example to close a file. The next lecture shows a shorter way to do exactly that.

Exceptions are for the unusual path. Code that throws an exception to leave an ordinary loop, or to return a normal answer, is hard to read and slow.

??? note "Checked exceptions: a long-running argument"

    Java is one of very few languages with checked exceptions. C#, Kotlin and Python have only the unchecked kind, and many Java libraries wrap checked exceptions in unchecked ones. The argument against them is that they force every method in a long chain to mention problems it does nothing about. The argument for them is the one you saw in this lecture: the compiler shows you every method that can fail, and nobody can forget. This course uses checked exceptions for the refusals a program expects, and unchecked ones for mistakes.

## Summary

- An exception carries the reason for a failure from the place that knows it to the place that can act on it. `throw` starts it on its way, and `catch` ends it.
- When an exception is thrown, the rest of every method it passes through is skipped. Put the step that can fail before the steps that depend on it.
- Checked exceptions are for problems a program expects, and the compiler makes every caller catch or declare them. Unchecked exceptions are for mistakes in the program.
- Your own exceptions are ordinary classes. They extend `Exception` or one of its subclasses, and they can carry data as well as a message.

**Key terms:** exception, `throw`, `throws`, `try`, `catch`, checked exception, unchecked exception, stack trace, custom exception.

## Practice

**Quick checks.**

1.  A method calls `bank.transfer(...)`. It has no `try` and no `throws`. Does it compile?
2.  `bank.transfer` throws an `InsufficientFundsException`. Which `catch` in `BankConsole.transfer` runs?
3.  Is `IllegalArgumentException` checked or unchecked? How can you tell from its class?
4.  `from.withdraw(amount)` throws inside `Bank.transfer`. Does `to.deposit(amount)` run?

??? success "Answers"

    1.  No. `transfer` declares checked exceptions, so the method must catch them or declare them itself: *unreported exception AccountNotFoundException; must be caught or declared to be thrown*.
    2.  The first one, `catch (InsufficientFundsException e)`. Only the first matching `catch` runs.
    3.  Unchecked. It extends `RuntimeException`.
    4.  No. The exception leaves `transfer` at once, so nothing has moved.

!!! verify "Coding exercise"

    When the console asks for a customer id that does not exist, `Bank.findCustomer` still returns `null`.

    1.  Write `CustomerNotFoundException extends BankException`. It keeps the id, and its message is *There is no customer C-1099.*
    2.  Add `requireCustomer(String customerId)` to `Bank`, on the model of `requireAccount`.
    3.  Use it in `BankConsole.openAccount` instead of the `null` check, and catch the exception there.
    4.  Which methods had to change their header, and which did not? Why?

**Think about it.**

1.  `Customer.closeAccount` still returns `false` for two different reasons. What are they, and should it throw instead? With which exceptions?

    ??? success "Hint"

        Read the method. Then ask what the caller would want to tell the person in each case, and whether an existing exception already fits.

2.  In the seminar, `enrol` returns `false` when a course is full, and `register` returns `false` when a person already has too many courses. Which exceptions would you write, and which class should catch them?

    ??? success "Hint"

        Name each refusal after what went wrong, as the bank does. Then follow the calls up from `enrol` until you reach the first class that talks to a person.

## Next

The bank now explains every refusal, but it still forgets everything when the program closes. Next session saves it to a file and loads it back.

<div class="page-nav" markdown>
[Files](files.md){ .page-nav__next }
</div>
