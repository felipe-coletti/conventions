# Writing

Rules for the prose in documentation, READMEs, comments and messages, in any language the repository uses.

## Capitals

- Capitalize the first word of a sentence and proper names.
- A proper name keeps the spelling its owner gives it (macOS, GitHub, *The Chicago Manual of Style*); code keeps its own (`math.sqrt`), in a heading too.
- Don't capitalize after a mark that joins parts of the same sentence: a colon, a comma, a semicolon or a dash. "The build failed: the test timed out", not "The build failed: The test timed out".
- Headings are written in sentence case: only the first word and proper names are capitalized. "One purpose per function", not "One Purpose Per Function".

**Why:** a capital marks where a sentence or a name begins, and nothing else. Used anywhere else, it makes the reader stop where the text doesn't.
**From:** style guides such as *The Chicago Manual of Style*, which also keeps a colon followed by lowercase within a sentence, and the Google developer documentation style guide, which writes headings in sentence case.

## Labels

- A paragraph or an item that opens with a label in bold keeps the colon inside the bold; the text after it starts in lowercase: "**Why:** a capital marks…", not "**Why**: A capital marks…".
- Bold that stresses a word inside a sentence is not a label: the colon after it belongs to the sentence ("types are **nominal**: two types…").

**Why:** the label and its colon are one mark that opens the paragraph; the text after it goes on as one sentence. Bold that ends before the colon reads as a stressed word.
**From:** the author's practice.

## Commas

- No comma before the "and" or "or" that ends a list: "versions, dates and code", not "versions, dates, and code".
- No comma before an "and" or "or" that joins two sentences, however long they are. It stays only where the reader must pause, as for emphasis: "I took it, and ate it."
- Where the subject of the second sentence could be read as part of the first, don't join them with "and": "The compiler checks the module and the linker joins the objects" first reads as "checks the module and the linker". Write two sentences or a word that says how they relate:
  - no relation: "The compiler checks the module. The linker joins the objects."
  - a sequence: "The compiler checks the module, then the linker joins the objects."
  - a dependency: "The linker joins the objects once the compiler has checked the module."

**Why:** "and" already joins; a comma before it is a pause. Where the text doesn't mean to pause, the comma only slows the reading. A sentence that the reader must read twice is not saved by a comma: it is written again.
**From:** the author's practice.

## Numbers

- Spell out whole numbers from zero to ten; write 11 and above as numerals.
- A count of things is not a unit: "four threads", "two tasks".
- Always write as numerals:
  - a number with a unit: `5 MB`, `3 s`, `2 GHz`;
  - an amount of time: `3 minutes`, `2 days`;
  - versions, percentages, dates and anything that is code: `0.6.0`, `40%`, `2026-12-29`, `port 8080`.
- In a list or comparison of numbers, write them all as numerals if any of them is a numeral: "3, 8 and 12 files", not "three, eight and 12 files".
- Don't start a sentence with a numeral; rewrite it or spell the number out.

**Why:** small numbers read better as words; numbers that carry a unit or a value are easier to scan as digits. A fixed rule keeps every document in the same style.
**From:** style guides such as *The Chicago Manual of Style* and the Google developer documentation style guide, which draw the line elsewhere (Chicago spells out up to one hundred, Google up to nine).
