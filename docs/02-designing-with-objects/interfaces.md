# Interfaces

*A contract that unrelated classes can share*

<p class="meta"><span class="badge">50 minutes</span><span class="badge">Week 8, session 2</span><span class="badge badge--accent">Needs: Abstract Classes</span><a class="badge badge--link" href="https://github.com/evisp/java-oop-lectures/tree/main/week-08-abstraction">Lecture code</a></p>

**What you will learn**

- What an interface is, and how a class keeps a contract with code outside its own family
- Why a class has only one parent but can implement as many interfaces as it needs
- How to give objects an order: `Comparable` for the order a class knows itself, `Comparator` for any other

## The problem

The company from the last lecture pays more than its staff. At the end of each month the accountant also pays the office rent to the landlord, the electricity bill to the power company, and the invoice from the supplier who sold the company its laptops. For every payment she needs the same two things: who is paid, and how much.

The program has a loop over employees that prints those two columns. When the rent was added, somebody wrote a second loop, almost the same, for landlords. The power company got a third. Every new kind of payment means another copy.

Could `Landlord` extend `Employee`, so that the first loop takes him? Say the sentence out loud: *a landlord is an employee.* He would inherit an employee id, a tax line and a payslip, and payroll would hold back his income tax. Last week's substitution test fails before you reach the end of the sentence.

One parent causes a second problem. Grace is a contractor, so she belongs to the `Employee` family. She also sends invoices with a number and a due date, just like the laptop supplier, and the accounts team wants one list of everyone who sends invoices. Grace cannot join a second family. A class has one parent, and hers is taken.

Then comes a request about order. The accountant files the payments from smallest to largest, and when two are equal, the one with the lower reference number goes first. HR wants the same payments in alphabetical order on the notice board.

How can one loop handle things that share no family? And when Java sorts a list, how does it know what "first" means?

## Building the idea

### A contract instead of a family

The payment run does not care what each payee is. It needs one promise from each of them: *you can tell me who to pay and how much.*

<svg viewBox="0 0 520 246" role="img" xmlns="http://www.w3.org/2000/svg"><title>A payment run asking five different payees the same two questions</title><desc>A payment run box on the left asks every payment who is paid and how much. Arrows lead to five payees, each wearing a Payable tag: Ada Lovelace 2,400.00, Alan Turing 1,440.00 and Grace Hopper 2,500.00, who are employees, and the landlord 1,200.00 and the power company 310.00, who are not employees.</desc><rect x="16" y="80" width="132" height="72" rx="8" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="82" y="104" font-family="Source Serif 4, Georgia, serif" font-size="13.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Payment run</text><text x="82" y="123" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)" text-anchor="middle">for each payment:</text><text x="82" y="138" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-accent)" text-anchor="middle">who? how much?</text><path d="M148 116 C 200 116 200 30 240 30" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round"/><polyline points="232,25 240,30 232,35" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="246" y="22" width="50" height="16" rx="8" fill="var(--c-accent)" stroke="var(--c-accent)" stroke-width="1"/><text x="271.0" y="34" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-surface)" font-weight="700" text-anchor="middle">Payable</text><rect x="304" y="12" width="200" height="36" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="316" y="28" font-family="Source Serif 4, Georgia, serif" font-size="12" fill="var(--c-ink)" font-weight="700">Ada Lovelace</text><text x="316" y="41" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)">employee</text><text x="494" y="35" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-accent)" font-weight="700" text-anchor="end">2,400.00</text><path d="M148 116 C 200 116 200 72 240 72" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round"/><polyline points="232,67 240,72 232,77" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="246" y="64" width="50" height="16" rx="8" fill="var(--c-accent)" stroke="var(--c-accent)" stroke-width="1"/><text x="271.0" y="76" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-surface)" font-weight="700" text-anchor="middle">Payable</text><rect x="304" y="54" width="200" height="36" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="316" y="70" font-family="Source Serif 4, Georgia, serif" font-size="12" fill="var(--c-ink)" font-weight="700">Alan Turing</text><text x="316" y="83" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)">employee</text><text x="494" y="77" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-accent)" font-weight="700" text-anchor="end">1,440.00</text><path d="M148 116 C 200 116 200 114 240 114" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round"/><polyline points="232,109 240,114 232,119" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="246" y="106" width="50" height="16" rx="8" fill="var(--c-accent)" stroke="var(--c-accent)" stroke-width="1"/><text x="271.0" y="118" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-surface)" font-weight="700" text-anchor="middle">Payable</text><rect x="304" y="96" width="200" height="36" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="316" y="112" font-family="Source Serif 4, Georgia, serif" font-size="12" fill="var(--c-ink)" font-weight="700">Grace Hopper</text><text x="316" y="125" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)">employee</text><text x="494" y="119" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-accent)" font-weight="700" text-anchor="end">2,500.00</text><path d="M148 116 C 200 116 200 156 240 156" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round"/><polyline points="232,151 240,156 232,161" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="246" y="148" width="50" height="16" rx="8" fill="var(--c-accent)" stroke="var(--c-accent)" stroke-width="1"/><text x="271.0" y="160" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-surface)" font-weight="700" text-anchor="middle">Payable</text><rect x="304" y="138" width="200" height="36" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="316" y="154" font-family="Source Serif 4, Georgia, serif" font-size="12" fill="var(--c-ink)" font-weight="700">Landlord</text><text x="316" y="167" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)">not an employee</text><text x="494" y="161" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-accent)" font-weight="700" text-anchor="end">1,200.00</text><path d="M148 116 C 200 116 200 198 240 198" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round"/><polyline points="232,193 240,198 232,203" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="246" y="190" width="50" height="16" rx="8" fill="var(--c-accent)" stroke="var(--c-accent)" stroke-width="1"/><text x="271.0" y="202" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-surface)" font-weight="700" text-anchor="middle">Payable</text><rect x="304" y="180" width="200" height="36" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="316" y="196" font-family="Source Serif 4, Georgia, serif" font-size="12" fill="var(--c-ink)" font-weight="700">Power company</text><text x="316" y="209" font-family="Inter, sans-serif" font-size="9.5" fill="var(--c-muted)">not an employee</text><text x="494" y="203" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-accent)" font-weight="700" text-anchor="end">310.00</text><text x="16" y="236" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">One question for all five. Two of them are not employees at all.</text></svg>

A promise like that is a contract. It lists what may be asked and what will be answered, and says nothing about how each payee works out its answer. The landlord and the power company sign it. So do all three kinds of employee. The run is written against the contract only, so a new kind of payment next year joins without changing a line of the run.

This is last week's checkout again: one question, many answers. The difference is that the things answering no longer need a common parent.

### One family, many contracts

A family says what something is. A contract says what it can do for somebody. A class has one family, because a thing is one kind of thing. It can keep as many contracts as it has people to serve.

<svg viewBox="0 0 520 194" role="img" xmlns="http://www.w3.org/2000/svg"><title>Which contracts each payee keeps</title><desc>A grid with five columns: Ada, Alan and Grace, grouped as one family, Employee; and the landlord and the laptop supplier, who have no family. Two rows are contracts. Payable, answering who and how much, is ticked for all five. Sends invoices, answering invoice number and due date, is ticked only for Grace and the supplier.</desc><text x="292" y="22" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">one family: Employee</text><line x1="206" y1="30" x2="378" y2="30" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="206" y1="30" x2="206" y2="36" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="378" y1="30" x2="378" y2="36" stroke="var(--c-muted)" stroke-width="1.5"/><text x="458" y="22" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">no family</text><line x1="404" y1="30" x2="512" y2="30" stroke="var(--c-muted)" stroke-width="1.5" stroke-dasharray="3 3"/><text x="232" y="56" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Ada</text><text x="292" y="56" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Alan</text><text x="352" y="56" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Grace</text><text x="428" y="56" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Landlord</text><text x="488" y="56" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Supplier</text><rect x="16" y="70" width="496" height="42" rx="7" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.2"/><text x="28" y="88" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="700">Payable</text><text x="28" y="103" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">who? how much?</text><polyline points="226,91 230,95 238,86" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="286,91 290,95 298,86" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="346,91 350,95 358,86" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="422,91 426,95 434,86" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="482,91 486,95 494,86" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><rect x="16" y="120" width="496" height="42" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.2"/><text x="28" y="138" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="700">Sends invoices</text><text x="28" y="153" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">invoice number? due date?</text><line x1="227" y1="141" x2="237" y2="141" stroke="var(--c-border)" stroke-width="2"/><line x1="287" y1="141" x2="297" y2="141" stroke="var(--c-border)" stroke-width="2"/><polyline points="346,141 350,145 358,136" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><line x1="423" y1="141" x2="433" y2="141" stroke="var(--c-border)" stroke-width="2"/><polyline points="482,141 486,145 494,136" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><text x="16" y="184" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">Families are trees. Contracts cut across them.</text></svg>

Read Grace's column as three sentences: she is an employee, she can be paid, she sends invoices. One family and two contracts. The laptop supplier keeps the same two contracts and has no family at all.

The same shape outside the office:

- **A power socket.** A lamp, a kettle and a laptop charger share no maker, and all three fit the same socket.
- **USB-C.** A phone, a laptop and a pair of headphones each promise the same plug, whatever else they are.
- **A driving licence.** You, a bus driver and a taxi driver are very different people who can all answer the same question at a roadside check.

### Which comes first?

To sort a list, Java needs one question answered over and over, for any two items: *which of you comes first?* The answer is a number.

<svg viewBox="0 0 520 164" role="img" xmlns="http://www.w3.org/2000/svg"><title>What the number returned by a comparison means</title><desc>A number line. A negative result means a comes first, zero means the two take the same place, and a positive result means b comes first. Example: comparing Alan&#x27;s 1,440.00 with Ada&#x27;s 2,400.00 by amount gives a negative number, so Alan comes first.</desc><text x="16" y="22" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">compare(a, b) answers with a number. Only its sign matters.</text><line x1="44" y1="62" x2="476" y2="62" stroke="var(--c-muted)" stroke-width="1.5"/><text x="30" y="67" font-family="JetBrains Mono, monospace" font-size="15" fill="var(--c-muted)" text-anchor="middle">−</text><text x="490" y="67" font-family="JetBrains Mono, monospace" font-size="15" fill="var(--c-muted)" text-anchor="middle">+</text><line x1="260" y1="54" x2="260" y2="70" stroke="var(--c-ink)" stroke-width="2"/><circle cx="260" cy="62" r="4" fill="var(--c-accent)"/><text x="150" y="92" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-accent)" font-weight="700" text-anchor="middle">negative</text><text x="150" y="109" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)" text-anchor="middle">a comes first</text><text x="260" y="92" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-accent)" font-weight="700" text-anchor="middle">zero</text><text x="260" y="109" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)" text-anchor="middle">same place</text><text x="370" y="92" font-family="JetBrains Mono, monospace" font-size="11.5" fill="var(--c-accent)" font-weight="700" text-anchor="middle">positive</text><text x="370" y="109" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)" text-anchor="middle">b comes first</text><rect x="16" y="124" width="496" height="30" rx="6" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.2"/><text x="264" y="143" font-family="JetBrains Mono, monospace" font-size="10.5" fill="var(--c-ink)" text-anchor="middle">Alan 1,440.00 against Ada 2,400.00: negative, so Alan comes first</text></svg>

Who should answer it? There are two possibilities.

The payment can know its own usual order. For the accountant, payments go by amount, then by reference number. That order is part of what a payment is, and there is exactly one of it.

Every other order comes from outside. The notice board's alphabetical order is not a fact about payments. It is what HR wants this week, and next week the director may want them by due date. Each of those orders is a separate comparer, handed to the sort by whoever needs it.

<svg viewBox="0 0 520 260" role="img" xmlns="http://www.w3.org/2000/svg"><title>The same six payments in two orders</title><desc>Two lists of the same six payments. On the left, their own order: by amount, then by reference number. Power company 310.00, landlord 1,200.00, Alan Turing 1,440.00 with reference P-02, laptop supplier 1,440.00 with reference P-05, Ada Lovelace 2,400.00 and Grace Hopper 2,500.00. Alan and the supplier tie on amount, and the reference decides. On the right, the same payments sorted by name for the notice board.</desc><text x="16" y="24" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Its own order</text><text x="16" y="41" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">amount, then reference</text><text x="272" y="24" font-family="Source Serif 4, Georgia, serif" font-size="13" fill="var(--c-ink)" font-weight="700">Another order</text><text x="272" y="41" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)">by name, for the notice board</text><rect x="16" y="54" width="232" height="25" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="26" y="71" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">Power company</text><text x="132" y="71" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">P-07</text><text x="238" y="71" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="end">310.00</text><rect x="16" y="84" width="232" height="25" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="26" y="101" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">Landlord</text><text x="132" y="101" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">P-04</text><text x="238" y="101" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="end">1,200.00</text><rect x="16" y="114" width="232" height="25" rx="5" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="26" y="131" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">Alan Turing</text><text x="132" y="131" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-accent)" font-weight="700">P-02</text><text x="238" y="131" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="end">1,440.00</text><rect x="16" y="144" width="232" height="25" rx="5" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="1.5"/><text x="26" y="161" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">Laptop supplier</text><text x="132" y="161" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-accent)" font-weight="700">P-05</text><text x="238" y="161" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="end">1,440.00</text><rect x="16" y="174" width="232" height="25" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="26" y="191" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">Ada Lovelace</text><text x="132" y="191" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">P-01</text><text x="238" y="191" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="end">2,400.00</text><rect x="16" y="204" width="232" height="25" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="26" y="221" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">Grace Hopper</text><text x="132" y="221" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">P-03</text><text x="238" y="221" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="end">2,500.00</text><rect x="272" y="54" width="232" height="25" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="282" y="71" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">Ada Lovelace</text><text x="388" y="71" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">P-01</text><text x="494" y="71" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="end">2,400.00</text><rect x="272" y="84" width="232" height="25" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="282" y="101" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">Alan Turing</text><text x="388" y="101" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">P-02</text><text x="494" y="101" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="end">1,440.00</text><rect x="272" y="114" width="232" height="25" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="282" y="131" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">Grace Hopper</text><text x="388" y="131" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">P-03</text><text x="494" y="131" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="end">2,500.00</text><rect x="272" y="144" width="232" height="25" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="282" y="161" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">Landlord</text><text x="388" y="161" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">P-04</text><text x="494" y="161" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="end">1,200.00</text><rect x="272" y="174" width="232" height="25" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="282" y="191" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">Laptop supplier</text><text x="388" y="191" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">P-05</text><text x="494" y="191" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="end">1,440.00</text><rect x="272" y="204" width="232" height="25" rx="5" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1"/><text x="282" y="221" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)">Power company</text><text x="388" y="221" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">P-07</text><text x="494" y="221" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-ink)" text-anchor="end">310.00</text><text x="16" y="250" font-family="Inter, sans-serif" font-size="11" fill="var(--c-accent)">a tie at 1,440.00: the reference decides</text><text x="272" y="250" font-family="Inter, sans-serif" font-size="11" fill="var(--c-muted)">the same six payments, unchanged</text></svg>

Look at Alan and the laptop supplier. Both are paid 1,440.00. If the comparison stopped at the amount, it would answer zero, "same place", for two different payments. Some of the tools that keep things in order treat "same place" as "same payment" and keep only one of them. The reference number breaks the tie, so the answer is zero only when it really is the same payment.

## Naming it

!!! abstract "Definitions"

    **Interface.** A named set of methods that a class promises to provide, written with `interface` instead of `class`. It has no fields that hold state, and you cannot create an object of it. It is a type, so variables, parameters and lists can be declared with it.

    **`implements`.** How a class signs an interface. The compiler checks that the class provides every method in it, each one `public`. A class extends at most one class and implements any number of interfaces.

    **Natural ordering.** The one order a class defines for its own objects, by implementing `Comparable<T>` and its method `compareTo`. `Collections.sort(list)` uses it.

    **Comparator.** An object whose job is to compare two others, by implementing `Comparator<T>` and its method `compare`. It supplies an order from outside the class, and `list.sort(comparator)` uses it. A class has one natural order and can have any number of comparators.

    **Consistent with equals.** An ordering is consistent with equals when it returns zero exactly when `equals` returns `true`. A tiebreaker is usually what makes it so.

## In our bank

### Three classes, one question

At the end of week 7, three classes could tell you how much money they hold, under three different names: `getBalance` on `Account`, `getTotalBalance` on `Customer` and `getTotalDeposits` on `Bank`. A report that printed all of them needed a loop and a print statement for each.

Could they share a parent? A customer is not a kind of account, and a bank is not a kind of customer. That is the landlord again.

### The contract

```java
public interface HasBalance {

    String getLabel();

    double getBalance();
}
```

Two methods, no bodies, no fields. Neither method says `public` or `abstract`, because every method in an interface is both unless you say otherwise. The interface is the accountant's two questions, translated: what should I call you, and how much do you hold?

### Signing it

`Account` signs it in the class line you saw last time:

```java
public abstract class Account implements HasBalance, Comparable<Account> {
```

One parent, which is not written, so it is `Object`, as in week 7. Two contracts. The second one is for sorting, and it comes later in this lecture.

`Customer` signs it too:

```java
public class Customer implements HasBalance {
```

and provides both methods. `getTotalBalance` is renamed to `getBalance`, the name the contract asks for:

```java
    @Override
    public String getLabel() {
        return name + " (" + customerId + ")";
    }
```

```java
    @Override
    public double getBalance() {
        double total = 0;
        for (Account account : accounts) {
            total += account.getBalance();
        }
        return total;
    }
```

`@Override` works for interface methods as well. It asks the compiler to check that the contract really has a method with this name. `Bank` does the same: its label is its name, and `getTotalDeposits` becomes `getBalance`.

<svg viewBox="0 0 520 194" role="img" xmlns="http://www.w3.org/2000/svg"><title>Which contracts each class in the bank keeps</title><desc>A grid with five columns: CheckingAccount, SavingsAccount and TermDepositAccount, grouped as one family under Account; and Customer and Bank, which are not accounts. HasBalance, with getLabel and getBalance, is ticked for all five. Comparable of Account, with compareTo, is ticked for the three accounts only.</desc><text x="292" y="22" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">one family: Account</text><line x1="206" y1="30" x2="378" y2="30" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="206" y1="30" x2="206" y2="36" stroke="var(--c-muted)" stroke-width="1.5"/><line x1="378" y1="30" x2="378" y2="36" stroke="var(--c-muted)" stroke-width="1.5"/><text x="458" y="22" font-family="Inter, sans-serif" font-size="10.5" fill="var(--c-muted)" text-anchor="middle">not accounts</text><line x1="404" y1="30" x2="512" y2="30" stroke="var(--c-muted)" stroke-width="1.5" stroke-dasharray="3 3"/><text x="232" y="56" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Checking</text><text x="292" y="56" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Savings</text><text x="352" y="56" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Term</text><text x="428" y="56" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Customer</text><text x="488" y="56" font-family="Source Serif 4, Georgia, serif" font-size="11.5" fill="var(--c-ink)" font-weight="700" text-anchor="middle">Bank</text><rect x="16" y="70" width="496" height="42" rx="7" fill="var(--c-raised)" stroke="var(--c-border)" stroke-width="1.2"/><text x="28" y="88" font-family="JetBrains Mono, monospace" font-size="12" fill="var(--c-ink)" font-weight="700">HasBalance</text><text x="28" y="103" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">getLabel(), getBalance()</text><polyline points="226,91 230,95 238,86" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="286,91 290,95 298,86" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="346,91 350,95 358,86" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="422,91 426,95 434,86" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="482,91 486,95 494,86" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><rect x="16" y="120" width="496" height="42" rx="7" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="1.2"/><text x="28" y="138" font-family="JetBrains Mono, monospace" font-size="12" fill="var(--c-ink)" font-weight="700">Comparable&lt;Account&gt;</text><text x="28" y="153" font-family="JetBrains Mono, monospace" font-size="9.5" fill="var(--c-muted)">compareTo(other)</text><polyline points="226,141 230,145 238,136" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="286,141 290,145 298,136" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="346,141 350,145 358,136" fill="none" stroke="var(--c-accent)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><line x1="423" y1="141" x2="433" y2="141" stroke="var(--c-border)" stroke-width="2"/><line x1="483" y1="141" x2="493" y2="141" stroke="var(--c-border)" stroke-width="2"/><text x="16" y="184" font-family="Inter, sans-serif" font-size="12" fill="var(--c-muted)">The payments again: one family, and contracts across it.</text></svg>

### One method for all three

Option 7 in the console prints a balance summary. It puts the bank, every customer and every account into one list, and prints the list with one method:

```java
    private void balanceSummary() {
        List<HasBalance> items = new ArrayList<>();
        items.add(bank);
        for (Customer customer : bank.getCustomers()) {
            items.add(customer);
            items.addAll(customer.getAccounts());
        }
        for (HasBalance item : items) {
            printBalance(item);
        }
    }

    private void printBalance(HasBalance item) {
        System.out.printf("%-28s %10.2f EUR%n",
                item.getLabel(), item.getBalance());
    }
```

After the four transfers from the last lecture:

```text
Bank of Tirana                 11199.50 EUR
Ada Lovelace (C-1001)           2099.50 EUR
Current account AC-1001           99.50 EUR
Savings account AC-1002         2000.00 EUR
Alan Turing (C-1002)            7900.00 EUR
Current account AC-1003         2900.00 EUR
Term deposit AC-1004            5000.00 EUR
Grace Hopper (C-1003)           1200.00 EUR
Savings account AC-1005         1200.00 EUR
```

`printBalance` has two lines and no idea what it was handed. Its parameter is declared as `HasBalance`, so it may ask only what the contract promises, and each object answers in its own way. That is the declared type and the actual class from week 7, without a shared parent.

### You have used one since week 4

In week 4 you wrote this, and were asked what you bought by writing `List` on the left:

```java
List<Account> accounts = new ArrayList<>();
```

`List` is an interface, and `ArrayList` is one class that implements it. Every method you write against `List` works with an `ArrayList`, a `LinkedList`, or any other class that signs the same contract. The variable promises only what the contract promises, so the class on the right can change without anything on the left noticing.

### The natural order

The accountant's files go from smallest to largest. Accounts do the same. `Account` signs `Comparable<Account>`, which has one method:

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

`Double.compare` returns the number from the figure above: negative, zero or positive. When two accounts hold the same money, the account numbers break the tie, the same way the reference numbers did for Alan and the laptop supplier. `String` is `Comparable` too, so `"AC-1002"` comes before `"AC-1005"`. Now `compareTo` returns zero only for the same account, which is exactly when `equals` says `true`.

With that one method in place, the console sorts with a single line:

```java
    private void accountsByBalance() {
        List<Account> accounts = bank.getAllAccounts();
        Collections.sort(accounts);
        printAccounts(accounts);
    }
```

`getAllAccounts` builds a new list each time, so sorting it does not rearrange any customer's accounts. Option 5:

```text
Current account AC-1001: 99.50 EUR (free withdrawals left: 0)
Savings account AC-1005: 1200.00 EUR
Savings account AC-1002: 2000.00 EUR
Current account AC-1003: 2900.00 EUR (free withdrawals left: 3)
Term deposit AC-1004: 5000.00 EUR
```

### Another order

A bank clerk looking for an account wants them by number. That is the notice board: an order that is useful to somebody, and not part of what an account is. It goes in a class of its own:

```java
public class ByAccountNumber implements Comparator<Account> {

    @Override
    public int compare(Account first, Account second) {
        return first.getAccountNumber().compareTo(second.getAccountNumber());
    }
}
```

```java
    private void accountsByNumber() {
        List<Account> accounts = bank.getAllAccounts();
        accounts.sort(new ByAccountNumber());
        printAccounts(accounts);
    }
```

Option 6:

```text
Current account AC-1001: 99.50 EUR (free withdrawals left: 0)
Savings account AC-1002: 2000.00 EUR
Current account AC-1003: 2900.00 EUR (free withdrawals left: 3)
Term deposit AC-1004: 5000.00 EUR
Savings account AC-1005: 1200.00 EUR
```

`Comparator` is an interface too, one that Java wrote. A whole class for one line of comparison feels heavy, and in week 12 lambdas will shorten it to a single line. The idea will not change: an order handed to the sort from outside.

| | `Comparable<Account>` | `Comparator<Account>` |
|---|---|---|
| Written in | `Account` itself | a separate class |
| Method | `compareTo(other)` | `compare(first, second)` |
| How many | one per class | as many as you need |
| Used by | `Collections.sort(list)` | `list.sort(new ByAccountNumber())` |

### Abstract class or interface?

`Account` is now both: an abstract class that its three kinds extend, and a class that keeps two contracts. Each tool answers a different question.

| | Abstract class | Interface |
|---|---|---|
| Fields that hold state | yes | no |
| Constructors | yes | no |
| Code it hands to the classes that use it | yes | only `default` methods (see the note below) |
| How many a class can have | one | as many as it needs |
| Reads as | *is a* | *can* |

Use an abstract class when several classes are kinds of one thing and share fields and code. Use an interface when classes that are different kinds of thing must answer the same questions.

## Common mistakes

!!! mistake "Implementing an interface method without `public`"

    ```java
    String getLabel() {   // in Customer
    ```

    ```text
    Customer.java:49: error: getLabel() in Customer cannot implement getLabel() in HasBalance
        String getLabel() {
               ^
      attempting to assign weaker access privileges; was public
    ```

    The interface does not write `public`, but its methods are public anyway. A class that implements one must keep it public.

!!! mistake "Comparing by subtracting"

    ```java
    public int compareTo(Account other) {
        return (int) (balance - other.balance);
    }
    ```

    It looks shorter, it compiles, and it is wrong. Start the console fresh, move 500.40 from AC-1003 to AC-1005, so that AC-1003 holds 1999.60, and sort:

    ```text
    Savings account AC-1005: 1700.40 EUR
    Savings account AC-1002: 2000.00 EUR
    Current account AC-1003: 1999.60 EUR (free withdrawals left: 2)
    ```

    The difference is 0.40. Casting to `int` throws away the fraction, so the answer is 0, "same place", and the two accounts stay in whatever order they happened to be in. Use `Double.compare` or `Integer.compare`, and add a tiebreaker.

## The bigger picture

Java's own library is built on contracts like these. `String`, `Integer` and `LocalDate` all implement `Comparable`, which is why a list of names sorts with no extra code from you. `Iterable` is the contract behind the for-each loop: any class that signs it can stand after the colon in `for (Account account : accounts)`.

The habit you started in week 4, writing `List` on the left, has a name. *Design Patterns*, the same book as last lecture's template method, puts it as *program to an interface, not an implementation*. Code that depends on a contract keeps working when the class behind it is replaced.

Good contracts are small. `Comparable` has one method and `HasBalance` has two, so they are easy to keep. A class that signs a contract must provide every method in it, so a contract with twenty methods is a heavy promise that few classes can make honestly. Robert C. Martin calls this the interface segregation principle, the I in SOLID. You met the S, single responsibility, in week 6.

??? note "Can an interface contain code?"

    Since Java 8, yes, in a limited way. An interface may have `default` methods, which have a body and use the interface's other methods. `Comparator` has one called `reversed()`, so `accounts.sort(new ByAccountNumber().reversed())` sorts from the highest number down, and `ByAccountNumber` never had to write it. An interface still has no fields that hold state, and you still cannot create one with `new`.

## Summary

- An interface is a contract: a set of methods a class promises to provide, with no state of its own.
- A class extends one class and implements as many interfaces as it needs. The family says what it is; the contracts say what it can do.
- Code written against an interface works with every class that implements it, whatever family that class belongs to.
- `Comparable` gives a class its one natural order. A `Comparator` supplies any other order from outside. Both answer with a negative number, zero or a positive number, and a tiebreaker keeps zero for the same object only.

**Key terms:** interface, `implements`, contract, `Comparable`, `compareTo`, natural ordering, `Comparator`, consistent with equals.

## Practice

**Quick checks.**

1.  Does `HasBalance item = new HasBalance();` compile?
2.  `HasBalance item = ada;`, where `ada` is a `Customer`. Can you then call `item.getAccounts()`?
3.  Does `Collections.sort(bank.getCustomers());` compile?
4.  Two accounts each hold 500.00 EUR, AC-1001 and AC-1007. Is `first.compareTo(second)` negative, zero or positive?

??? success "Answers"

    1.  No: "HasBalance is abstract; cannot be instantiated". An interface is a contract, and nothing has signed it yet.
    2.  No. The declared type is `HasBalance`, and the contract has only `getLabel` and `getBalance`. The object is still a `Customer`, but the variable cannot see that.
    3.  No: "no suitable method found for sort(List<Customer>)". `Customer` does not implement `Comparable`, so Java does not know what "first" means for customers.
    4.  Negative. The balances tie, so the account numbers decide, and `"AC-1001"` comes before `"AC-1007"`.

!!! verify "Coding exercise"

    The clerk wants accounts grouped by type: current accounts first, then savings, then term deposits, each group in account number order.

    1.  Write `ByType implements Comparator<Account>`. Compare the types first, and use the account numbers to break the tie.
    2.  Add option 8, *Accounts by type*, to `BankConsole`.
    3.  You compared two `AccountType` values without writing a `compareTo` for them. Where did it come from, and what order does it use?

**Think about it.**

1.  Should `Customer` have a natural order? If so, by name or by id? Defend your answer.

    ??? success "Hint"

        Look at `setName`. Then think about two customers with the same name, and what "consistent with equals" asks of `compareTo`.

2.  In seminar 7, a teaching assistant could not extend both `Student` and `Professor`. With interfaces, how would you write one?

    ??? success "Hint"

        Decide what a teaching assistant *is*, and make that the one parent. Then list what the program asks of anyone who teaches, and make that a contract that both `Professor` and the assistant can sign.

## Next

This closes Module 2. In week 5 objects learned to work together, in week 6 each class got one job, in week 7 classes were built on other classes, and this week a parent learned to leave gaps and unrelated classes learned to share a promise. Module 3 opens with the thing the broken term deposit did in week 7, throwing an exception, and asks when that is the right thing to do.

<div class="page-nav" markdown>
[Back to the module](index.md){ .page-nav__next }
</div>
