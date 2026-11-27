# Polymorphism

*One call, many behaviours*

<p class="meta"><span class="badge">50 minutes</span><span class="badge">Week 7, session 2</span><span class="badge badge--accent">Needs: Inheritance</span><a class="badge badge--link" href="https://github.com/evisp/java-oop-lectures/tree/main/week-07-inheritance">Lecture code</a></p>

**What you will learn**

- How one line of code runs different methods for different objects
- The difference between what a variable is declared as and what the object really is
- The promise every subclass must keep, and when to hold an object instead of extending its class

## The problem

You buy three things from an online shop: a book for 20 EUR, a laptop for 900 EUR and a gift card worth 50 EUR. This month books are 10% off. Electronics carry a 5 EUR recycling fee. A gift card always costs exactly what it is worth.

The checkout adds up your basket with one short loop. For each item, it asks one question: *what do you cost?* It never asks "are you a book?". The book answers 18.00, the laptop 905.00, the gift card 50.00, and the total is 973.00.

The checkout code was written last year, before the shop sold gift cards at all. Nobody changed it when gift cards arrived, and it still adds them up correctly.

How can code that was written first work correctly with things that were added later?

## Building the idea

### One question, many answers

<svg viewBox="0 0 520 220" role="img" xmlns="http://www.w3.org/2000/svg"><title>A checkout asking three products the same question</title><desc>A checkout box on the left sends the same question, price, to three products on the right. The book answers 18.00 because it is 10 percent off. The laptop answers 905.00 because it adds a recycling fee. The gift card answers 50.00 because it always costs its value. Under the checkout, the total is 973.00.</desc><rect x="16" y="74" width="130" height="64" rx="8" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="81" y="100" text-anchor="middle" font-family="Source Serif 4, Georgia, serif" font-size="14" font-weight="700" fill="var(--c-ink)">Checkout</text><text x="81" y="120" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">for each item</text><text x="81" y="162" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-accent)">total 973.00</text><g stroke="var(--c-muted)" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M146 106 C 210 106 220 40 294 40"/><polyline points="285,35 294,40 285,45"/><path d="M146 106 L 294 106"/><polyline points="285,101 294,106 285,111"/><path d="M146 106 C 210 106 220 172 294 172"/><polyline points="285,167 294,172 285,177"/></g><text x="250" y="99" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">price?</text><g fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"><rect x="296" y="18" width="208" height="44" rx="7"/><rect x="296" y="84" width="208" height="44" rx="7"/><rect x="296" y="150" width="208" height="44" rx="7"/></g><g font-family="Source Serif 4, Georgia, serif" font-size="12.5" font-weight="700" fill="var(--c-ink)"><text x="308" y="36">Book</text><text x="308" y="102">Laptop</text><text x="308" y="168">Gift card</text></g><g font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)"><text x="308" y="52">20.00, 10% off</text><text x="308" y="118">900.00 + 5 recycling</text><text x="308" y="184">always its value</text></g><g font-family="JetBrains Mono, monospace" font-size="12" font-weight="700" fill="var(--c-accent)" text-anchor="end"><text x="494" y="45">18.00</text><text x="494" y="111">905.00</text><text x="494" y="177">50.00</text></g><text x="16" y="214" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">One question, asked the same way. Each item answers by its own rule.</text></svg>

Two different questions are hiding in that loop, and they have different answers.

- **What may the checkout ask?** That depends on what the checkout knows: it holds "a product", so it may ask anything every product can answer, such as its price.
- **What happens when it asks?** That depends on the actual item. The same question runs the book's rule for a book and the gift card's rule for a gift card.

The first is decided when the code is written. The second is decided each time the loop runs, by the object in front of it.

### The promise

Go back to the company from the last lecture. On the last day of the month its payroll program runs a loop of the same kind: for every employee, *how much are you owed?* Ada answers with her salary, Alan with his hours times his rate, Grace with her invoices.

Payroll was built on one promise: every employee answers with an amount, even if the amount is zero.

Then the company takes on volunteers, and someone writes a `Volunteer` class. Volunteers are not paid, so its pay method stops the program with an error: *volunteers are not paid*. It sounds reasonable. On the last day of the month, payroll reaches the first volunteer and crashes. Half the company has not been paid.

The volunteer class was right that volunteers are not paid. It was wrong about how to say so. Answering 0 would have kept the promise, and payroll would never have noticed the difference. A new kind of employee may have its own rule. It must still answer the question the way every employee promised to.

### Holding instead of extending

One more decision from the same company. The program keeps a list of everyone who works there. A shortcut is tempting: make the company *be* a list, by building `Company` on Java's `ArrayList`. Every list method comes free.

<svg viewBox="0 0 520 230" role="img" xmlns="http://www.w3.org/2000/svg"><title>A company that is a list compared with a company that has a list</title><desc>On the left, a Company built on ArrayList shows every list method to the outside, including add, remove, set and clear, next to its own hire and dismiss. Anyone can call clear. On the right, a Company holds a private list of employees inside it and shows only hire, dismiss and getStaff to the outside.</desc><g font-family="Inter, sans-serif" font-size="12" font-weight="600" fill="var(--c-muted)"><text x="16" y="20">Is a list</text><text x="276" y="20">Has a list</text></g><line x1="262" y1="30" x2="262" y2="206" stroke="var(--c-border)" stroke-width="1.5" stroke-dasharray="5 5"/><rect x="16" y="32" width="226" height="168" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="30" y="54" font-family="Source Serif 4, Georgia, serif" font-size="13" font-weight="700" fill="var(--c-ink)">Company extends ArrayList</text><line x1="16" y1="64" x2="242" y2="64" stroke="var(--c-border)" stroke-width="1.5"/><g font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)"><text x="30" y="84">hire(...)</text><text x="30" y="102">dismiss(...)</text></g><g font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-accent)"><text x="30" y="126">add(...)</text><text x="30" y="144">remove(...)</text><text x="30" y="162">set(...)</text><text x="30" y="180">clear()</text></g><text x="130" y="180" font-family="Inter, sans-serif" font-size="10" fill="var(--c-accent)">anyone can call</text><rect x="276" y="32" width="228" height="168" rx="8" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="2"/><text x="290" y="54" font-family="Source Serif 4, Georgia, serif" font-size="13" font-weight="700" fill="var(--c-ink)">Company</text><line x1="276" y1="64" x2="504" y2="64" stroke="var(--c-border)" stroke-width="1.5"/><g font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)"><text x="290" y="84">hire(...)</text><text x="290" y="102">dismiss(...)</text><text x="290" y="120">getStaff()</text></g><rect x="290" y="134" width="200" height="52" rx="6" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="302" y="154" font-family="Inter, sans-serif" font-size="9.5" font-weight="700" letter-spacing="0.6" fill="var(--c-muted)">PRIVATE</text><text x="302" y="174" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)">List&lt;Employee&gt; staff</text><text x="16" y="222" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">On the left anyone can call clear. On the right, people leave only through dismiss.</text></svg>

On the left, the company came with every list method attached. Any part of the program holding the company can call `clear()`, and every employee disappears from the records, with no notice period and no final pay. The company's own `dismiss` method, with its rules, is simply walked around.

On the right, the company *has* a list and keeps it private. The only way to let someone go is `dismiss`, and `dismiss` can follow the rules. The company is not a kind of list, so it should not be built on one.

## Naming it

!!! abstract "Definitions"

    **Polymorphism.** One call doing different things depending on the object that receives it. The word means "many forms": one method name, many versions.

    **Declared type and actual class.** A variable's declared type decides which methods you may call through it; the compiler checks that. The actual class of the object decides which version runs; that is decided while the program runs.

    **Liskov substitution principle.** A subclass must keep every promise its superclass made, so that it can be used anywhere the superclass is expected without the caller noticing. Named after Barbara Liskov, who stated it in 1987.

    **Composition.** Building a class by holding other objects in its fields, instead of extending their class. It reads as **has-a**: a company has a list of employees.

## In our bank

### One loop, three behaviours

`PolymorphismApp` opens three accounts for Ada, one of each kind, and takes 950 EUR from each one with the same line:

```java
        for (Account account : accounts) {
            boolean done = account.withdraw(950.00);
            System.out.println(account.getType() + ", 950 out: " + done);
        }
```

```text
--- One call, three behaviours ---
Current account, 950 out: true
Savings account, 950 out: false
Term deposit, 950 out: false
```

The loop variable is an `Account`. There is no `if`, no switch and no question about the type. Each object ran its own `withdraw`: the current account allowed it, the savings account protected its 100 EUR, and the term deposit refused.

### Declared type, actual class

```java
        Account account = new SavingsAccount(500.00);
        System.out.println("450 out: " + account.withdraw(450.00));
        // account.getFreeWithdrawalsLeft();   does not compile: the
        //                                     variable is an Account
```

```text
450 out: false
```

<svg viewBox="0 0 520 190" role="img" xmlns="http://www.w3.org/2000/svg"><title>A variable declared as Account pointing at a SavingsAccount object</title><desc>On the left, a variable labelled "Account account" holds an arrow. Under it: decides what you may call. The arrow points to an object on the right, a SavingsAccount with an Account part holding the number and the balance of 500 euros. Under the object: decides which withdraw runs.</desc><rect x="20" y="58" width="160" height="40" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="34" y="83" font-family="JetBrains Mono, monospace" font-size="12" fill="var(--c-ink)">Account account</text><circle cx="168" cy="78" r="4" fill="var(--c-accent)"/><g stroke="var(--c-accent)" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"><line x1="168" y1="78" x2="268" y2="78"/><polyline points="259,72 268,78 259,84"/></g><rect x="270" y="20" width="230" height="118" rx="8" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="284" y="42" font-family="Source Serif 4, Georgia, serif" font-size="14" font-weight="700" fill="var(--c-ink)">a SavingsAccount</text><rect x="284" y="52" width="202" height="46" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.5"/><g font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)"><text x="296" y="70">Account part</text><text x="296" y="88">AC-1004</text><text x="372" y="88">500.00 EUR</text></g><text x="284" y="124" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-accent)">its own withdraw: keeps 100 in</text><g font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)"><text x="20" y="124">decides what you may call</text><text x="270" y="160">decides which withdraw runs</text></g><text x="20" y="184" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">The label on the variable and the object behind it answer different questions.</text></svg>

The variable is declared as an `Account`, so the compiler lets you call only what every `Account` has. `getFreeWithdrawalsLeft()` belongs to current accounts only, so the compiler refuses it, whatever object the variable turns out to hold. When `withdraw` runs, though, the object is a `SavingsAccount`, so its version runs, and 450 out of 500 would leave less than 100: `false`.

### Why `Bank` did not change

Three new classes arrived this week, and `Bank` was not edited. Its transfer still says only this:

```java
        if (!from.withdraw(amount)) {
            return false;
        }
        to.deposit(amount);
        return true;
```

`from` is an `Account`. When it is a current account, the fee is charged; when it is a savings account, the 100 EUR stays in. `transfer` was written in week 5, before any of those rules existed, the same way the checkout was written before gift cards. `BankConsole` did not change either: it prints accounts with `toString`, and each account prints itself.

### What we did not have to write

Without polymorphism, every method that withdraws would have to ask what kind of account it holds:

```java
// The code polymorphism saves you from writing:
if (account instanceof CheckingAccount) {
    ...
} else if (account instanceof SavingsAccount) {
    ...
} else if (account instanceof TermDepositAccount) {
    ...
}
```

This is week 6's switch again, now spread over every method that touches an account, and a fourth kind of account would need a new branch in each of them. When you see a chain like this in your own code, the method it is choosing between usually belongs on the classes as an override.

### Breaking the promise

`Account` makes one promise about `withdraw`, written above the method: either the money moves and it returns `true`, or nothing moves and it returns `false`. `TermDepositAccount` has a second version of `withdraw`, commented out. It is the volunteer:

```java
    @Override
    public boolean withdraw(double amount) {
        throw new UnsupportedOperationException(
                "A term deposit does not allow withdrawals.");
    }
```

Swap it in and run `PolymorphismApp` again, without changing a line of it:

```text
--- One call, three behaviours ---
Current account, 950 out: true
Savings account, 950 out: false
Exception in thread "main" java.lang.UnsupportedOperationException: A term deposit does not allow withdrawals.
	at TermDepositAccount.withdraw(TermDepositAccount.java:54)
	at PolymorphismApp.main(PolymorphismApp.java:30)
```

The file that changed is `TermDepositAccount`. The file that crashed is `PolymorphismApp`, which never mentions term deposits. The only way to protect it would be to check for `TermDepositAccount` by name before every withdrawal, and then a term deposit could no longer be used wherever an `Account` is expected. Version 1 says the same thing honestly, by returning `false`, and keeps the promise.

### Holding a list instead of being one

`CustomerAsList` is the company that is a list:

```java
public class CustomerAsList extends ArrayList<Account> {

    private final String name;
```

`CompositionApp` shows what that costs:

```java
        grace.add(new CheckingAccount("AC-9999", 50000.00));
        grace.clear();
```

```text
--- A customer that is a list ---
Grace Hopper has 1 account(s)
After add and clear: 0 account(s). Her 1200 EUR is gone.
```

Both lines compile, because `ArrayList` has those methods, and no rule of ours is asked. `Customer` has held its accounts in a private list since week 4. It has no `clear` and no `add`, only methods that follow its rules:

```text
--- A customer that has a list ---
Close an account holding money: false
Customer C-1001 (Ada Lovelace): 1 account(s), 1200.00 EUR
```

A customer has accounts; a customer is not a kind of list.

## Common mistakes

!!! mistake "Casting down to reach a subclass method"

    ```java
    Account account = new SavingsAccount(500.00);
    CheckingAccount checking = (CheckingAccount) account;
    ```

    ```text
    java.lang.ClassCastException: class SavingsAccount cannot be cast to class CheckingAccount
    ```

    A cast tells the compiler "trust me, this is a current account". When it is not, the program crashes while it runs. If code keeps needing a subclass's own method, the method it needs is usually missing from the superclass, or the variable should have been declared as the subclass in the first place.

!!! mistake "Throwing from an override where the parent gave an answer"

    The parent's callers were written against its promise. An override that throws for a valid request, where the parent returned `false` or zero, crashes code that has never heard of the subclass. Make the rule as strict as you need, and give the answer in the form the parent promised.

## The bigger picture

You have used polymorphism since week 4, in this line:

```java
List<Account> accounts = new ArrayList<>();
```

The declared type is `List`; the actual class is `ArrayList`. Every call goes to `ArrayList`'s version, and the rest of your code only knows it has a list. Swap in a different kind of list and nothing else needs to change.

Week 8 asks the question this lecture leaves open. `new Account(AccountType.SAVINGS, 500.00)` still compiles, and it creates an account that calls itself a savings account but follows none of the savings rules. What should `Account` itself be?

??? note "Does an override have to do the same thing as the parent?"

    It has to keep the same promise, not do the same steps. `SavingsAccount.withdraw` refuses more often than `Account.withdraw`, and that is allowed, because `false` is an answer the parent promised it might give. An override may be stricter about when it says yes. It may not answer in a way the parent never promised, such as throwing for a valid amount or returning `true` without moving any money.

## Summary

- Polymorphism: one call, and each object runs its own version of the method.
- The declared type decides what you may call; the actual class decides which version runs.
- Code written against a superclass keeps working with subclasses added later, as long as they keep the superclass's promises. That is the Liskov substitution principle.
- An `instanceof` chain usually means a method belongs on the classes as an override.
- If a class is not a kind of something, hold one in a field instead of extending it: composition, or has-a.

**Key terms:** polymorphism, declared type, actual class, Liskov substitution principle, composition, has-a.

## Practice

**Quick checks.** Given `Account a = new CheckingAccount(100.00);`

1.  `a.withdraw(10.00)`: which class's `withdraw` runs?
2.  Does `a.getFreeWithdrawalsLeft()` compile?
3.  `a.deposit(5.00)`: which class's `deposit` runs?
4.  Does `CheckingAccount c = a;` compile?

??? success "Answers"

    1.  `CheckingAccount`'s. The object is a current account, so its override runs.
    2.  No. The variable is declared as an `Account`, and `Account` has no such method.
    3.  `Account`'s. `CheckingAccount` has no `deposit` of its own, and could not have one, because it is `final`.
    4.  No. Not every `Account` is a `CheckingAccount`, so the compiler needs a cast, and a cast can fail while the program runs.

!!! verify "Coding exercise"

    Write a method in `PolymorphismApp`:

    ```java
    private static void chargeMonthlyFee(Account account) { ... }
    ```

    It takes 1.00 EUR with `withdraw` and prints whether it worked. Before running it on Ada's three accounts, write down what you expect for each one. Then run it and compare.

    If you wrote `StudentAccount` last session, add one to the list and run it again. Which lines of `chargeMonthlyFee` did you change?

**Think about it.**

1.  A square is a rectangle in geometry. In code, `Rectangle` has `setWidth` and `setHeight`, and a caller sets the width to 4 and the height to 5 and expects an area of 20. Should `Square` extend `Rectangle`?

    ??? success "Hint"

        Write down what `setWidth` promises a caller of `Rectangle`. Then decide what `Square.setWidth` would have to do, and whether that keeps the promise.

2.  In the seminar you will write `VisitingLecturer extends Professor`, whose `register` throws because visiting lecturers are not assigned courses. Before you run it, predict which method will crash.

    ??? success "Hint"

        Look for code that calls `register` on a `Person` or a `Professor` and was written before `VisitingLecturer` existed.

## Next

`Account` is still a class you can create on its own, and an `Account` that is not a current account, a savings account or a term deposit makes no sense. Next week makes that impossible to write.

<div class="page-nav" markdown>
[Abstract Classes](abstract-classes.md){ .page-nav__next }
</div>
