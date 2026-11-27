# Inheritance

*Building one class on another*

<p class="meta"><span class="badge">50 minutes</span><span class="badge">Week 7, session 1</span><span class="badge badge--accent">Needs: Enumerations</span><a class="badge badge--link" href="https://github.com/evisp/java-oop-lectures/tree/main/week-07-inheritance">Lecture code</a></p>

**What you will learn**

- How to build a new class from an existing one, writing only what is different
- What an object of a subclass contains, and which part came from which class
- Why a subclass still goes through its parent's methods to change what the parent owns

## The problem

A small software company in Tirana pays three kinds of people. Ada Lovelace is full-time, on a salary of 3,000 EUR a month. Alan Turing works part-time and is paid 15 EUR an hour. Grace Hopper is a contractor, paid for each invoice she sends.

The first version of the company's HR program has three classes, one for each kind of person. Each class has a name, an employee id and an email address, and each has its own way of working out the pay.

Then the company changes its email format, from `ada@company.al` to `ada.lovelace@company.al`. The change has to be made in three classes, and one of them is missed. A month later a new rule arrives: every employee id must start with `E-`. Three classes again.

The company's handbook was never written like that. It has a general section that applies to everyone, and short sections for each kind of employee:

> **Part-time staff.** Everything in the general section applies, except pay, which is the hours worked times the hourly rate. Part-time staff also record their hours each month.

Everything applies, *except* one thing, *plus* one thing. How do we write classes the way the handbook is written?

## Building the idea

### Copying versus building on

<svg viewBox="0 0 520 250" role="img" xmlns="http://www.w3.org/2000/svg"><title>Three copied classes compared with one parent and three short classes</title><desc>On the left, three separate boxes for full-time, part-time and contractor employees. Each repeats name, id and email, and each carries its own pay rule. A fix marker appears in all three, because the email change must be made three times. On the right, one Employee box holds name, id and email with a single fix marker, and three short boxes below it hold only what differs: salary, hours and rate, and invoices. Lines join the three short boxes to Employee.</desc><g font-family="Inter, sans-serif" font-size="12" font-weight="600" fill="var(--c-muted)"><text x="16" y="20">Three copies</text><text x="284" y="20">One general part</text></g><line x1="266" y1="30" x2="266" y2="236" stroke="var(--c-border)" stroke-width="1.5" stroke-dasharray="5 5"/><g fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"><rect x="16" y="32" width="230" height="56" rx="7"/><rect x="16" y="96" width="230" height="56" rx="7"/><rect x="16" y="160" width="230" height="56" rx="7"/></g><g font-family="Source Serif 4, Georgia, serif" font-size="13" font-weight="700" fill="var(--c-ink)"><text x="28" y="50">Full-time</text><text x="28" y="114">Part-time</text><text x="28" y="178">Contractor</text></g><g font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)"><text x="28" y="66">name · id · email</text><text x="28" y="130">name · id · email</text><text x="28" y="194">name · id · email</text></g><g font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-accent)"><text x="28" y="80">pay = salary</text><text x="28" y="144">pay = hours × rate</text><text x="28" y="208">pay = invoices</text></g><g fill="var(--c-accent)"><rect x="196" y="56" width="38" height="16" rx="8"/><rect x="196" y="120" width="38" height="16" rx="8"/><rect x="196" y="184" width="38" height="16" rx="8"/></g><g font-family="Inter, sans-serif" font-size="9.5" font-weight="700" fill="var(--c-surface)" text-anchor="middle"><text x="215" y="68">fix</text><text x="215" y="132">fix</text><text x="215" y="196">fix</text></g><rect x="296" y="32" width="210" height="56" rx="7" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="308" y="50" font-family="Source Serif 4, Georgia, serif" font-size="13" font-weight="700" fill="var(--c-ink)">Employee</text><text x="308" y="66" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">name · id · email</text><text x="308" y="80" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">what every employee has</text><rect x="456" y="56" width="38" height="16" rx="8" fill="var(--c-accent)"/><text x="475" y="68" font-family="Inter, sans-serif" font-size="9.5" font-weight="700" fill="var(--c-surface)" text-anchor="middle">fix</text><g stroke="var(--c-muted)" stroke-width="1.5" fill="none"><line x1="401" y1="100" x2="401" y2="124"/><line x1="326" y1="124" x2="476" y2="124"/><line x1="326" y1="124" x2="326" y2="150"/><line x1="401" y1="124" x2="401" y2="150"/><line x1="476" y1="124" x2="476" y2="150"/></g><polygon points="401,89 394,100 408,100" fill="var(--c-surface)" stroke="var(--c-muted)" stroke-width="1.5"/><g fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"><rect x="286" y="150" width="80" height="50" rx="7"/><rect x="371" y="150" width="60" height="50" rx="7"/><rect x="436" y="150" width="80" height="50" rx="7"/></g><g font-family="Source Serif 4, Georgia, serif" font-size="11.5" font-weight="700" fill="var(--c-ink)" text-anchor="middle"><text x="326" y="168">Full-time</text><text x="401" y="168">Part-time</text><text x="476" y="168">Contractor</text></g><g font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-accent)" text-anchor="middle"><text x="326" y="186">salary</text><text x="401" y="186">hours</text><text x="476" y="186">invoices</text></g><g font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)"><text x="16" y="232">the email change: three edits</text><text x="284" y="232">the email change: one edit</text></g></svg>

On the left, everything every employee shares is written three times, so every change to it is made three times. On the right, it is written once, in a general part called `Employee`. Each kind of employee keeps only its own section, and those sections are short.

### Plus and except

Read the handbook again. Each kind of employee differs from the general part in one of two ways.

- **Plus.** Something new is added. A part-time employee has hours to record; nobody else does.
- **Except.** Something that everyone has is done differently. Everyone is paid, but a part-time employee's pay is worked out from the hours.

Those are the only two moves we need. Anything not mentioned stays exactly as the general part says.

### One object, two layers

When Alan joins the company, the program creates one object for him. That object has everything from the general part and everything from the part-time section, all together.

<svg viewBox="0 0 520 220" role="img" xmlns="http://www.w3.org/2000/svg"><title>One part-time employee object, made of two layers</title><desc>A single object for Alan. Inside it, an inner box labelled "from Employee" holds his name, id and email. Below it, a second section labelled "added by the part-time class" holds his hourly rate and the hours he worked this month. Both layers belong to the same object.</desc><rect x="100" y="12" width="320" height="180" rx="10" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="2"/><text x="116" y="34" font-family="Source Serif 4, Georgia, serif" font-size="14" font-weight="700" fill="var(--c-ink)">Alan: one object</text><rect x="116" y="44" width="288" height="78" rx="7" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.5"/><g font-family="Inter, sans-serif" font-size="9.5" font-weight="700" letter-spacing="0.6" fill="var(--c-accent)"><text x="128" y="60">FROM EMPLOYEE</text><text x="128" y="142">ADDED BY THE PART-TIME CLASS</text></g><g font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)"><text x="128" y="78">name</text><text x="128" y="95">id</text><text x="128" y="112">email</text><text x="128" y="162">hourlyRate</text><text x="128" y="179">hoursThisMonth</text></g><g font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)"><text x="180" y="78">Alan Turing</text><text x="180" y="95">E-1002</text><text x="180" y="112">alan.turing@company.al</text><text x="240" y="162">15.00</text><text x="240" y="179">64</text></g><text x="16" y="212" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">One object. The part every employee has, and the part only this kind adds.</text></svg>

There is no separate "Employee object" sitting next to Alan's object. There is one object, and part of it was described by `Employee`. That is why anything you can ask an employee, you can ask Alan.

## Naming it

!!! abstract "Definitions"

    **Inheritance.** Building a class on top of an existing one, so that it has everything the existing class has, and then adds to it or changes parts of it. In Java you write `class PartTimeEmployee extends Employee`.

    **Superclass and subclass.** The class you build on is the superclass, or parent. The class built on it is the subclass, or child. The relationship reads as **is-a**: a part-time employee *is an* employee.

    **Overriding.** A subclass writing its own version of a method it inherited, with the same name and the same parameters. This is the "except" in the handbook.

    **`super`.** Inside a subclass, `super` refers to the superclass's part of this object. `super(...)` calls its constructor; `super.pay()` calls its version of a method.

## In our bank

### Where week 6 left us

At the end of week 6, every withdrawal rule lived in `Account`, in one switch expression. Now the bank adds a new rule for current accounts only: three free withdrawals a month, then 0.50 EUR for each one after that.

To charge the fee, a current account has to count its withdrawals. A count is a field. Where could that field go?

| Option | What goes wrong |
|---|---|
| A field in `Account` | Every savings account and term deposit carries a withdrawal counter that means nothing to it |
| Another switch in `Account` | A switch can choose different code for each type, but it cannot give one type a field of its own |

This is Alan's hours again: data that only one kind needs. The answer is the same as in the handbook. Keep what every account shares in `Account`, and give each kind of account a class of its own, built on it.

### An empty subclass

Start with nothing but the declaration:

```java
public class CheckingAccount extends Account {
}
```

It does not compile:

```text
CheckingAccount.java:1: error: no suitable constructor found for Account(no arguments)
public class CheckingAccount extends Account {
       ^
    constructor Account.Account(AccountType,double) is not applicable
      (actual and formal argument lists differ in length)
```

The message is worth reading slowly. Every `CheckingAccount` has an `Account` part, and that part has to be built by one of `Account`'s constructors. `Account` has no constructor without arguments, so Java does not know how to build it.

### Constructors call `super` first

Constructors are not inherited. Each subclass writes its own, and the first thing each one does is build the parent's part:

```java
    public CheckingAccount(double openingBalance) {
        super(AccountType.CHECKING, openingBalance);
    }

    public CheckingAccount(String accountNumber, double balance) {
        super(accountNumber, AccountType.CHECKING, balance);
    }
```

`super(...)` must be the first statement. The `Account` part of the object is built before the `CheckingAccount` part. Notice also what the caller no longer chooses: the type. A `CheckingAccount` is always a current account.

With only these two constructors, a `CheckingAccount` can already be deposited into, report its balance, print itself and compare itself with `equals`. All of that came from `Account`.

### The counter, and a withdraw of its own

Now the two moves from the handbook. **Plus**, a field only this class has:

```java
    private static final int FREE_WITHDRAWALS = 3;
    private static final double FEE = 0.50;

    private int withdrawalsThisMonth;
```

**Except**, its own version of `withdraw`:

```java
    @Override
    public boolean withdraw(double amount) {
        boolean free = withdrawalsThisMonth < FREE_WITHDRAWALS;
        double fee = (amount > 0 && !free) ? FEE : 0.00;

        if (!super.withdraw(amount + fee)) {
            return false;
        }
        withdrawalsThisMonth++;
        return true;
    }
```

`@Override` asks the compiler to check that `Account` really has a method with exactly this name and these parameters. It costs one line, and it catches a misspelt name before the program runs.

`super.withdraw(amount + fee)` runs `Account`'s version: it checks that the amount is positive and that the balance covers it, and then takes the money. The amount and the fee leave together, in one call. If there is not enough for both, nothing moves, and nobody pays a fee for a withdrawal that failed.

### Why `balance` stays private

`CheckingAccount` never touches the balance directly. It cannot: the field is `private` in `Account`.

```java
    private double balance;
```

Java has a modifier in between, `protected`, which lets subclasses reach a field. It would make `CheckingAccount` one line shorter. It would also let every subclass that anyone ever writes set the balance to anything, and the rules in `Account` would stop being rules. So the subclasses take money out the same way as everyone else, through `withdraw`.

One more word protects the parent. Putting money in works the same for every kind of account, so `deposit` is marked `final`, and no subclass can override it:

```java
    public final void deposit(double amount) {
```

### Savings and term deposits

The other two kinds of account each change one thing.

<svg viewBox="0 0 520 200" role="img" xmlns="http://www.w3.org/2000/svg"><title>Account and its three subclasses</title><desc>Account at the top holds the balance, the final deposit method, and the shared withdrawal rule. Three subclasses below it each change only withdraw: CheckingAccount adds a withdrawal counter and charges a fee after three withdrawals, SavingsAccount keeps 100 euros in, and TermDepositAccount always refuses.</desc><rect x="160" y="12" width="200" height="66" rx="8" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="260" y="32" text-anchor="middle" font-family="Source Serif 4, Georgia, serif" font-size="14" font-weight="700" fill="var(--c-ink)">Account</text><g font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)"><text x="174" y="50">balance, final deposit</text><text x="174" y="66">withdraw: the shared rule</text></g><g stroke="var(--c-muted)" stroke-width="1.5" fill="none"><line x1="260" y1="90" x2="260" y2="108"/><line x1="90" y1="108" x2="430" y2="108"/><line x1="90" y1="108" x2="90" y2="122"/><line x1="260" y1="108" x2="260" y2="122"/><line x1="430" y1="108" x2="430" y2="122"/></g><polygon points="260,79 253,90 267,90" fill="var(--c-surface)" stroke="var(--c-muted)" stroke-width="1.5"/><g fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"><rect x="10" y="122" width="160" height="62" rx="8"/><rect x="180" y="122" width="160" height="62" rx="8"/><rect x="350" y="122" width="160" height="62" rx="8"/></g><g font-family="JetBrains Mono, monospace" font-size="10.5" font-weight="700" fill="var(--c-ink)" text-anchor="middle"><text x="90" y="142">CheckingAccount</text><text x="260" y="142">SavingsAccount</text><text x="430" y="142">TermDepositAccount</text></g><g font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-accent)" text-anchor="middle"><text x="90" y="160">+ withdrawalsThisMonth</text><text x="90" y="175">fee after 3</text><text x="260" y="160">keeps 100 in</text><text x="430" y="160">always refuses</text></g></svg>

A savings account has a stricter rule, and then hands the rest to `Account`:

```java
    @Override
    public boolean withdraw(double amount) {
        if (amount > 0 && getBalance() - amount < MINIMUM_BALANCE) {
            return false;
        }
        return super.withdraw(amount);
    }
```

It asks for the balance through `getBalance()`, like any other class would. A term deposit refuses every withdrawal of a valid amount:

```java
    @Override
    public boolean withdraw(double amount) {
        if (amount <= 0) {
            throw new IllegalArgumentException(
                    "A withdrawal must be positive: " + amount);
        }
        return false;
    }
```

The interest rates did not move. They are data, so they stay on `AccountType`, and `applyMonthlyInterest` in `Account` is the same as in week 6.

### The switch that survives

Somewhere, the program has to turn "the user chose a savings account" into `new SavingsAccount(...)`. The class that creates accounts is `Customer`, so the switch goes there:

```java
    public Account openAccount(AccountType type, double openingBalance) {
        Account account = switch (type) {
            case CHECKING -> new CheckingAccount(openingBalance);
            case SAVINGS -> new SavingsAccount(openingBalance);
            case TERM_DEPOSIT -> new TermDepositAccount(openingBalance);
        };
        accounts.add(account);
        return account;
    }
```

It is the only switch on the type left in the program. After this line, nothing asks which kind of account it is holding.

### Running it

`InheritanceApp` makes one account of each kind and uses it. The fee appears on the fourth withdrawal:

```text
--- Three free withdrawals, then a fee ---
Withdrawal 1: Current account AC-1001: 550.00 EUR (free withdrawals left: 2)
Withdrawal 2: Current account AC-1001: 500.00 EUR (free withdrawals left: 1)
Withdrawal 3: Current account AC-1001: 450.00 EUR (free withdrawals left: 0)
Withdrawal 4: Current account AC-1001: 399.50 EUR (free withdrawals left: 0)
```

And the interest, written once in `Account`, works for all three:

```text
--- Interest, written once in Account ---
Current account paid 0.00
Savings account paid 0.25
Term deposit paid    20.00
Current account AC-1001: 399.50 EUR (free withdrawals left: 3)
```

The last line shows one more override. A current account's free withdrawals start again each month, so `CheckingAccount` overrides `applyMonthlyInterest`: it calls `super.applyMonthlyInterest()` for the interest, then resets its counter.

## Common mistakes

!!! mistake "Making the parent's fields `protected` to save a line"

    ```java
    protected double balance;   // in Account
    ```

    ```java
    balance = 1_000_000;        // in any subclass, anywhere
    ```

    It compiles, and from then on the rules in `Account` hold only as long as every subclass ever written chooses to follow them. Keep fields `private` and let subclasses go through the parent's methods, as `CheckingAccount` does with `super.withdraw`.

!!! mistake "Overriding without `@Override`"

    ```java
    public boolean withdrow(double amount) {   // in CheckingAccount
    ```

    Without `@Override` this compiles. It adds a second method that nothing calls, and every withdrawal quietly uses `Account`'s version, with no fee. With `@Override` above it, the compiler refuses:

    ```text
    error: method does not override or implement a method from a supertype
    ```

## The bigger picture

You have been using inheritance since week 2. Every class in Java extends a class called `Object`, even when it does not say so. That is where `toString`, `equals` and `hashCode` come from, and it is why you wrote `@Override` above them in weeks 2 and 5: you were giving your class its own version of a method it inherited from `Object`.

The same idea runs through Java's own library. When you meet a class like `ArrayList`, it is built on other classes, and much of what it can do it inherited. Next session shows what you gain from that, and one way it can go wrong.

??? note "Can a class have two parents?"

    No. In Java a class extends exactly one class. A teaching assistant who is both a student and a lecturer cannot be written as `extends Student, Professor`. Week 8 introduces interfaces, which let a class make promises to more than one kind of caller.

## Summary

- Inheritance builds a class on an existing one. The subclass has everything the superclass has, plus what it adds, except what it overrides.
- An object of a subclass is one object with two layers: the superclass's part and its own.
- Constructors are not inherited. Each subclass calls `super(...)` first, to build the parent's part.
- Overriding gives a subclass its own version of a method. `@Override` makes the compiler check it.
- Fields stay `private`. A subclass changes the parent's data through the parent's methods, and `final` stops a method being overridden.

**Key terms:** inheritance, superclass, subclass, is-a, overriding, `super`, `@Override`, `protected`, `final` method.

## Practice

**Quick checks.** `CheckingAccount extends Account`.

1.  Is `Account`'s constructor inherited by `CheckingAccount`?
2.  Can code in `CheckingAccount` write `balance -= 5;`?
3.  `checking.deposit(100.00)`: which class's code runs?
4.  Can `SavingsAccount` override `deposit`?

??? success "Answers"

    1.  No. Constructors are never inherited. `CheckingAccount` writes its own, and each one calls `super(...)`.
    2.  No. `balance` is `private` to `Account`. It has to go through `super.withdraw` or `deposit`.
    3.  `Account`'s. `CheckingAccount` does not have its own `deposit`, so it uses the one it inherited.
    4.  No. `deposit` is `final`, and the compiler refuses: "overridden method is final".

!!! verify "Coding exercise"

    The bank introduces a student account: no fees, but at most 300 EUR per withdrawal.

    1.  Add `STUDENT("Student account", 0.0010)` to `AccountType`, before `TERM_DEPOSIT`, and compile. Which line does the compiler point at, and why there?
    2.  Write `StudentAccount extends Account` with its two constructors and its own `withdraw`. Keep `balance` private.
    3.  Fix the line the compiler pointed at, then open one through the console. Did you have to change `BankConsole`?

**Think about it.**

1.  The company promotes Ada to team lead. Leads are full-time employees who also approve their team's holidays. Should `TeamLead` extend `FullTimeEmployee`? What would change your answer?

    ??? success "Hint"

        Say the sentence "a team lead is a full-time employee" and check that it is true for everything the program does with full-time employees. Then ask what happens if a lead can also be part-time.

2.  In the seminar you will build `Student` and `Professor` on a shared parent. List what the two classes have in common today, and the one thing each has that the other does not.

    ??? success "Hint"

        Look for fields and methods that are the same in both files, line for line. Those go in the parent. The rest is the "plus" and the "except".

## Next

Every kind of account now has its own `withdraw`. Next session, one loop calls `withdraw` on every account, without knowing which kind each one is, and each account runs its own version.

<div class="page-nav" markdown>
[Polymorphism](polymorphism.md){ .page-nav__next }
</div>
