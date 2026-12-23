# Seminar 9. Surviving a restart

<p class="meta"><span class="badge">2 hours</span><span class="badge">Week 9 seminar</span><span class="badge badge--accent">Follows: Exceptions, Files</span></p>

By the end of this session, `enrol` says why it refuses, the university is saved to a file and loaded again when the program starts, and you can import a list of courses that contains mistakes.

Start from your seminar 8 code. Keep the lecture code for week 9 open next to it: `BankStorage` and the bank's exceptions are the model for everything you write today.

<svg viewBox="0 0 480 96" role="img" xmlns="http://www.w3.org/2000/svg"><title>How the two hours are divided</title><desc>A horizontal bar in four parts: thirty-five minutes on refusals, forty minutes on saving and loading, thirty minutes on importing a file, and fifteen minutes to commit.</desc><rect x="20" y="30" width="125" height="34" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="82.5" y="52" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Refusals</text><text x="82.5" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">35 min</text><rect x="149" y="30" width="143" height="34" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="220.5" y="52" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Save and load</text><text x="220.5" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">40 min</text><rect x="296" y="30" width="107" height="34" rx="6" fill="var(--c-raised)" stroke="var(--c-accent)" stroke-width="2"/><text x="349.5" y="52" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Import</text><text x="349.5" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">30 min</text><rect x="407" y="30" width="54" height="34" rx="6" fill="var(--c-surface)" stroke="var(--c-border)" stroke-width="2"/><text x="434.0" y="52" font-family="Inter, sans-serif" font-size="12" fill="var(--c-ink)" font-weight="600" text-anchor="middle">Commit</text><text x="434.0" y="80" font-family="JetBrains Mono, monospace" font-size="11" fill="var(--c-muted)" text-anchor="middle">15</text></svg>

## Refusals that say why

Thirty-five minutes.

In seminar 5, `University.enrol` returned `false` when the student or the course did not exist, when the student was already enrolled, when the student had reached their limit, and when the course was full. The console could only say *that did not work*.

### The exceptions

One checked parent for every refusal the university expects:

```java
public class UniversityException extends Exception {

    private static final long serialVersionUID = 1L;

    public UniversityException(String message) {
        super(message);
    }
}
```

Then one subclass for each kind of refusal:

- **`StudentNotFoundException`**: no student has this id. *There is no student S-1099.*
- **`CourseNotFoundException`**: no course has this code. *There is no course CS999.*
- **`CourseFullException`**: the course has no places left. *CS201 is full: 90 of 90 places taken.*
- **`RegistrationRefusedException`**: the student is already enrolled, or at the course limit. *Ada Lovelace already has 6 courses, the most for an undergraduate.*

`CourseFullException` keeps the course code and its capacity in fields, with getters, so the console can use them. The others need only a message.

### `enrol` throws

Change the header:

```java
    public void enrol(String studentId, String courseCode)
            throws UniversityException
```

Add `requireStudent` and `requireCourse` to `University`, on the model of `Bank.requireAccount`: they return the object or throw, and never return `null`.

Keep the order of the checks from seminar 5. Every `return false` becomes a `throw` of the right exception, and the last step, which updates both sides, stays last. A method that throws halfway must leave nothing half-changed.

`register` in `Person` is `final` since seminar 8 and returns `false` at the limit. Decide whether it should throw `RegistrationRefusedException` too, or whether `enrol` checks the limit before calling it. Write down your choice in one sentence.

### The console catches

In `UniversityConsole`, the enrol option asks the university and reports what it says. The most specific `catch` comes first:

```java
        try {
            university.enrol(studentId, courseCode);
            System.out.println("Enrolled.");
        } catch (CourseFullException e) {
            ...
        } catch (UniversityException e) {
            System.out.println(e.getMessage());
        }
```

For a full course, print the message and one more line that uses the exception's fields, for example *Try a course with free places.*

Answer in writing:

1.  Where did the `null` checks go, and why can the console no longer forget one?
2.  Which class catches the exceptions, and why not `University` itself?
3.  `withdraw` from seminar 5 also returns `false`. Which exceptions does it need?

---

## Save and load

Forty minutes.

### The file

One text file, `data/university.csv`, with one kind of record per line, as in `bank.csv`:

```text
UNIVERSITY,University Metropolitan Tirana
COURSE,CS201,Object-Oriented Programming,6,Fall,90
STUDENT,S-1001,Ada Lovelace,2025,UNDERGRADUATE
PROFESSOR,P-1001,Barbara Liskov
ENROLMENT,S-1001,CS201
```

Your classes may have more fields than these. Write what you need to rebuild each object, and decide what you leave out. Write each decision as a comment above `save`.

The order of the lines matters. An `ENROLMENT` line names a student and a course, so both must already exist when it is read. Put every `COURSE`, `STUDENT` and `PROFESSOR` line before the first `ENROLMENT` line.

### UniversityStorage

```java
public class UniversityStorage {

    private final Path file;

    public UniversityStorage(Path file) {
        this.file = file;
    }

    public void save(University university) throws IOException { ... }

    public University load() throws IOException { ... }
}
```

Write `save` with a `BufferedWriter` in a try-with-resources, and `load` with a `BufferedReader`, one line at a time, as `BankStorage` does.

Three things to get right:

- **Ids.** Your constructors make new ids. Loading needs a second constructor that takes the id from the file, and afterwards the id counters must move past every id that was loaded. `moveCountersPast` in `BankStorage` shows how.
- **Enrolments.** Use `university.enrol(...)` for each `ENROLMENT` line, so the same rules apply. It throws a checked `UniversityException`. In `load`, catch it and turn it into an `IOException` that names the file and the line.
- **Numbers.** If you write any `double`, format it with `Locale.ROOT`.

### Load at start

In `UniversityApp`, load the university when the program starts. A missing file on the first run is not an error, and any other problem gets a clear message. Both start with your seed data:

```java
        try {
            university = storage.load();
        } catch (NoSuchFileException e) {
            ...
        } catch (IOException e) {
            ...
        }
```

Add a *Save* option to the console menu. Run the program, enrol a few students, save, quit, and run it again. Everything you did must still be there.

---

## Import

Thirty minutes.

[:octicons-download-24: Download courses.csv](../assets/data/courses.csv) and put it in your `data` folder. It has 25 courses from a real-looking programme, and some of the lines are wrong:

```text
code,title,credits,semester,capacity
CS101,Introduction to Programming,6,Fall,120
CS102,Programming Fundamentals II,6,Spring,110
```

### importCourses

Add a method to `UniversityStorage` that reads the file and adds each course to the university:

```java
    public ImportReport importCourses(University university, Path file)
            throws IOException
```

Take `ImportReport` from the lecture code as it is. Then:

- Skip the header line, and count line numbers from 1, so the report matches what an editor shows.
- Give each line its own `try`, so one bad line does not stop the others.
- A line with the wrong number of fields, a number that is not a number, or a capacity of zero or less is **broken**. Throw `IllegalArgumentException` for it while reading the line.
- A course code the university already has is **refused**. Decide whether `addCourse` should throw a `UniversityException` for it.
- A missing file stops the whole import. Do not catch that `IOException` in `importCourses`.

On a university that starts without any of these codes, the report is:

```text
20 added, 1 refused, 4 broken
```

If your seed data already uses some of these codes, you will see more refusals. That is correct.

### Break it

Each of these fails in a different place. Predict the message, then run it.

1.  Quit, delete `data/university.csv`, and start the program again.
2.  In `university.csv`, move an `ENROLMENT` line above the `COURSE` line it names.
3.  In `university.csv`, change a capacity to `9O` (a letter O).
4.  Rename `courses.csv` and run the import.
5.  In the console, replace `catch (UniversityException e)` with `catch (Exception e)`. Then make `enrol` throw an `IllegalArgumentException` on purpose. What does the person see now, and what did you lose?

---

## Commit

Fifteen minutes. Commit, then go through the list below with the person next to you.

```powershell
git add .
git commit -m "Week 9: exceptions for enrolment, save and load, course import"
git push
```

Decide whether `data/university.csv` belongs in your repository. The lecture code keeps its saved files out with a `.gitignore` in the `data` folder.

## Before you leave

- [ ] `enrol` throws a named exception for each refusal, and returns nothing
- [ ] `requireStudent` and `requireCourse` never return `null`
- [ ] The console catches the specific exception first
- [ ] The university is saved to `data/university.csv` and loaded at start
- [ ] A missing file and a damaged file give two different messages
- [ ] Every file is opened in a try-with-resources
- [ ] `courses.csv` imports with 20 added, 1 refused, 4 broken

## Going further

**Binary.** Add `saveBinary` and `loadBinary` with `DataOutputStream` and `DataInputStream`. Compare the size of the two files. Then read one value in the wrong order and see what happens.

**Snapshot.** Make the university and every class it holds `Serializable`, and save it with `ObjectOutputStream`. Which classes did you have to change? Add a field to `Course` and try to load the old file.

**Grades.** Save the grades from seminar 6 as `GRADE` lines. Where must they go in the file, and why?

<div class="page-nav" markdown>
[Back to the module](index.md){ .page-nav__next }
</div>
