# Seminar 10. The right collection

<p class="meta"><span class="badge">2 hours</span><span class="badge">Week 10 seminar</span><span class="badge badge--accent">Follows: Maps and Sets, Ordered Collections</span></p>

By the end of this session, the university finds students and courses by key, nobody can be enrolled on a course twice, a full course has a waiting list that gives free places out in turn, and a report prints in order.

Start from your seminar 9 code. Keep the lecture code for week 10 open next to it: `Bank` shows every collection you use today.

<svg viewBox="0 0 480 96" role="img" xmlns="http://www.w3.org/2000/svg"><title>How the two hours are divided</title><desc>A horizontal bar in five parts: thirty minutes finding by key, twenty-five minutes on sets, thirty-five minutes on the waiting list, fifteen minutes on a report in order, and fifteen minutes to commit.</desc><rect x="20" y="30" width="106" height="34" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="73.0" y="52" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Find by key</text><text x="73.0" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">30 min</text><rect x="130" y="30" width="88" height="34" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="174.0" y="52" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Only once</text><text x="174.0" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">25 min</text><rect x="222" y="30" width="124" height="34" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="284.0" y="52" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Waiting list</text><text x="284.0" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">35 min</text><rect x="350" y="30" width="53" height="34" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="376.5" y="52" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Report</text><text x="376.5" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">15 min</text><rect x="407" y="30" width="53" height="34" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="433.5" y="52" font-family="Inter, sans-serif" font-size="11.5" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Commit</text><text x="433.5" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">15</text></svg>

## Find by key

Thirty minutes.

`University` keeps its students and its courses in lists, and `requireStudent` and `requireCourse` walk through them. Both are searched by an id or a code, and nothing else, which is the job of a map.

### Two maps

Replace the two lists:

```java
    private final Map<String, Student> students = new LinkedHashMap<>();
    private final Map<String, Course> courses = new TreeMap<>();
```

The key is the id or the code. The two maps are different on purpose:

- **Students** in a `LinkedHashMap`, so they are listed in the order they joined, as before.
- **Courses** in a `TreeMap`, so they are listed by code, `CS101` before `CS201`, whatever order they were added in.

If you have professors in a list of their own, they get a map too. Choose its kind and write the reason in a comment above the field.

Then change every method that used the lists:

- `requireStudent` and `requireCourse` become one `get` and a check for `null`.
- `addCourse` refuses a code that is already there. Use `containsKey`, and keep the refusal you chose in seminar 9.
- `getStudents()` and `getCourses()` return `List.copyOf(...values())`, so callers still get a list they cannot change.

Run the program. Load the saved university, list everything, import `courses.csv` again, and enrol someone.

Answer in writing:

1.  How many lines outside `University` did you change? Why so few?
2.  Courses now come out in a different order than before. Which one, and which line decides it?
3.  What would `courses.put(code, course)` do for a code that is already in the map, if `addCourse` did not check first?

---

## Only once

Twenty-five minutes.

Since seminar 5, the check for *already enrolled* reads through a list. A set answers it in one step, and cannot hold a duplicate in the first place.

### Two sets

In `Person`, the courses become a set:

```java
    private final Set<Course> courses = new LinkedHashSet<>();
```

In `Course`, the students it holds become a `Set<Student>` in the same way. `LinkedHashSet` keeps the order of insertion, so every list you print looks the same as before.

`add` now tells you whether the course was new. Use its answer in `register` instead of a separate `contains`. Keep the order of the other checks: the limit is still checked before anything is added.

`getCourses()` returns `List.copyOf(courses)`. Do not use `Set.copyOf` here: it makes a set with no promised order.

A set relies on `equals` and `hashCode`. Check that `Course` and `Student` still override both, on the code and on the id, as you wrote them in seminar 5.

Print the two counts from seminar 5, `enrolmentsFromStudents()` and `enrolmentsFromCourses()`, after a few enrolments and withdrawals. They must still agree.

### Break it

Each of these shows what the contract is for. Predict, then run.

1.  Remove `hashCode` from `Course`, and keep `equals`. In `UniversityApp`, make a second `Course` object with the same code as one of Ada's courses. Print `ada.getCourses().contains(copy)`, then `new HashSet<>(ada.getCourses()).contains(copy)`. Why do the two answers differ? Put `hashCode` back.
2.  Change the students' map to a `HashMap` and list the students. What order do you get? Change it back.
3.  Change the courses' map to a `LinkedHashMap` and import `courses.csv`. What order do you get now?

---

## The waiting list

Thirty-five minutes.

In seminar 9, `enrol` on a full course throws `CourseFullException`, and the student goes away. Now the student can wait in line, and the next free place goes to whoever has waited longest.

### A queue in Course

```java
    private final Queue<Student> waitingList = new ArrayDeque<>();
```

`Course` gets methods to add a student at the back of the list, to take the first one from the front, and to return a copy of the list in order. Use `offer`, `poll` and `List.copyOf`.

### Joining

Add to `University`:

```java
    public void joinWaitingList(String studentId, String courseCode)
            throws UniversityException
```

It refuses, with a `RegistrationRefusedException` and a clear message, when:

- the course still has free places: the student should enrol instead
- the student is already enrolled on the course
- the student is already on the waiting list

In the console, when `enrol` throws `CourseFullException`, ask *Join the waiting list? (y/n)*. On `y`, call `joinWaitingList` and print the student's place in the line.

### Giving the place away

`withdraw` frees a place. After it has removed the student from both sides, it gives the place to the waiting list, in a private method of `University`:

1.  Take the first student from the waiting list with `poll`.
2.  Try to enrol them with your own `enrol`, so every rule still applies.
3.  If `enrol` refuses, for example because that student has reached their course limit since they joined, the student leaves the list, and the next one is tried.
4.  Stop when somebody is enrolled, or the list is empty.

Write one sentence in a comment above the method: why is this `University`'s job, and not `Course`'s? You met this question in seminar 5.

In the console, print the course after every withdrawal: its students, its free places, and its waiting list in order.

### Check it

Add a course with two places, `CS450 Distributed Systems`, to your seed data. Take four students, A, B, C and D, then:

1.  Enrol A and B. The course is full.
2.  C tries to enrol, is refused, and joins the waiting list. Then D does the same.
3.  A withdraws. C moves in. The waiting list holds only D.
4.  Enrol D on courses until D has reached their limit.
5.  B withdraws. D is first in line, but `enrol` refuses: D leaves the list. CS450 holds C and has one free place.

After every step, the two counts from seminar 5 still agree.

Step 5 is a decision, and the instructions above made it for you: a student who cannot take the place loses their spot in line. Write down one reason for this rule, and one for keeping D on the list instead.

---

## A report in order

Fifteen minutes.

Add to `University`:

```java
    public Map<Integer, Integer> studentsPerYear()
```

It counts the students by the year they enrolled, with the counting pattern from the lecture: `getOrDefault`, add one, `put`. Use a `TreeMap`, so the years come out in order.

Add a console option that prints one line per year, by looping over `entrySet()`:

```text
2023     4
2024     7
2025    12
```

Your numbers depend on your seed data and on what you imported.

---

## Commit

Fifteen minutes. Commit, then go through the list below with the person next to you.

```powershell
git add .
git commit -m "Week 10: maps for students and courses, sets, a waiting list"
git push
```

## Before you leave

- [ ] Students and courses are found with one `get`, and `requireStudent` never returns `null`
- [ ] Courses are listed by code, students in the order they joined
- [ ] `register` uses the answer of `add`, and nobody can be enrolled twice
- [ ] `Course` and `Student` override both `equals` and `hashCode`
- [ ] A full course has a waiting list, and a withdrawal gives the place to the first student who can take it
- [ ] The CS450 check ends with C enrolled, one free place, and an empty waiting list
- [ ] The two enrolment counts agree after every step

## Going further

**Save the waiting lists.** Add `WAITING,CS450,S-1004` lines to `university.csv`. Where in the file must they go, and in what order, so that loading rebuilds every list exactly?

**Undo.** Keep a stack of the last enrolments and withdrawals, and add *Undo the last change* to the console. What should happen when the undo itself is refused?

**Seniors first.** Replace the waiting list's `ArrayDeque` with a `PriorityQueue` that gives the place to the student who enrolled at the university earliest. What must you give the `PriorityQueue` so it knows what *earliest* means?

<div class="page-nav" markdown>
[Back to the module](index.md){ .page-nav__next }
</div>
