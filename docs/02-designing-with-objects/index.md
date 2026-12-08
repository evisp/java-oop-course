# Designing with Objects

<p class="meta"><span class="badge">Weeks 5 to 8</span><span class="badge">Module 2 of 4</span><span class="badge">8 lectures, 4 seminars</span><span class="badge badge--accent">Sprint 1 demos 14 to 18 December</span></p>

Module 1 was about building one good object. Module 2 is about several objects working together: which class owns a job, when two objects count as the same, how to keep the parts of a program apart, and how to build new classes on existing ones.

Every week adds to the same bank from the lectures.

## What you will learn

-   Give each job to the class that holds the data it needs
-   Decide when two objects are equal, and keep `equals` and `hashCode` in step
-   Keep the rules in the model and the input and output in the console
-   Use an enum instead of strings for a fixed set of values
-   Build one class on another, and keep the promises the parent made
-   Use abstract classes and interfaces so one loop works for many kinds of object

## How each week works

-   **Lecture, two hours.** Two sessions, each with its own page, and code written live. The finished code is in the [lecture repository](https://github.com/evisp/java-oop-lectures), one folder per week.
-   **Seminar, two hours.** You add the week's ideas to your [university system](../01-objects-and-state/university-system.md).
-   **Slides.** One PDF per week, under each week below.
-   **Key Concepts.** Definitions, a concept map and quick checks for revision, on the [Key Concepts page for this module](../key-concepts/module-2.md).

<!-- =====================================================================
     RELEASING A WEEK ON THIS PAGE
     In that week's section, change "grid cards locked" to "grid cards",
     and replace each "Opens in week N." line with the link in the comment
     under it. Do this with the matching edits in mkdocs.yml.
     ===================================================================== -->

## Week 5. Objects working together

<div class="grid cards" markdown>

-   :material-bank-transfer:{ .lg .middle } **Object Collaboration: Responsibility and Delegation**

    ---

    Which class owns a rule that involves two objects, and how the others ask it for help.

    [:octicons-arrow-right-24: Lecture 1](working-together.md)

-   :material-equal:{ .lg .middle } **Object Equality: equals and hashCode**

    ---

    When two objects count as the same, and why `equals` and `hashCode` must agree.

    [:octicons-arrow-right-24: Lecture 2](telling-apart.md)

-   :material-laptop:{ .lg .middle } **Making them work together**

    ---

    Enrolment involves a student and a course. Decide which class owns that rule.

    [:octicons-arrow-right-24: Seminar](seminar-5.md)

-   :material-file-document-outline:{ .lg .middle } **Week 5 slides**

    ---

    A transfer between two accounts, and two objects that are one account.

    [:octicons-arrow-right-24: Download PDF](../assets/slides/week-05-objects-together.pdf)

</div>

## Week 6. One job per class

<div class="grid cards" markdown>

-   :material-scissors-cutting:{ .lg .middle } **The Single Responsibility Principle**

    ---

    One class, one reason to change. The bank decides; the console talks.

    [:octicons-arrow-right-24: Lecture 1](one-job.md)

-   :material-format-list-checks:{ .lg .middle } **Enumerations**

    ---

    A fixed set of values the compiler checks. Account types that carry their own data.

    [:octicons-arrow-right-24: Lecture 2](enums.md)

-   :material-laptop:{ .lg .middle } **Splitting what you built**

    ---

    Move the printing out of your model, and replace strings with an enum.

    [:octicons-arrow-right-24: Seminar](seminar-6.md)

-   :material-file-document-outline:{ .lg .middle } **Week 6 slides**

    ---

    One person doing every job, and an order slip with boxes to tick.

    [:octicons-arrow-right-24: Download PDF](../assets/slides/week-06-one-job-each.pdf)

</div>

## Week 7. Inheritance and polymorphism

<div class="grid cards" markdown>

-   :material-file-tree:{ .lg .middle } **Inheritance**

    ---

    Building one class on another: `extends`, `super` and overriding.

    [:octicons-arrow-right-24: Lecture 1](inheritance.md)

-   :material-shape-outline:{ .lg .middle } **Polymorphism**

    ---

    One call, many behaviours. The promise every subclass keeps, and when to hold an object instead of extending its class.

    [:octicons-arrow-right-24: Lecture 2](polymorphism.md)

-   :material-laptop:{ .lg .middle } **A family of things**

    ---

    Build `Student` and `Professor` on a shared `Person`, then write a subclass that breaks its callers.

    [:octicons-arrow-right-24: Seminar](seminar-7.md)

-   :material-file-document-outline:{ .lg .middle } **Week 7 slides**

    ---

    Three kinds of employee, a shop checkout, and the substitution test.

    [:octicons-arrow-right-24: Download PDF](../assets/slides/week-07-building-on-what-exists.pdf)

</div>

## Week 8. Abstract classes and interfaces

<div class="grid cards" markdown>

-   :material-shape-outline:{ .lg .middle } **Abstract Classes**

    ---

    A class nobody creates on its own, a question every subclass must answer, and steps the parent writes once.

    [:octicons-arrow-right-24: Lecture 1](abstract-classes.md)

-   :material-call-split:{ .lg .middle } **Interfaces**

    ---

    A contract that unrelated classes can share, and how Java knows which comes first when it sorts.

    [:octicons-arrow-right-24: Lecture 2](interfaces.md)

-   :material-laptop:{ .lg .middle } **Many kinds, one loop**

    ---

    Finish `Person`, give your classes two contracts, and rank students two ways.

    [:octicons-arrow-right-24: Seminar](seminar-8.md)

-   :material-file-document-outline:{ .lg .middle } **Week 8 slides**

    ---

    The payslip, the payment run, and the two orders.

    [:octicons-arrow-right-24: Download PDF](../assets/slides/week-08-gaps-and-contracts.pdf)

</div>

## The bank, week by week

<svg viewBox="0 0 520 170" role="img" xmlns="http://www.w3.org/2000/svg"><title>How the bank grows across Module 2</title><desc>Four panels in a row joined by arrows. In week five a Bank class appears above the customers and owns the transfer. In week six the model separates from a console class and an account type enum arrives. In week seven the single Account class becomes three subclasses. In week eight the parent becomes abstract and an interface cuts across unrelated classes.</desc><g font-family="JetBrains Mono, monospace" font-size="12" fill="var(--c-muted)"><text x="16" y="24">Week 5</text><text x="144" y="24">Week 6</text><text x="272" y="24">Week 7</text><text x="400" y="24">Week 8</text></g><g fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"><rect x="12" y="36" width="110" height="104" rx="8"/><rect x="140" y="36" width="110" height="104" rx="8"/><rect x="268" y="36" width="110" height="104" rx="8"/></g><rect x="396" y="36" width="110" height="104" rx="8" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><g stroke="var(--c-accent)" stroke-width="4" stroke-linecap="round"><line x1="28" y1="56" x2="76" y2="56"/><line x1="156" y1="56" x2="204" y2="56"/><line x1="284" y1="56" x2="332" y2="56"/><line x1="412" y1="56" x2="460" y2="56"/></g><g stroke="var(--c-border)" stroke-width="1.5"><line x1="28" y1="66" x2="106" y2="66"/><line x1="156" y1="66" x2="234" y2="66"/><line x1="284" y1="66" x2="362" y2="66"/><line x1="412" y1="66" x2="490" y2="66"/></g><g font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)"><text x="28" y="86">Bank</text><text x="28" y="102">transfer</text><text x="28" y="118">equals</text><text x="156" y="86">model</text><text x="156" y="102">console</text><text x="156" y="118">enum</text><text x="284" y="86">Checking</text><text x="284" y="102">Savings</text><text x="284" y="118">TermDeposit</text><text x="412" y="86">abstract</text><text x="412" y="102">interface</text><text x="412" y="118">one loop</text></g><g stroke="var(--c-muted)" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"><line x1="126" y1="88" x2="136" y2="88"/><polyline points="131,83 137,88 131,93"/><line x1="254" y1="88" x2="264" y2="88"/><polyline points="259,83 265,88 259,93"/><line x1="382" y1="88" x2="392" y2="88"/><polyline points="387,83 393,88 387,93"/></g></svg>

-   **Week 5.** A `Bank` class arrives to own transfers between accounts.
-   **Week 6.** The model and the console separate, and `AccountType` replaces strings.
-   **Week 7.** `Account` becomes the parent of three kinds of account.
-   **Week 8.** `Account` becomes abstract, and an interface joins classes that are not related.

## Sprint 1

Sprint 1 covers Modules 1 and 2. In a team of two to four, you build your own console application: classes that protect their data, a class hierarchy, collections of objects, an enum, and a menu kept apart from the model. Demos are in the week of 14 December.

[Read the Sprint 1 brief](../projects/sprint-1.md) and choose from the [project ideas](../projects/ideas.md).

<div class="page-nav" markdown>
[Week 5, Object Collaboration](working-together.md){ .page-nav__next }
</div>
