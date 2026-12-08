# Abstract Classes

*Classes that are deliberately incomplete*

<p class="meta"><span class="badge">50 minutes</span><span class="badge">Week 8, session 1</span><span class="badge badge--accent">Needs: Polymorphism</span><a class="badge badge--link" href="https://github.com/evisp/java-oop-lectures/tree/main/week-08-abstraction">Lecture code</a></p>

**What you will learn**

- How to mark a class that exists only to be built on, so that nobody can create it on its own
- How a parent makes every subclass answer a question, and lets the compiler check that each one did
- How a parent writes the steps of a job once and leaves only the gaps to its subclasses

## The problem

Go back to the software company in Tirana from last week. On the last day of every month its payroll runs, and every payslip goes through the same four steps: work out the gross pay, take off the income tax the company holds back, print the net amount, and record the payment in the company's books.

The payroll program has a general `Employee` class and three kinds built on it: full-time, part-time and contractor. So that the payroll loop can ask any employee how much they are owed, `Employee` needs a pay method of its own. Somebody wrote one. It returns 0, because there is no rule for an employee of no particular kind.

This year three things went wrong.

- Edsger Dijkstra joined in March. An HR assistant created him as a plain `Employee`, because the form allowed it. At the end of the month his payslip said 0.00 EUR.
- A new intern class was added for Margaret Hamilton. Its author wrote the constructor and forgot the pay rule. The program compiled, ran, and paid her the parent's 0.
- The contractor class printed its own payslips, its own way, and skipped the step that records the payment. The accountants found out in December.

In the first two, the general part was asked a question it had no answer to, and it made one up. In the third, one kind of employee rewrote a procedure that should have been the same for everyone.

How do we write a general part that cannot be used on its own, that makes every kind give its own answer, and that keeps the steps everyone shares out of reach?

## Building the idea

### A kind that never exists by itself

Look at the people the company actually pays. Every one of them is full-time, part-time or a contractor. Nobody is just an employee.

<svg viewBox="0 0 520 212" role="img" xmlns="http://www.w3.org/2000/svg"><title>Employee as a description that is never created on its own</title><desc>A dashed box labelled Employee describes every kind of employee and is never created. Below it, joined by inheritance lines, are three solid boxes: full-time, for Ada Lovelace, paid a salary; part-time, for Alan Turing, paid hours times rate; and contractor, for Grace Hopper, paid by invoice. To the right, a crossed-out box for Edsger Dijkstra as just an employee is marked cannot be created.</desc><rect x="150" y="14" width="200" height="58" rx="8" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2" stroke-dasharray="6 4"/><text x="250" y="38" font-family="Source Serif 4, Georgia, serif" font-size="14" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Employee</text><text x="250" y="58" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">describes every kind, never created</text><rect x="376" y="14" width="130" height="58" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="441" y="36" font-family="Inter, sans-serif" font-size="10" fill="var(--c-muted)" text-anchor="middle">just an employee</text><text x="441" y="56" font-family="Source Serif 4, Georgia, serif" font-size="12.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Edsger Dijkstra</text><line x1="382" y1="66" x2="500" y2="20" stroke="var(--c-accent)" stroke-width="2"/><text x="441" y="88" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-accent)" font-weight="600" text-anchor="middle">cannot be created</text><line x1="250" y1="83" x2="250" y2="99.5" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="90" y1="99.5" x2="410" y2="99.5" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="90" y1="99.5" x2="90" y2="116" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="250" y1="99.5" x2="250" y2="116" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="410" y1="99.5" x2="410" y2="116" stroke="var(--c-muted)" stroke-width="1.5"/><polygon points="250,72 243,83 257,83" fill="var(--c-surface)" stroke="var(--c-muted)" stroke-width="1.5"/><rect x="15" y="116" width="150" height="62" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="90" y="136" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Full-time</text><text x="90" y="152" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">Ada Lovelace</text><text x="90" y="169" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-accent)" text-anchor="middle">pay = salary</text><rect x="175" y="116" width="150" height="62" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="250" y="136" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Part-time</text><text x="250" y="152" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">Alan Turing</text><text x="250" y="169" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-accent)" text-anchor="middle">pay = hours × rate</text><rect x="335" y="116" width="150" height="62" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="410" y="136" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Contractor</text><text x="410" y="152" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">Grace Hopper</text><text x="410" y="169" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-accent)" text-anchor="middle">pay = invoices</text><text x="16" y="202" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">Everyone the company pays is one of three kinds. Employee is what they share.</text></svg>

`Employee` is still worth having. It holds the name, the id, the email address and everything else the three kinds share, as it did last week. What changes is its status: it describes the others, and it is never the only description of anybody. You can buy a car or a bicycle, but you cannot buy "a vehicle" that is neither.

If the program refuses to create a plain `Employee`, Edsger's mistake cannot happen. Somebody has to choose which kind he is.

### A question with no general answer

Ask each kind how much they are owed. Ada answers with her salary, Alan with his hours times his rate, Grace with her invoices. Now ask `Employee`. There is nothing true it can say.

Last year's 0 was a guess, and the guess hid a bug. Margaret's class forgot to answer, and nobody noticed, because the parent answered for her.

A better parent asks the question and leaves the answer out. Every kind must then supply one, or it is not finished. Who should check that every kind did? Not the payroll department at the end of the month. The compiler, before anyone is paid.

### Steps written once

The contractor problem is a different one. The four steps of a payslip are the company's rules. HR wants them done the same way, in the same order, for everybody. Only some of the content differs.

A paper form solves this. HR prints the form once. Some parts are printed and cannot be changed. One part is left blank, and each kind of employee must fill it in. One part comes pre-filled with the usual answer, and a kind with a different rule may cross it out and write its own.

<svg viewBox="0 0 520 236" role="img" xmlns="http://www.w3.org/2000/svg"><title>The payslip as a form with fixed steps and gaps</title><desc>A payslip form with four numbered steps. Step 1, gross pay, is a blank box with a dashed outline. Step 2, tax withheld, is pre-filled with 20 percent of gross. Step 3, net pay, is printed as gross minus tax. Step 4, record in the books, is printed and happens on every payslip. A legend explains the three styles: printed steps are written once and nobody changes them, blank steps every kind must fill in, and pre-filled steps hold a default that a kind may replace.</desc><rect x="16" y="12" width="300" height="212" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="30" y="36" font-family="Source Serif 4, Georgia, serif" font-size="14" fill="var(--c-ink)" font-weight="700">Payslip</text><text x="30" y="53" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">the same steps for everyone</text><text x="30" y="86" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)">1</text><text x="46" y="86" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)">Gross pay</text><rect x="180" y="68" width="124" height="27" rx="5" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="1.8" stroke-dasharray="5 4"/><text x="30" y="124" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)">2</text><text x="46" y="124" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)">Tax withheld</text><rect x="180" y="106" width="124" height="27" rx="5" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.5"/><text x="242" y="124" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">20% of gross</text><text x="30" y="162" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)">3</text><text x="46" y="162" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)">Net pay</text><rect x="180" y="144" width="124" height="27" rx="5" fill="var(--c-surface)" stroke="var(--c-ink)" stroke-width="1.5"/><text x="242" y="162" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" text-anchor="middle">gross − tax</text><text x="30" y="200" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)">4</text><text x="46" y="200" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)">Record in the books</text><rect x="180" y="182" width="124" height="27" rx="5" fill="var(--c-surface)" stroke="var(--c-ink)" stroke-width="1.5"/><text x="242" y="200" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" text-anchor="middle">every payslip</text><rect x="336" y="66" width="32" height="20" rx="5" fill="var(--c-surface)" stroke="var(--c-ink)" stroke-width="1.5"/><text x="378" y="80" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="700">Printed</text><text x="378" y="97" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)">written once by HR,</text><text x="378" y="111" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)">nobody changes it</text><rect x="336" y="122" width="32" height="20" rx="5" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="1.8" stroke-dasharray="5 4"/><text x="378" y="136" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="700">Blank</text><text x="378" y="153" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)">every kind must</text><text x="378" y="167" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)">fill it in</text><rect x="336" y="178" width="32" height="20" rx="5" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.5"/><text x="378" y="192" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="700">Pre-filled</text><text x="378" y="209" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)">a default that a kind</text><text x="378" y="223" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)">may replace</text></svg>

Fill it in three times:

<svg viewBox="0 0 520 208" role="img" xmlns="http://www.w3.org/2000/svg"><title>Three payslips filled in from the same form</title><desc>Three payslips side by side. Ada Lovelace, full-time: gross 3,000.00 from her salary, tax 600.00 at the default 20 percent, net 2,400.00. Alan Turing, part-time: gross 1,800.00 from 120 hours at 15.00, tax 360.00 at 20 percent, net 1,440.00. Grace Hopper, contractor: gross 2,500.00 from her invoices, tax 0.00 because she pays her own, net 2,500.00. Only the gross amounts and Grace&#x27;s tax are highlighted, because those are the parts each kind wrote.</desc><rect x="16" y="12" width="152" height="166" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="28" y="34" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Ada Lovelace</text><text x="28" y="50" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">full-time</text><line x1="16" y1="60" x2="168" y2="60" stroke="var(--c-border)" stroke-width="1.5"/><text x="28" y="80" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">gross</text><text x="156" y="80" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-accent)" font-weight="700" text-anchor="end">3,000.00</text><text x="156" y="94" font-family="JetBrains Mono, monospace" font-size="9" fill="var(--c-muted)" text-anchor="end">salary</text><text x="28" y="114" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">tax</text><text x="156" y="114" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-muted)" text-anchor="end">600.00</text><text x="156" y="128" font-family="JetBrains Mono, monospace" font-size="9" fill="var(--c-muted)" text-anchor="end">20%</text><line x1="28" y1="138" x2="156" y2="138" stroke="var(--c-border)" stroke-width="1.5"/><text x="28" y="158" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">net</text><text x="156" y="158" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="end">2,400.00</text><rect x="184" y="12" width="152" height="166" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="196" y="34" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Alan Turing</text><text x="196" y="50" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">part-time</text><line x1="184" y1="60" x2="336" y2="60" stroke="var(--c-border)" stroke-width="1.5"/><text x="196" y="80" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">gross</text><text x="324" y="80" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-accent)" font-weight="700" text-anchor="end">1,800.00</text><text x="324" y="94" font-family="JetBrains Mono, monospace" font-size="9" fill="var(--c-muted)" text-anchor="end">120 h × 15.00</text><text x="196" y="114" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">tax</text><text x="324" y="114" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-muted)" text-anchor="end">360.00</text><text x="324" y="128" font-family="JetBrains Mono, monospace" font-size="9" fill="var(--c-muted)" text-anchor="end">20%</text><line x1="196" y1="138" x2="324" y2="138" stroke="var(--c-border)" stroke-width="1.5"/><text x="196" y="158" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">net</text><text x="324" y="158" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="end">1,440.00</text><rect x="352" y="12" width="152" height="166" rx="8" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="364" y="34" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Grace Hopper</text><text x="364" y="50" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">contractor</text><line x1="352" y1="60" x2="504" y2="60" stroke="var(--c-border)" stroke-width="1.5"/><text x="364" y="80" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">gross</text><text x="492" y="80" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-accent)" font-weight="700" text-anchor="end">2,500.00</text><text x="492" y="94" font-family="JetBrains Mono, monospace" font-size="9" fill="var(--c-muted)" text-anchor="end">invoices</text><text x="364" y="114" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">tax</text><text x="492" y="114" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-accent)" font-weight="700" text-anchor="end">0.00</text><text x="492" y="128" font-family="JetBrains Mono, monospace" font-size="9" fill="var(--c-accent)" text-anchor="end">pays her own tax</text><line x1="364" y1="138" x2="492" y2="138" stroke="var(--c-border)" stroke-width="1.5"/><text x="364" y="158" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">net</text><text x="492" y="158" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="end">2,500.00</text><text x="16" y="198" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">In colour: what each kind wrote. Everything else came from the form.</text></svg>

Ada and Alan only wrote their gross pay. Grace wrote her gross pay and replaced the tax, because contractors pay their own. Nobody wrote step 3 or step 4, so nobody could skip them. Grace's payments are recorded in the books like everyone else's.

The same shape is everywhere once you look for it:

- **A driving test.** The examiner's checklist is fixed by law, and each category of licence adds its own manoeuvres.
- **A tax return.** The order of the boxes is set by the tax office, and the boxes you fill depend on whether you are employed or self-employed.
- **A job interview at a large company.** Every candidate goes through the same stages, and the technical questions depend on the role.

## Naming it

!!! abstract "Definitions"

    **Abstract class.** A class marked `abstract`, which exists to be extended. It can have fields, constructors and methods like any other class, but you cannot create an object of it with `new`. Every object of it is really an object of one of its subclasses.

    **Concrete class.** Any class that is not abstract, so that you can create objects of it. Full-time, part-time and contractor are concrete.

    **Abstract method.** A method marked `abstract`, with no body: a question the class asks and does not answer. Only an abstract class can have one. Every concrete subclass must override it, and the compiler checks that it does.

    **Template method.** A method that fixes the steps of a job and calls other methods for the parts that differ. It is usually `final`, so subclasses can fill in the gaps but cannot change the steps. The payslip is one. The name comes from the Template Method pattern in *Design Patterns* (1994), by Erich Gamma, Richard Helm, Ralph Johnson and John Vlissides.

    **Hook.** An ordinary method with a sensible default, which a template method calls and a subclass may override. The tax line is a hook: 20% unless a kind says otherwise.

## In our bank

### Where week 7 left us

Two things still worked at the end of week 7 that should not have. The first was this line:

```java
Account account = new Account(AccountType.SAVINGS, 500.00);
```

It created an account that called itself a savings account and followed none of the savings rules. That is Edsger's payslip.

The second was `withdraw`. Each subclass overrode it, and each one had to remember the shared checks, call `super.withdraw`, and answer `false` rather than throw. Version 2 of `TermDepositAccount` threw instead, and code written for `Account` crashed. That is the contractor printing its own payslip.

### One word

```java
public abstract class Account implements HasBalance, Comparable<Account> {
```

The `implements` part belongs to the next lecture. For now, read the first three words. `Account` is abstract, and the line from week 7 no longer compiles. Put it back into `Customer.openAccount` and the compiler says:

```text
Customer.java:69: error: Account is abstract; cannot be instantiated
            case SAVINGS -> new Account(AccountType.SAVINGS, openingBalance);
                            ^
```

An abstract class still has constructors. Every subclass builds its `Account` part with `super(...)`, exactly as in week 7. The constructors are now `protected`, because subclasses are the only ones left that can call them:

```java
    protected Account(AccountType type, double openingBalance) {
```

The switch in `Customer.openAccount` did not change. It was already the only place that created accounts, and it already created subclasses.

### The question every account must answer

What does every kind of account decide differently? Whether a withdrawal is allowed. `Account` asks that question and does not answer it:

```java
    protected abstract boolean allowsWithdrawal(double total);
```

No body, and a semicolon where the body would be. `total` is the amount that would leave the account, fee included. It is `protected` because this question is between `Account` and its subclasses. `BankConsole` has no business asking it.

Now write a subclass and forget to answer:

```java
public class BusinessAccount extends Account {

    public BusinessAccount(double openingBalance) {
        super(AccountType.CHECKING, openingBalance);
    }
}
```

```text
BusinessAccount.java:1: error: BusinessAccount is not abstract and does not override abstract method allowsWithdrawal(double) in Account
public class BusinessAccount extends Account {
       ^
```

This is Margaret's intern class, caught before it ever ran. The message even names the cure: answer the question, or declare `BusinessAccount` abstract too and leave the answer to its own subclasses.

### The steps, written once

Here is the payslip of the bank:

```java
    public final boolean withdraw(double amount) {
        if (amount <= 0) {
            throw new IllegalArgumentException(
                    "A withdrawal must be positive: " + amount);
        }
        double total = amount + feeFor(amount);
        if (total > balance) {
            return false;
        }
        if (!allowsWithdrawal(total)) {
            return false;
        }
        balance -= total;
        recordWithdrawal();
        return true;
    }
```

`withdraw` is `final`, so no subclass can replace it. It checks the amount, works out the total, checks the balance, asks the subclass, takes the money and then tells the subclass it happened. Either the money moves and it returns `true`, or nothing moves and it returns `false`. That promise is now kept in one place, by `Account`, for every kind of account anyone will ever write.

Two of the steps call ordinary methods with a default:

```java
    protected double feeFor(double amount) {
        return 0.00;
    }

    protected void recordWithdrawal() {
    }
```

These are the hooks. Most accounts charge nothing and record nothing, so most subclasses never mention them. `recordWithdrawal` is called last, only after the money has left. Why does that order matter for a current account? Because a withdrawal that failed must not use up one of its free ones.

Put the steps and the subclasses side by side and you get the payslip again:

<svg viewBox="0 0 520 276" role="img" xmlns="http://www.w3.org/2000/svg"><title>The steps of withdraw and what each kind of account answers</title><desc>Six steps of withdraw, written in Account, with the same styles as the payslip form. Steps 1, 3 and 5 are printed: amount greater than zero, balance covers it, and take the money; they are written once and the same for all. Step 2, feeFor, is pre-filled: checking charges 0.50 after three withdrawals, savings and term deposit keep the default 0.00. Step 4, allowsWithdrawal, is blank: checking answers true, savings answers only if 100 stays in, term deposit answers false. Step 6, recordWithdrawal, is pre-filled: checking counts the withdrawal, the others do nothing.</desc><text x="16" y="24" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" font-weight="700">withdraw(amount), in Account</text><text x="301" y="24" font-family="Source Serif 4, Georgia, serif" font-size="12" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Checking</text><text x="386" y="24" font-family="Source Serif 4, Georgia, serif" font-size="12" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Savings</text><text x="471" y="24" font-family="Source Serif 4, Georgia, serif" font-size="12" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Term deposit</text><rect x="16" y="38" width="228" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-ink)" stroke-width="1.5"/><text x="26" y="56" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-muted)">1</text><text x="42" y="56" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)">amount &gt; 0?</text><rect x="260" y="38" width="252" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="386" y="56" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">written once, the same for all</text><rect x="16" y="74" width="228" height="28" rx="5" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.5"/><text x="26" y="92" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-muted)">2</text><text x="42" y="92" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)">fee = feeFor(amount)</text><rect x="260" y="74" width="82" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="301" y="92" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-accent)" font-weight="700" text-anchor="middle">0.50 after 3</text><rect x="345" y="74" width="82" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="386" y="92" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">0.00</text><rect x="430" y="74" width="82" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="471" y="92" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">0.00</text><rect x="16" y="110" width="228" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-ink)" stroke-width="1.5"/><text x="26" y="128" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-muted)">3</text><text x="42" y="128" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)">balance covers it?</text><rect x="260" y="110" width="252" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="386" y="128" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">written once, the same for all</text><rect x="16" y="146" width="228" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-accent)" stroke-width="1.8" stroke-dasharray="5 4"/><text x="26" y="164" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-muted)">4</text><text x="42" y="164" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)">allowsWithdrawal(total)</text><rect x="260" y="146" width="82" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="301" y="164" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-accent)" font-weight="700" text-anchor="middle">true</text><rect x="345" y="146" width="82" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="386" y="164" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-accent)" font-weight="700" text-anchor="middle">100 stays in</text><rect x="430" y="146" width="82" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="471" y="164" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-accent)" font-weight="700" text-anchor="middle">false</text><rect x="16" y="182" width="228" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-ink)" stroke-width="1.5"/><text x="26" y="200" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-muted)">5</text><text x="42" y="200" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)">take the money</text><rect x="260" y="182" width="252" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="386" y="200" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">written once, the same for all</text><rect x="16" y="218" width="228" height="28" rx="5" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.5"/><text x="26" y="236" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-muted)">6</text><text x="42" y="236" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)">recordWithdrawal()</text><rect x="260" y="218" width="82" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="301" y="236" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-accent)" font-weight="700" text-anchor="middle">counts it</text><rect x="345" y="218" width="82" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="386" y="236" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">nothing</text><rect x="430" y="218" width="82" height="28" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="471" y="236" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">nothing</text><text x="16" y="266" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">The payslip again: steps in the parent, answers in each kind&#x27;s column.</text></svg>

`Account` now has three kinds of method, and each says something different to a subclass:

| Kind of method | In `Account` | A subclass |
|---|---|---|
| `final` | `withdraw`, `deposit` | cannot change it |
| `abstract` | `allowsWithdrawal` | must write it |
| ordinary, with a default | `feeFor`, `recordWithdrawal`, `applyMonthlyInterest` | may override it |

### Three short subclasses

A savings account must keep 100 EUR in. That is the entire class, apart from its constructors:

```java
    @Override
    protected boolean allowsWithdrawal(double total) {
        return getBalance() - total >= MINIMUM_BALANCE;
    }
```

A term deposit refuses every withdrawal:

```java
    @Override
    protected boolean allowsWithdrawal(double total) {
        return false;
    }
```

A current account allows anything the balance covers, and uses both hooks, for its fee and its counter:

```java
    @Override
    protected boolean allowsWithdrawal(double total) {
        return true;
    }

    @Override
    protected double feeFor(double amount) {
        return withdrawalsThisMonth < FREE_WITHDRAWALS ? 0.00 : FEE;
    }

    @Override
    protected void recordWithdrawal() {
        withdrawalsThisMonth++;
    }
```

Compare these with week 7. None of them calls `super.withdraw` any more, and none of them repeats a check that `Account` already makes. In week 7 each subclass called the parent. Now the parent calls each subclass, at the moment it needs an answer.

### The version that cannot be written

Try the version of `TermDepositAccount` that crashed last week:

```java
    @Override
    public boolean withdraw(double amount) {
        throw new UnsupportedOperationException(
                "A term deposit cannot be withdrawn from.");
    }
```

```text
TermDepositAccount.java:23: error: withdraw(double) in TermDepositAccount cannot override withdraw(double) in Account
    public boolean withdraw(double amount) {
                   ^
  overridden method is final
```

Last week, keeping the promise depended on every subclass author reading the rules. Now the class that made the promise keeps it, and the compiler stops anyone who tries to change it.

### Running it

The console works exactly as before. Four transfers of 100 EUR out of Ada's current account: the first three are free, and the fourth costs the fee.

```text
> 3
From account number: AC-1001
To account number: AC-1003
Amount: 100
Sent 100.00 EUR.
```

Then a savings account that would drop below 100, and a term deposit:

```text
Savings account AC-1002: 2000.00 EUR did not allow that withdrawal.
Term deposit AC-1004: 5000.00 EUR did not allow that withdrawal.
```

And the list of customers afterwards:

```text
Customer C-1001 (Ada Lovelace): 2 account(s), 2099.50 EUR
    Current account AC-1001: 99.50 EUR (free withdrawals left: 0)
    Savings account AC-1002: 2000.00 EUR
Customer C-1002 (Alan Turing): 2 account(s), 7900.00 EUR
    Current account AC-1003: 2900.00 EUR (free withdrawals left: 3)
    Term deposit AC-1004: 5000.00 EUR
Customer C-1003 (Grace Hopper): 1 account(s), 1200.00 EUR
    Savings account AC-1005: 1200.00 EUR
Total on deposit: 11199.50 EUR
```

500 minus four times 100, minus one fee of 0.50, is 99.50. The behaviour is the same as week 7. What changed is where the rules live, and who is able to break them.

## Common mistakes

!!! mistake "Giving an abstract method a body"

    ```java
    protected abstract boolean allowsWithdrawal(double total) {
        return true;
    }
    ```

    ```text
    Account.java:151: error: abstract methods cannot have a body
    ```

    Decide which one you mean. If there is a sensible default, the method is a hook: drop `abstract` and keep the body, as `feeFor` does. If there is no answer that is right for every kind, drop the body and every subclass must answer.

!!! mistake "Making the answer private"

    ```java
    private boolean allowsWithdrawal(double total) {   // in SavingsAccount
    ```

    ```text
    SavingsAccount.java:20: error: allowsWithdrawal(double) in SavingsAccount cannot override allowsWithdrawal(double) in Account
      attempting to assign weaker access privileges; was protected
    ```

    An overriding method may be more visible than the parent's, never less. `Account` has to be able to call it, so it stays `protected`.

## The bigger picture

The JDK is full of abstract classes that work like `Account`. `java.io.InputStream` has one abstract method, `read()`, which reads a single byte. Everything else, reading a whole block of bytes, skipping ahead, closing, is written once on top of it. A file, a network connection and a zip archive each answer that one question in their own way.

`java.util.AbstractList` does the same for lists. Answer `get(int)` and `size()`, and you have a working list with `contains`, `indexOf`, a for-each loop and `equals`, all written once by the JDK. In Module 4 you will extend `javafx.application.Application`, an abstract class whose one abstract method, `start`, is where your window is built. You write that method, and JavaFX decides when to call it.

That last sentence describes every template method. The parent runs the procedure and calls you when it needs an answer. Programmers sometimes call this the Hollywood principle: *don't call us, we'll call you.*

??? note "When is an abstract class the wrong tool?"

    When the classes share no code and no fields, only a few method names. `Account`, `Customer` and `Bank` can all give a label and a balance, and nothing else about them is the same. Making them extend one abstract parent would claim that a customer is a kind of account, and it would use up the one parent each of them is allowed. The next lecture has the right tool for that case.

## Summary

- An abstract class cannot be created with `new`. It exists to be extended, and it can still have fields, constructors and ordinary methods.
- An abstract method is a question with no answer in the parent. Every concrete subclass must answer it, and the compiler checks.
- A template method is a `final` method that fixes the steps of a job and calls abstract methods and hooks for the parts that differ.
- A parent can say three different things about a method: you cannot change this (`final`), you must write this (`abstract`), and you may change this (an ordinary method with a default).

**Key terms:** abstract class, concrete class, abstract method, template method, hook, `final` method, `protected` method.

## Practice

**Quick checks.**

1.  Does `Account account = new SavingsAccount(500.00);` compile?
2.  Can an abstract class have a constructor? Who calls it?
3.  A current account holds 99.50 EUR and has no free withdrawals left. You withdraw 99.50. What does `withdraw` return, and does `withdrawalsThisMonth` change?
4.  Which methods of `Account` must a new subclass write, and which may it leave alone?

??? success "Answers"

    1.  Yes. The variable's declared type may be abstract. The object is a `SavingsAccount`, which is concrete.
    2.  Yes. Each subclass calls it with `super(...)` to build its `Account` part. Nobody else can.
    3.  `false`, because 99.50 plus the 0.50 fee is more than the balance. The counter does not change: `withdraw` returns before it reaches `recordWithdrawal`.
    4.  It must write its constructors and `allowsWithdrawal`. It may leave `feeFor`, `recordWithdrawal` and `applyMonthlyInterest` alone. It cannot change `withdraw` or `deposit`.

!!! verify "Coding exercise"

    The bank introduces a student account: no fees, no overdraft, and at most 200 EUR per withdrawal.

    1.  Add `STUDENT("Student account", 0.0010)` to `AccountType`, before `TERM_DEPOSIT`, and add the matching case to the switch in `Customer.openAccount`.
    2.  Write `StudentAccount extends Account` with its two constructors and nothing else. Read the compiler's message.
    3.  Add the one method it asks for. How many lines did the rule take? Which checks did you not have to write, and where are they?
    4.  Open a student account through the console and try a withdrawal of 250.

**Think about it.**

1.  `deposit` is `final`, but `applyMonthlyInterest` is not. Why is that the right choice for each?

    ??? success "Hint"

        Look for a subclass that overrides `applyMonthlyInterest` and see what it adds. Then imagine a subclass overriding `deposit`. What could it do that you would want to allow?

2.  In seminar 7, `Person.getRole()` returned `"Person"` as a placeholder, and `Student` and `Professor` each had their own `register` that differed only in the limit. Which of these would you make abstract, and which `final`?

    ??? success "Hint"

        Ask of each method what a person who is neither a student nor a professor would answer. Then ask which steps of registering must be the same for everyone.

## Next

`Account`, `Customer` and `Bank` can all tell you a label and a balance, and they share no parent. `Account` has already spent its one parent on being an account. Next session gives them a way to share a promise without sharing a family.

<div class="page-nav" markdown>
[Interfaces](interfaces.md){ .page-nav__next }
</div>
