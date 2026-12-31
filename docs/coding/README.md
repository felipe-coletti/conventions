# Coding

Rules for writing code, in any language. Each rule says why and where it comes from: [clean code](#sources), [clean architecture](#sources), the philosophies of [Unix, Python, Go](#sources) and [poka-yoke](#sources). Rules of a single language belong to that language's project.

## Judged by its results

- Code is written for humans and machines: people must be able to read it; tools must be able to check it.
- The method must be legal and ethical: licenses respected, no code taken where it may not be. Within that, it doesn't matter whether the author is of flesh and blood or of metal and silicon.
- Past the method, what matters is the quality of the result.

**Why:** a legal, ethical method is as good as any other. What the code is worth is in what it does.
**From:** the author's practice.

## Make the wrong thing impossible

- Invalid states can't be represented: a type, an enum or a constructor rules them out.
- Input is validated once, at the boundary. Past it, the code trusts its types.
- What a machine can check, a machine checks: the compiler, the formatter, the linter, the tests and CI, not a reviewer's attention.

**Why:** human discipline fails sooner or later. A mistake the tools can't let through costs nothing.
**From:** poka-yoke.

## One purpose per function

- A function does what its name says, all of it and nothing else. `age` uses `daysBetween`, because the difference between two dates is a purpose of its own.
- Size alone is no reason to split. A long function is fine while all of it serves its one purpose.
- When the honest name of a function would need an "and" or would cover something else too, a new function is emerging: give that part its own name.
- The same holds for modules: each does one thing well. Programs and whole systems follow [One purpose per system](#one-purpose-per-system).

**Why:** a function with one purpose can be named, tested and reused on its own. Reading its name is enough to know what it does.
**From:** clean code, Unix.

## One purpose per system

- A system (a program, a service, a site, a repository) serves one domain. What is not directly related to that domain lives in a system of its own, even when an existing one could host it more easily.
- A system is split when its parts change for different reasons or serve different people.
- Systems talk through simple, plain formats and links. One never reaches into another's internals.

**Why:** a system with one domain can be understood, changed and retired as a whole. One that grows unrelated parts can't be touched without risk to all of them.
**From:** Unix, "do one thing and do it well"; the single responsibility principle, from clean architecture.

## Explicit over implicit

- Dependencies come in as parameters, not from globals or hidden state.
- Errors are handled where they happen or passed on visibly. Errors never pass silently.
- On the web, an invalid value, such as an unknown attribute option, falls back to its default without a console message, so the page keeps working and the console stays clean. This is how HTML itself treats an attribute it doesn't know: the markup is the author's input, not an error of the program. A real failure, such as a request that fails, is shown in the interface.
- No magic: what a piece of code does can be read from the code.

**Why:** what is hidden is forgotten; what is forgotten breaks.
**From:** the Zen of Python, Go.

## Success is shown once it happened

- The interface shows that something worked only after the system confirms it: the request answered, the file written, the payment approved.
- While it waits, the interface says so: a pending state and the control disabled, so the action isn't sent twice.
- A failure is shown as clearly as a success and what the user entered is kept, so they can try again.
- The same holds outside interfaces: a command, a log line or a message reports what was done, not what was attempted.

**Why:** an optimistic success that later fails tells the user something false and they may act on it. A short wait costs less than a false answer.
**From:** pessimistic updates, as opposed to optimistic UI.

## Simple before clever

- There is one obvious way to do each thing.
- Boring, readable code beats elegant, opaque code.
- Abstract when the repetition is there, not before.

**Why:** code is read far more often than it is written.
**From:** Go, Unix, the Zen of Python.

## Dependencies point inward

- The rules of the domain don't know the database, the interface or the network.
- Infrastructure lives at the edges and can be replaced without touching the domain.

**Why:** the domain is what the program is about. Everything else is a detail that changes.
**From:** clean architecture.

## Minimal, verifiable dependencies

- Prefer the standard library, then the project's own code, then a dependency.
- If you want something done well, do it yourself: a small part written for the project beats a large library used for one function.
- A dependency that stays is pinned to an exact version and hash. The commit that added it says why.
- A library taken for one function must also be small enough to read and bring no dependencies of its own.
- The platform of a project, such as the engine of a game, the program a plugin extends or the actions of its CI, can't be that small: it is what the project is built on. It is still chosen once and kept to one, as [One implementation per purpose](#one-implementation-per-purpose) says.
- What only builds or checks the code, such as a packager or a linter, stays out of what the code runs on.
- A project may itself be a package or a library. Being one is not a dependency: the rules above apply to what it uses, not to how it is distributed. They matter even more then, since every dependency of a package goes into the code of whoever uses it.

**Why:** every dependency is code written elsewhere that must still be trusted. Fewer of them means less to trust, and nothing that breaks or disappears on its own.
**From:** the author's practice; Go's "a little copying is better than a little dependency".

## Trust nothing by its location

- A request isn't trusted for where it comes from: the same machine, the internal network or another system of the project. Each one proves who sent it and is checked for what it may do.
- Each part gets only the access its purpose needs: a key for one service, a role for one task, a token that expires.
- Data from another system is input, even when that system is the project's own: it is validated where it enters, as [Make the wrong thing impossible](#make-the-wrong-thing-impossible) says.

**Why:** a network trusted as a whole falls as a whole once one part of it falls. Checking every request limits the damage to what that one part could do.
**From:** zero trust, from John Kindervag at Forrester and NIST SP 800-207.

## One implementation per purpose

- A project does each thing in one place. Two functions that do the same thing don't live side by side, whether both are the project's own or one comes from a dependency.
- When the project's own code and a dependency overlap, one of them goes: the project keeps its own and drops the dependency, or keeps the dependency and deletes its own.
- Copying code from a dependency into the project follows the same rule: once it is copied, it is the project's own and the dependency goes.

**Why:** two ways of doing the same thing drift apart. A fix reaches one and not the other. Whoever reads the code must find out which one is used where, and why.
**From:** the author's practice; "don't repeat yourself", from *The Pragmatic Programmer*; the Zen of Python's "there should be one obvious way to do it".

## Deterministic behavior

- The same input gives the same output.
- Randomness comes from a seed. The clock and the network come in as parameters.
- Tests are deterministic too: a test that fails sometimes is a bug.
- What talks to the network can be tested against a simulation or offline, which keeps the test deterministic, or against the real source, which is less deterministic but can give more reliable data. Either is fine. Keep tests that reach the real source apart, so a failure in them points at the network and not at the code.

**Why:** what can be reproduced can be checked, tested and debugged.
**From:** the author's practice, along with poka-yoke.

## Names

- Names reveal intent: no abbreviations and no type prefixes.
- One word per concept, across the whole project. This holds for the project's own code: names from external standards keep their own, so a component may take `to` while the HTML inside it uses `href`.
- Cases:
  - Variables and functions: `camelCase`.
  - Types: `PascalCase`.
  - Folders and documents: `kebab-case`. A folder that is a module of its language, such as a Python package, follows the language.
  - Source files: their language's convention. On the web, a component's file takes the name of its element: `<example-post-card>` lives in `example-post-card.js`.
- Where a language has its own convention for code, such as Python's `snake_case`, it wins.

**Why:** a good name is documentation that never goes out of date. A consistent case tells what kind of thing a name is before reading it.
**From:** clean code.

## Attribute order

Form fields (`input`, `select`, `textarea`, `button`) list their attributes from what the field is to what it demands:

1. `type`
2. `id`, `class`
3. `name`
4. `value`, `placeholder`
5. `autocomplete`, `accept`, `inputmode`
6. `min`, `max`, `minlength`, `maxlength`, `step`, `pattern`
7. `aria-*`, `data-*`
8. `checked`, `disabled`, `autofocus`
9. `required`

```html
<input type="email" id="email-input" class="input" name="email" autocomplete="email" required>
```

**Why:** the type comes first so a field is identified before it is configured. A fixed order shows a missing attribute at a glance, such as a `name` without which the field is left out of the form's data.
**From:** the projects' own practice; the Code Guide by Mark Otto also fixes an order, starting from `class`.

## Comments

- Code explains itself as much as it can, sometimes to the point of needing no comments.
- Comments document the code briefly, in place, without an external file: a reason, a trade-off or a constraint the code can't show.
- Public functions document what they do and what they expect.

**Why:** documentation next to the code is read and updated with it. What the code can say, it says itself.
**From:** the Zen of Python, Go.

## Sources

- Robert C. Martin, *Clean Code* (2008) and *Clean Architecture* (2017).
- Doug McIlroy and others, the Unix philosophy, as summarized in *The Art of Unix Programming* by Eric S. Raymond (2003).
- Tim Peters, *The Zen of Python* (PEP 20).
- Rob Pike, *Go Proverbs* (2015).
- Shigeo Shingo, poka-yoke, from the Toyota Production System.
- Mark Otto, *Code Guide* (codeguide.co), on the order of HTML attributes.
- Andrew Hunt and David Thomas, *The Pragmatic Programmer* (1999).
- John Kindervag, zero trust, at Forrester Research (2010); NIST SP 800-207, *Zero Trust Architecture* (2020).
