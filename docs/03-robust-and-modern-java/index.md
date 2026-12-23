# Robust and Modern Java

<p class="meta"><span class="badge">Weeks 9 to 12</span><span class="badge">Module 3 of 4</span><span class="badge">8 lectures, 4 seminars</span><span class="badge badge--accent">Part of Sprint 2</span></p>

Module 2 was about designing classes that work together. Module 3 is about what real programs need on top of a good design: they fail with a clear message, keep their data when they close, use the right collection for the job, say more with less code, and come with tests that show they work.

Every week adds to the same bank from the lectures.

## What you will learn

-   Throw and catch exceptions, and write your own for the rules of your program
-   Save data to text and binary files, and load it back
-   Choose between a list, a map and a set, and know what each one costs
-   Write a lambda, and use streams to filter, transform and summarise data
-   Write unit tests with JUnit for the rules your program depends on

## How each week works

-   **Lecture, two hours.** Two sessions, each with its own page, and code written live. The finished code is in the [lecture repository](https://github.com/evisp/java-oop-lectures), one folder per week.
-   **Seminar, two hours.** You add the week's ideas to your [university system](../01-objects-and-state/university-system.md).
-   **Slides.** One PDF per week, under each week below.
-   **Key Concepts.** Definitions, a concept map and quick checks for revision, on the [Key Concepts page for this module](../key-concepts/module-3.md).

<!-- =====================================================================
     RELEASING A WEEK ON THIS PAGE
     In that week's section, change "grid cards locked" to "grid cards",
     and replace each "Opens in week N." line with the link in the comment
     under it. Do this with the matching edits in mkdocs.yml.
     ===================================================================== -->

## Week 9. Exceptions and files

<div class="grid cards" markdown>

-   :material-alert-octagon-outline:{ .lg .middle } **Exceptions**

    ---

    Failing with a clear message instead of crashing, and making your own exceptions for the rules of your program.

    [:octicons-arrow-right-24: Lecture 1](exceptions.md)

-   :material-file-download-outline:{ .lg .middle } **Files**

    ---

    Saving data and loading it back, as text you can read and as binary data a program reads quickly.

    [:octicons-arrow-right-24: Lecture 2](files.md)

-   :material-laptop:{ .lg .middle } **Surviving a restart**

    ---

    Save the university to a file, load it back, and handle every way that can go wrong.

    [:octicons-arrow-right-24: Seminar](seminar-9.md)

-   :material-file-document-outline:{ .lg .middle } **Week 9 slides**

    ---

    The concepts of the week, for revision.

    [:octicons-arrow-right-24: Download PDF](../assets/slides/week-09-when-things-go-wrong.pdf)

</div>

## Week 10. Maps and sets

<div class="grid cards locked" markdown>

-   :material-key-variant:{ .lg .middle } **Maps and Sets**

    ---

    Finding a value by its key without searching, and keeping only one of each.

    Opens in week 10.
    <!-- [:octicons-arrow-right-24: Lecture 1](maps-and-sets.md) -->

-   :material-sort-ascending:{ .lg .middle } **Ordered Collections**

    ---

    Sorted maps and sets, and a short look at stacks and queues.

    Opens in week 10.
    <!-- [:octicons-arrow-right-24: Lecture 2](ordered-collections.md) -->

-   :material-laptop:{ .lg .middle } **The right collection**

    ---

    Replace lists with maps and sets where they fit, and say why.

    Opens in week 10.
    <!-- [:octicons-arrow-right-24: Seminar](seminar-10.md) -->

-   :material-file-document-outline:{ .lg .middle } **Week 10 slides**

    ---

    The concepts of the week, for revision.

    Opens in week 10.

</div>

## Week 11. Lambdas and streams

<div class="grid cards locked" markdown>

-   :material-lambda:{ .lg .middle } **Lambdas**

    ---

    A function as a value: a comparator in one line instead of a class.

    Opens in week 11.
    <!-- [:octicons-arrow-right-24: Lecture 1](lambdas.md) -->

-   :material-waves:{ .lg .middle } **Streams**

    ---

    Filtering, transforming and adding up a collection by describing the result.

    Opens in week 11.
    <!-- [:octicons-arrow-right-24: Lecture 2](streams.md) -->

-   :material-laptop:{ .lg .middle } **The short version**

    ---

    Rewrite your loops and reports, and decide where the short version reads worse.

    Opens in week 11.
    <!-- [:octicons-arrow-right-24: Seminar](seminar-11.md) -->

-   :material-file-document-outline:{ .lg .middle } **Week 11 slides**

    ---

    The concepts of the week, for revision.

    Opens in week 11.

</div>

## Week 12. Unit testing

<div class="grid cards locked" markdown>

-   :material-test-tube:{ .lg .middle } **Unit Testing**

    ---

    Proving a rule works with JUnit, before you claim that it does.

    Opens in week 12.
    <!-- [:octicons-arrow-right-24: Lecture 1](unit-testing.md) -->

-   :material-target:{ .lg .middle } **Test Design**

    ---

    What is worth testing: edge cases, failures, and one behaviour per test.

    Opens in week 12.
    <!-- [:octicons-arrow-right-24: Lecture 2](test-design.md) -->

-   :material-laptop:{ .lg .middle } **Tests for your own code**

    ---

    Write the tests for the rules of your university system.

    Opens in week 12.
    <!-- [:octicons-arrow-right-24: Seminar](seminar-12.md) -->

-   :material-file-document-outline:{ .lg .middle } **Week 12 slides**

    ---

    The concepts of the week, for revision.

    Opens in week 12.

</div>

## Sprint 2

Sprint 2 continues the program your team built for Sprint 1. Each week of this module adds something your project needs: clear errors, saved data, the right collections, shorter code where it reads better, and tests. The full brief opens after Sprint 1 is graded.
