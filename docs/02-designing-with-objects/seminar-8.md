# Seminar 8. Many kinds, one loop

<p class="meta"><span class="badge">2 hours</span><span class="badge">Week 8 seminar</span><span class="badge badge--accent">Follows: Abstract Classes, Interfaces</span></p>

By the end of this session `Person` cannot be created on its own, every kind of person registers through one method that no subclass can change, and classes with no common parent share two contracts and two orders.

This is the last seminar of Module 2. Start from your seminar 7 code.

<svg viewBox="0 0 480 96" role="img" xmlns="http://www.w3.org/2000/svg"><title>How the two hours are divided</title><desc>A horizontal bar split into four parts: thirty-five minutes finishing Person, thirty-five minutes on two contracts, thirty minutes on ordering, and twenty minutes to commit.</desc><rect x="20" y="30" width="125" height="34" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="82.5" y="52" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Person</text><text x="82.5" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">35 min</text><rect x="149" y="30" width="125" height="34" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="211.5" y="52" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Contracts</text><text x="211.5" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">35 min</text><rect x="278" y="30" width="107" height="34" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="331.5" y="52" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Order</text><text x="331.5" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">30 min</text><rect x="389" y="30" width="71" height="34" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="424.5" y="52" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Commit</text><text x="424.5" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">20</text></svg>

## Person, finished

Thirty-five minutes.

### No plain person

In seminar 7 you were told to leave `Person` a normal class: "there is no such thing as a person at this university who is neither a student nor a member of staff, and next week gives you a way to say so." This is the way.

```java
public abstract class Person {
```

Then replace the placeholder `getRole()` with a question that has no answer in `Person`:

```java
    public abstract String getRole();
```

Compile. Two things should happen.

1.  `Student` and `Professor` still compile, because both already override `getRole`.
2.  Any line that says `new Person(...)` stops compiling. For each one, decide which kind of person it really is and create that instead.

Now comment out `getRole` in `Professor` for a moment and compile again. Read the whole message, then put the method back. In seminar 7, what would a professor who forgot `getRole` have printed in your loop? Which do you prefer, that or this error?

### One way to register

Seminar 7 left this as *going further*. Now it is the main task. Today `Student` and `Professor` each override `register`, and each repeats the call to `super.register`. Turn that around, so that `Person` writes the steps and asks each subclass for its limit:

```java
    // In Person
    public final boolean register(Course course) {
        if (course == null || courses.contains(course)) {
            return false;
        }
        if (courses.size() >= maxCourses()) {
            return false;
        }
        courses.add(course);
        return true;
    }

    protected abstract int maxCourses();
```

```java
    // In Student
    @Override
    protected int maxCourses() {
        return level.getMaxCourses();
    }
```

`Professor` returns 4. Compile before you delete anything. The two old `register` overrides now fail with "overridden method is final". Read the message once, then delete both.

Now bring back `VisitingLecturer` from seminar 7. Its `register` threw an exception and crashed `registerForAll`. That version no longer compiles. Rewrite the class so that its only rule is a `maxCourses()` that returns 0, and run `registerForAll` over a student, a professor and a visiting lecturer.

Answer in writing:

1.  Last week, which class had to keep the promise "true or false, never a crash"? Which class keeps it now?
2.  Seminar 7 asked what `maxCourses()` in `Person` should return. What is the answer today?
3.  A visiting lecturer is given 0 courses. Is that a rule about professors, or a sign that `VisitingLecturer` should not extend `Professor` at all?

---

## Contracts

Thirty-five minutes.

### Credits

Three classes in your system can tell you a name and a number of credits. A `Course` has its own credits. A person has the credits of the courses they hold. A `University` has the total of every course it offers. A course is not a person, and a university is neither, so they cannot share a parent. They can share a contract:

```java
public interface HasCredits {

    String getLabel();

    int getCredits();
}
```

| Class | `getLabel()` | `getCredits()` |
|---|---|---|
| `Course` | `fullName()` | its own credits |
| `Person` | the id and the name | `totalCredits()` |
| `University` | its name | the total credits of every course it offers |

Implement it on `Person`, not on `Student` and `Professor` separately. An abstract class can sign a contract on behalf of all its subclasses, so both get it, and so will any kind of person somebody adds next year.

`Course` probably has a `getCredits()` already. Add `implements HasCredits` and `@Override`, and the existing method counts.

### The report

```java
    private static void printCredits(HasCredits item) {
        System.out.printf("%-40s %4d credits%n",
                item.getLabel(), item.getCredits());
    }
```

Build one `List<HasCredits>` with the university first, then every course, then every person, and print it with one loop that calls `printCredits`. No `instanceof`, no casts.

Suppose the university adds a `Programme`, a degree with its own credits. Which lines would change, and which would not?

### The teaching assistant, again

A teaching assistant is a doctoral student who also teaches a course. In seminar 7 it could not extend both `Student` and `Professor`. Decide what an assistant *is*, and give it that one parent:

```java
public class TeachingAssistant extends Student implements Teaches {
```

Then write down what the program needs from *anybody* who teaches:

```java
public interface Teaches {

    String getName();

    List<Course> getTaughtCourses();
}
```

`Professor` signs it too. Its courses are the courses it teaches, so `getTaughtCourses()` can return `getCourses()`. `TeachingAssistant` keeps a second, private list of the courses it teaches, with its own method to add one, and a limit of one.

Neither class has to write `getName()`. Both inherit it from `Person`, and an inherited method keeps the contract as well as one written in the class.

Finish with a teaching report: one `List<Teaches>` holding two professors and an assistant, and a loop that prints each name with the codes of the courses taught.

Read the class line of `TeachingAssistant` out loud as two sentences. One is about what it is, one about what it can do.

---

## Order

Thirty minutes.

### The natural order

People already have a field that tells them apart, the id. Use it as their natural order:

```java
public abstract class Person implements HasCredits, Comparable<Person> {
```

```java
    @Override
    public int compareTo(Person other) {
        return id.compareTo(other.id);
    }
```

Ids are unique, and `equals` compares ids, so `compareTo` returns zero exactly when `equals` returns `true`. This order needs no tiebreaker. Why did `Account` need one?

Sort a list of everybody with `Collections.sort` and print it. Professors come before students, because `"P"` comes before `"S"`. Is that an order anyone at the university would ask for? If not, it may be the right natural order and still the wrong one for a report, which is what comparators are for.

### A ranking

The dean wants students ranked by GPA, best first. That is an order somebody wants for a reason, so it goes in a class of its own:

```java
public class ByGpa implements Comparator<Student> {

    @Override
    public int compare(Student first, Student second) {
        int byGpa = Double.compare(second.getGpa(), first.getGpa());
        if (byGpa != 0) {
            return byGpa;
        }
        return first.getId().compareTo(second.getId());
    }
}
```

Use your own getter names. Then explain to the person next to you why `second` comes before `first` in the first comparison, and what would change if you swapped them.

### Break it

Each of these breaks the ranking in a different way. Predict what will happen, then run it.

1.  **Subtract.** Replace the first comparison with `(int) (second.getGpa() - first.getGpa())`. Give two students GPAs of 3.4 and 3.0, and rank them.
2.  **Drop the tiebreaker.** Go back to `Double.compare`, delete the tiebreaker, and give two students the same GPA. Then add this:

    ```java
    Set<Student> ranked = new TreeSet<>(new ByGpa());
    ranked.addAll(students);
    System.out.println(students.size() + " students, "
            + ranked.size() + " ranked");
    ```

    A `TreeSet` keeps itself in order using the comparator you give it, and it never holds two elements that compare as zero. Count the students, and write down where the missing one went and why. Put the tiebreaker back and run it again.

3.  **The usual list.**
    - `Collections.sort(courses)` on a `List<Course>`. Read the error. Should a course have a natural order? By what?
    - `new HasCredits()`
    - `getTaughtCourses()` in `TeachingAssistant` without `public`
    - `compareTo` of a person with itself

`BreakIt` scores zero.

---

## Commit

Twenty minutes. Commit, then go through the list below with the person next to you and show each other the code for every line.

```powershell
git add .
git commit -m "Week 8: abstract Person, HasCredits, Teaches, and two orders"
git push
```

## Before you leave

- [ ] `Person` is abstract, and `new Person(...)` appears nowhere
- [ ] `getRole` and `maxCourses` are abstract in `Person`
- [ ] `register` is `final` in `Person`, and neither subclass has its own
- [ ] `VisitingLecturer` refuses courses without throwing
- [ ] `HasCredits` on `Course`, `Person` and `University`, printed by one loop
- [ ] `TeachingAssistant extends Student implements Teaches`
- [ ] `Person` is `Comparable`, and `ByGpa` ranks students with a tiebreaker
- [ ] `BreakIt` scores zero

## Going further

**A hook.** Give `Person` an ordinary method with a default, `protected boolean accepts(Course course)`, which returns `true`, and have `register` call it before adding. Then pick a real rule and put it in one subclass by overriding `accepts`: for example, an undergraduate may not hold more than 30 credits at once. Which subclass did you touch, and which did you not?

**Courses in order.** Give `Course` a natural order, then write two comparators for it. Decide which order is natural and which are comparators, and write down the reason in one sentence each.

**Department.** If you built `Department` in seminar 7, make it `HasCredits`, with its credits as the total teaching load, and add it to the credits report. How many lines of the report changed?

<div class="page-nav" markdown>
[Back to the module](index.md){ .page-nav__next }
</div>
