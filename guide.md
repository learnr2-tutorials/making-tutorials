# Tutorial authoring guide

This is the authoring guide for **learnr2 tutorials**: the data science tutorials of the [learnr2-tutorials](https://github.com/learnr2-tutorials) organization, written for students who already have the skills listed in §1. Every tutorial starts from a source: usually a book chapter, sometimes an article, or simply a statistical concept. §7 explains how each kind of source becomes a tutorial. **Read §1–§3 and §7 before writing anything** — the contract, the working model, the shape of a single exercise, and the source are most of what you need. §4–§6 are reference. Read it together with the [style rules](style.md) — prose, facts and links, formatting, code, data, figures, and numbers — which this guide does not repeat.

## Contents

1. **Scope and contract** — which tutorials this governs, the override protocol and the project guide (`PROJECT-GUIDE.md`), the assumed skills, the two ways to work, R or Python.
2. **The model** — what a tutorial is for, and how students work (QMD + render + Live Server; one working chunk; almost never the R Terminal; caching).
3. **The shape of one exercise** — the canonical question pattern, the `echo = TRUE` answer, the knowledge drop; question types, including voice questions.
4. **Structure of a whole tutorial** — Introduction / topic / Summary sequences, the sequencing guard, commits, the analysis path.
5. **Writing rules** — prompts to AI, knowledge drops, points that often confuse students, submission evidence, tutorial-specific prose and formatting.
6. **Mechanics and checking** — chunk conventions, setup chunk, answer-chunk length, data handling, data from an API, images, alt text, verbatim display, conventions for prompts and answers, checking.
7. **From source to tutorial** — a book chapter (by default one tutorial per chapter, the book's words and figures), the source's license, an article, a statistical concept, choosing topics.
8. **The package** — files and format, the homepage and its suggested paths, Suggests, adding and renaming a tutorial, tests and CI.

---

## 1. Scope and contract

This guide is not specific to any one package. It applies to every **learnr2** tutorial package in the organization, such as `openintro.modern` and `walker.census`, and to any future one.

**This guide is the default contract for every such tutorial.** Every tutorial follows everything here by default. A project may override a rule — but the override must be **explicit**: stated in that project's own guide, its `PROJECT-GUIDE.md` (see *The project guide*, below), named as a departure from this base, and justified. Silent divergence is a bug. A project's guide reads in and accepts this file first, then adds only what is specific to that project or overrides it on the record.

**Assumed skills.** Tutorials assume that students already have the skills below, and nothing more. They do not re-teach them.

- **Working environment.** VS Code with an AI coding agent such as GitHub Copilot, and telling the agent to change files. The **bash Terminal**, for commands such as `ls`, and the **R Terminal**, for running R code and looking at an object by typing its name. Installing an R package, and, for a Python collection, a Python package.
- **Git and GitHub.** Creating a GitHub repo and connecting to it. Commit and push. `.gitignore`, including why `analysis_files` belongs in it.
- **Quarto.** QMD files: the YAML header, code chunks, and `#|` chunk options. Rendering with `quarto render`, viewing the HTML with Live Server, and what the `_files` directory is. Publishing a page or a website to GitHub Pages.
- **The learnr2 evidence workflow.** Loading `library(learnr2)` in the R Terminal. Submitting a file or chunk with `show_file()`. CP/CR: copying and pasting both the command and its response. Taking a screenshot and pasting it into an answer box.

The contract runs both ways. A tutorial may assume anything on this list and nothing beyond it. When a tutorial needs a skill that is not listed, it teaches that skill explicitly, or scaffolds it in the student's earliest tutorials. It never assumes the skill silently.

**The first tutorial in a collection reminds students of everything most important in Getting Started, on purpose.** [*Getting Started*](https://ppbds.github.io/techne.book/getting-started.html) is the opening chapter of the Techne book. Do not assume that every student has done it, or that those who have remember it all. Orientation in `techne.tutorials` is the model.

- **Include:** opening the tutorial in Chrome or Edge, the two terminals, CP/CR, taking a screenshot, recording a spoken answer, how answers are saved, downloading the answer file and sending it in, and stopping or deleting a Codespace.
- **Leave out:** signing up for GitHub and the student developer pack.
- **Keep each reminder short**, and put it where students first need it. The browser reminder goes in the Introduction, after the two opening sentences (§4, *Openings*).
- **Later tutorials do not repeat them.**

**Two ways to work.** Students can do the tutorials in either of two environments, and a tutorial must work in both. **Locally**, they install VS Code, R, Quarto, and Git on their own computer and work there. **In the cloud**, they use a GitHub Codespace: VS Code running in a web browser, on a computer that GitHub provides, so nothing needs to be installed on their own machine. Either way, students see the same editor, the same two terminals, and the same files. So tutorials do not name an environment, and never tell students which one to use. *"You should be running this tutorial from a Codespace created from our starter"* is wrong, because nobody has to use our Codespace. It only makes the tutorials easier to run. There are three exceptions: a short explanation in the first tutorial or two of a collection (next paragraph), a sentence in the Introduction of a collection's first three tutorials (§4, *Openings*), and the first tutorial's reminder about stopping or deleting a Codespace, for students who use one.

**The first tutorial in a collection, or the first two, says where students can work.** In a few sentences: students may use our Codespace, a Codespace of their own, or their own computer. The collection uses certain tools and extensions, such as Live Server. Our Codespace has them installed, and anywhere else students need to install those or similar ones. After that, do not worry about it. Later tutorials do not raise the topic, apart from the one sentence in the Introduction of the first three (§4, *Openings*).

Almost everything below is **universal** — true of any tutorial regardless of package. What a project guide adds is its source and that source's license, any default a rule leaves to it (such as its reference tutorial), and its departures.

**Project layout.** Tutorials are **learnr2** Quarto documents shipped inside an R package (e.g. `openintro.modern`, `walker.census`), living in `inst/tutorials/<name>/<name>.qmd`:

```
inst/tutorials/<name>/
  <name>.qmd         # the tutorial: format: live-html, engine: knitr, and learnr2: ordering: <n> in the YAML
  data/              # source copies of the data students download (read as data/<file>)
  images/            # images included as ![](images/thing.png){width=90%}
```

### R or Python

A collection teaches in one language, R or Python. By default it is the source's language, and the project guide names it. Either way, the tutorials are learnr2 documents in an R package, and every rule in this guide and in the style rules applies.

**This guide writes its examples in R.** Where it names something from R, a Python collection uses the Python counterpart below. Using a counterpart is not a departure, so a project guide does not record it.

| This guide says | A Python collection does |
|---|---|
| Our answer is a live `{r}` chunk | Our answer is a live `{python}` chunk, with the same `#| label:`, `#| echo: true`, and `#| fig-alt:` lines. The tutorial keeps `engine: knitr` and runs Python through **reticulate**. Widget chunks (`question()`, `student_info()`) stay `{r}`. |
| The setup chunk loads libraries and data (§6, *Setup chunk*) | The `setup` chunk, in R, sets `out.width` and loads `library(reticulate)`. A second hidden chunk, `{python}` with the label `setup-py`, holds the imports and data that our answer chunks need. |
| The student adds the libraries in one chunk with `#| message: false` (§4, *Introduction exercises*) | The student adds the imports in one Python chunk. Our answer is that chunk's inner lines, as in R. |
| `show_file()` in the R Terminal | The same. learnr2 is an R package, so the student still loads `library(learnr2)` and runs `show_file()` in the R Terminal. |
| A tibble, `glimpse()`, `count()`, `summary()` | A **pandas** `DataFrame`, `.info()`, `.value_counts()`, `.describe()`. The rule behind each is unchanged: output that scrolls is too long (§6, *Answer chunk output*). |
| The native pipe, one pipe expression | Method chaining, one chain (style rules §4). |
| `theme_minimal()` and the four labeled slots | The Python plot finish in the style rules §6, with the same four slots. |
| `read_csv("data/<file>")`, and `read_rds()` for a saved request (§6) | `pd.read_csv("data/<file>")`, and a saved request in a format **pandas** reads, which the project guide names. The paths, the `data/README.txt`, and the rule that a request is made once and saved are unchanged. |
| Every package a tutorial uses goes in `Suggests` (§8) | `Suggests` holds the R packages, which include **reticulate**. The Python packages, and the Python version, go in the DESCRIPTION `SystemRequirements` field and in the project guide. |

Three things are the same in both languages, and are easy to get wrong:

- **The student's document** is still a QMD, rendered with `quarto render`. With Python chunks only, Quarto runs it with Jupyter, so the student does not need R to render it.
- **Function names in prose** keep their parentheses, and package names are bold and linked (style rules §3), whatever the language.
- **Knowledge drops name packages, not functions** (§5). In Python that means **pandas**, **NumPy**, **Matplotlib**, and their alternatives, such as **polars**.

When a rule here has no counterpart above, apply its purpose in Python, and add the counterpart to this table. Record it in the project guide only if it is true of that one collection.

### The project guide: `PROJECT-GUIDE.md`

Every tutorial collection has a file named `PROJECT-GUIDE.md` at the root of its repo. It is the project's own guide, and there is always one, even when the project departs from nothing. This guide and the style rules say what every collection does. `PROJECT-GUIDE.md` says everything else. With the two, and the sources themselves, an author could rebuild the collection from scratch.

It contains:

1. **A link to this repo**, first, stating that this guide and the style rules are the default contract and win wherever the project guide is silent.
2. **What this guide leaves to the project**: the language, R or Python (*R or Python*, above), the sources and their licenses (which decide how much text and how many figures a tutorial may copy), the topic model (§7, *Choosing topics*), the reference tutorial to copy, and any default value or cadence the project sets.
3. **Every departure from this guide or the style rules.** Each one is labeled as a departure, cites the rule it departs from, says what the project does instead, and gives the reason. A known gap that is not yet fixed is recorded the same way, labeled as not yet done. When a tutorial breaks a rule and the project guide records no departure, either the tutorial or the project guide is wrong.

Two mechanics:

- **It is build-ignored.** It is for authors, not for anyone who installs the package, so `.Rbuildignore` lists `^PROJECT-GUIDE\.md$`.
- **AI instruction files hold no rules of their own.** Whatever file an author's AI tool reads (`CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md`) only points to `PROJECT-GUIDE.md`, so every tool and every person reads the same rules. A `CLAUDE.md` is the single line `@PROJECT-GUIDE.md`, which imports the file. These files are build-ignored too.

A departure that every project ends up making belongs here instead. Change this guide, then delete the departure from each project guide.

### Sources: the three articles

This guide distills three articles. The first two come from the older **tutorial.helpers** package website. The third, *Tutorials in the Age of AI*, is the philosophy this guide turns into rules, and lives in this repo as [`philosophy.md`](philosophy.md). It was a **learnr2** vignette until December 2026. The mechanics of the file format (labels, `question()`, boilerplate, `check_tutorial()`) are in **learnr2**'s vignette [*Translating learnr Tutorials*](https://ppbds.github.io/learnr2/articles/translating.html). The two older articles were written before AI and **disagree with this guide in places**; where they do, this guide's rule wins, and the table below records which way it went.

- **[Instructions for Writing R Tutorials](https://ppbds.github.io/tutorial.helpers/articles/instructions.html)** (the classic, pre-AI guide). Tutorials are "not challenging. They are confidence-building": build "the shallowest possible learning curve," so that 95% of students can answer 95% of the questions. "Every word matters. Never waste a student's time." Tutorials are a "pit of success": "If you complete the tutorials, you will learn the material." Write every exercise as if giving a private lesson. Knowledge drops are "rarely more than two sentences," because students "won't read more than two sentences without a break"; the sentence or two *before* a question is read most closely, so it is a prime place to teach. No rhetorical questions and no road signs. Each topic opens with a sentence or two on its purpose and closes, after its last exercise, with a short drop that takes a broader view. Link to high-quality sources (Posit, *R for Data Science*), never to ad-supported sites.
- **[Tutorials for Books](https://web.archive.org/web/20251008195807/https://ppbds.github.io/tutorial.helpers/articles/books.html)** (archived; the book-companion layer). The Introduction's first sentence links the exact chapter and the book, with its authors, then says what students will learn. The Summary repeats that paragraph in the past tense ("covers" becomes "covered") and adds one or two pointers to the best further reading, ideally items the book itself cites and that appeared in an earlier knowledge drop. Give each library and each dataset its own exercise. Regularly have students look up a help page and paste part of it. If the book's license allows, quote its text; otherwise restate its key points. Either way, knowledge drops cover the chapter's most important ideas.
- **[Tutorials in the Age of AI](philosophy.md)** (the current philosophy, which this guide follows). "Our purpose is no longer to teach students how to code. Our purpose is to teach students how to use AI to create." "Students no longer code. They check." Checking takes understanding, so tutorials teach the concepts a student needs to steer and audit the AI, not function names. A tutorial is a pit of success with the shallowest possible learning curve, and each answer locks on submission so that the student compares her work with ours.

| Question | instructions | books | This guide |
|---|---|---|---|
| Who writes the code? | Students, in exercise chunks, built line by line with hints | Students type at least 90% of the book's code | **The AI** (§2) |
| Concept questions | Written questions with a model answer | — | **No written concept questions or quizzes**: concepts go in knowledge drops, sometimes followed by a voice question on a recent drop (§3) |
| Libraries | One exercise per library | One exercise per library and per dataset | One chunk (§4); a project may split them on the record |
| Topics per tutorial | Many short ones (about 10 minutes each) | — | Two (§4) |
| Our answer | Hidden answer chunk | — | Code and output, `echo = TRUE` (§3) |
| Knowledge-drop placement | Best before the question | — | After our answer, before the question only when context is needed (§5) |

---

## 2. The model

### Purpose: practice, not the artifact

**The purpose is practice, not the artifact.** A tutorial does not exist to help the student produce a particular plot or analysis — if it did, we would just hand her our code. It exists so she can **practice using AI to achieve well-specified goals**: stating what she wants, judging what the AI hands back, noticing when it is wrong, and refining. Copy-pasting our code skips the very skill we are teaching. This is the root reason we describe goals rather than paste code, and show our code only *afterward* — as something to compare against, never something to copy.

The goal is not to teach coding — it is to teach students how to **use AI to create data science artifacts**. Students arrive with the assumed skills (§1), so they should mostly interact with an AI agent that edits their files, renders their Quarto document, and helps them debug. They should learn to steer analysis, inspect output, notice problems, and ask for refinements.

- These are data science tutorials. They should follow an exploratory path through data toward a useful artifact (usually a published page or website, but sometimes just a polished local document).
- Show students **results** (plots, printed tibbles, summary statistics, rendered pages), not just the code that produced them.
- Questions ask students to tell AI what they want, look at the rendered result, and compare it to ours.
- Prefer many small exercises that form a data analysis path over one large prompt that solves the whole section.

### Working with an agent: three steps

Whenever a tutorial describes how to work with AI, it gives these steps, and no others:

1. You tell the agent what you want.
2. The agent edits the files and renders the result, usually as an HTML file.
3. You look at the result and decide what to do next.

Getting good at these steps takes lots of practice, but this is the workflow.

**Students look at the result, not at the agent's changes.** Except in rare circumstances, we do not look at the code an agent writes or at the diffs of its changes. So never write *"review its changes"*, *"check the code"*, *"look at the diff before every commit"*, or *"let the agent edit your files, review its changes, render, and inspect the output"*. A tutorial about Git may explain what a diff is, but it does not tell students to make a habit of reading them. When something is wrong with the result, the student tells the agent, which is step 1 again.

**Show what the AI does behind the scenes.** That is one of our goals. Early on, students run some commands themselves, such as `quarto render`, mostly for educational purposes: the AI runs the same commands. Say so when a tutorial asks for one. Very quickly, students stop running the command and just tell the AI to do it.

### Student workflow: render + Live Server

Students view all QMD output via **render + Live Server**, not by running code in the R Terminal:

- After each change to `analysis.qmd`, the agent renders it. Students can also run `quarto render analysis.qmd` themselves in a bash Terminal.
- They open `analysis.html` with Live Server once at the start (right-click in Explorer → "Open with Live Server"); it auto-refreshes on every subsequent render.
- **"Render" is the shorthand.** Once the Introduction has set up Live Server, later exercises just say **"Render."** — not *"in a bash Terminal, run `quarto render analysis.qmd` and check your Live Server tab"* spelled out every time. The Introduction establishes the shorthand explicitly (see *Introduction exercises*); the one place you still spell out `quarto render analysis.qmd` is that first setup render, before the shorthand is introduced.
- Render + Live Server is the **primary** interaction methodology. `Cmd/Ctrl + Enter` — running a line of QMD code in the R Terminal — is sometimes useful, and sometimes worth teaching, especially when students are first learning a new skill. But use it deliberately, not as the routine way to see output; when a tutorial is not teaching a brand-new topic, stick to render + Live Server. Rendering itself is usually delegated — students mostly tell AI to render (or run `quarto render`) — but rendering by hand with `Cmd/Ctrl + Shift + K` is fine too.

### One evolving working chunk per topic

Within a topic, students do *not* accumulate a new code chunk per exercise. They keep a single **working chunk** and evolve it: it first prints the raw data, then prints a few columns, then a rough plot, then a polished plot — each exercise *replaces* the code that was there before. That is fine, because only the final state matters. A topic therefore ends with one chunk holding its final graphic (or table); starting the next topic starts a fresh working chunk. So a finished `analysis.qmd` is short — the setup chunk plus roughly one chunk per topic (a two-topic tutorial ends with three chunks: setup, topic-one graphic, topic-two graphic). The main exception is a **separate data chunk**: a download or a slow data-preparation step (an API pull, reading and cleaning a file) earns its own chunk — often cached — so it is not re-run as the working chunk evolves. Word prompts lightly. The student is *always* working in the last (working) chunk, so usually you need not mention the chunk at all — just state the goal, and the working chunk is understood. Only call out a chunk explicitly when you genuinely want the student to **save the current chunk and start a new one** (for example, right after caching a data chunk), which is rare. And never write *"replace the code … with a new code chunk"* — code is replaced with different *code*, not with a chunk. (This is also why the expected-output block we show almost always reflects the most recent state of that one chunk.)

### Almost everything happens in the QMD, not the R Terminal

Students do their work by prompting the AI agent to edit `analysis.qmd`, then rendering and reading the HTML — so a tutorial should (almost) never ask a student to *do* something in the R Terminal. The standing exceptions are `show_file()`, used to submit the contents of a file or chunk as evidence, and the occasional R-package install. Inspecting an intermediate object is also a legitimate move — typing `x` in the R Terminal to look at the tibble the QMD just built, especially in early or new-skill tutorials — but keep it occasional rather than routine. We do **not** add an explicit step to load `library(learnr2)` — it is an assumed skill (§1) — but we always include the standing reminder that *if `show_file()` fails, it is probably because `library(learnr2)` has not been loaded in the R Terminal.* There are no other "load `library(...)` in the R Terminal" exercises — every library the analysis needs goes in a chunk near the top of the QMD, and every result the student inspects comes from the render.

### Caching — when a chunk is slow

- `#| cache: true` is a **render-time** feature — the cache is created during `quarto render`, not by running code interactively. The first render with caching takes noticeably longer; subsequent renders load from disk.
- **Cache a chunk only when it is slow.** A tutorial that requests data from an API, downloads a large file, or runs a long simulation or model fit caches that chunk, so it does not re-run on every render. A tutorial with nothing slow does not cache: an arc on a fast chunk is ritual. A tutorial with several slow chunks may cache more than once.
- **Caching follows a standard three-exercise arc — never folded into another step.** Adding `#| cache: true` is a *refactoring* discipline, never combined with building, using, or copying the artifact. The setup is that the student has just built an artifact (function, fitted model, expensive tibble) and used it — either in a single chunk that defines and uses, or in two chunks where the to-be-cached one is followed by a working chunk that exercises it. The three-exercise arc that follows is:
  1. **Clean up.** Strip everything except the artifact's definition from the to-be-cached chunk. If the use of the artifact sits at the bottom of the same chunk, delete the use lines. If the use sits in a separate working chunk *after* the to-be-cached chunk, delete that whole working chunk. Either way, the last chunk of the QMD is now the cleaned-up to-be-cached chunk, holding only the definition and ready for `#| cache: true`. The question is `show_file("analysis.qmd")` → CP/CR, verifying the chunk is clean.
  2. **Cache and render.** Add `#| cache: true` to the chunk. Render the QMD. Rendering creates an `analysis_cache/` directory next to the QMD — the visible evidence that caching is wired up. The question is `ls` in the **bash Terminal** → CP/CR, verifying `analysis_cache` is now present in the file listing.
  3. **Edit `.gitignore`.** Mention (briefly) that the editor's Source Control change count has jumped because the new cache directory just appeared. Adding `analysis_cache` to `.gitignore` makes it drop back. The question is `show_file(".gitignore")` → CP/CR, verifying the edit.
- A tutorial's *first* cache uses the full three-exercise arc. A *second* cache is **one exercise**: clean up the chunk and add `#| cache: true` in the same prompt, then render. The student has done the arc once, and the `.gitignore` step is already done. The evidence is `show_file("analysis.qmd")` → CP/CR, which shows the cleaned-up chunk with its `#| cache: true`.
- After a cache arc, the student's working chunk is gone (cleanup deleted its contents). The next analytical exercise needs to **start a new working chunk**, not "modify the working chunk." Word the prompt accordingly.

---

## 3. The shape of one exercise

### The rhythm

Most exercises should follow this rhythm:

1. **Tell the agent what you want** — a change to the topic's working chunk in `analysis.qmd` that does something concrete (in a topic's first exercise, create that chunk). See *One evolving working chunk per topic* (§2).
2. **The agent edits and renders, and the student looks at the result** — the rendered HTML, not the agent's changes (§2, *Working with an agent*).
3. **Submit evidence** — students submit evidence that they completed the exercise. Use CP/CR only for terminal command-and-response evidence.
4. **Show the expected output** — after students submit and press Continue, show our expected output, answer, plot, tibble, or representative paste. **The author (the AI agent writing the tutorial) is responsible for writing the text inside the backticks that shows students what they should see at the bottom of their rendered HTML.** Because an exercise almost always evolves the topic's *working* chunk (the last chunk in the document), this expected-output block must match that chunk's current result. Keep it accurate: when the data or analysis upstream changes, the displayed expected output has to change with it.
5. **Knowledge drop** — insert another `###` separator so students press Continue again before seeing the knowledge drop. Then provide one or two sentences (never more without a reason; see *Knowledge drops*) that tell students what to notice, teaches domain knowledge, or foreshadows the next exercise.

The canonical loop is:

`tell the agent -> agent edits and renders -> look at the rendered HTML -> submit evidence -> expected output/answer -> Continue -> knowledge drop -> next exercise`

### One exercise, one thing to submit

An exercise asks the student to paste **one** thing. If a question says "copy and paste the URLs for: 1. … 2. …", or asks for two screenshots, or for the outputs of two unrelated commands, split it into consecutive exercises. Shorter exercises are better, and two exercises give two occasions for a knowledge drop. The test is how many things the student pastes, not how many steps precede the paste: an Introduction step that creates a file, renders, adds a `.gitignore`, commits, and then submits `show_file(".gitignore")` is one exercise, because the evidence is one paste.

**Split a wordy exercise in two when it has a natural break.** A lot of words in one exercise tires students. Look for a break when an exercise runs past about 250 words, not counting code and output. Good breaks are between making a change and rendering it, between seeing an error and fixing it, and between doing a task and reading about a new idea. Each half must give students something real to do and submit. A voice question about the idea they just read counts (*Voice questions*, below). Keep all the material and images. If the only way to split an exercise is to make up a question, leave it whole.

### The canonical question shape

Nearly every regular question looks exactly like this:

````
<prompt — one concrete goal; the student steers AI to do it. The student renders
and inspects the HTML as a matter of course, so the prompt need not spell that
out every single time.>

In the R Terminal, run `show_file("analysis.qmd")`. CP/CR.   <!-- see §5, Submission evidence -->

```{r}
#| label: section-name-N
#| echo: false
learnr2::question(
  "<the prompt again, as plain text — no backticks or Markdown>",
  type = "reflection",
  show_text = FALSE
)
```

###

```{r}
#| label: section-name-N-answer
#| echo: true
# our code — concise and modern (|>, never %>%)
```

###

<knowledge drop>
````

A bare `###` is a Continue stop. Never put one directly under a `##` or `###` heading, which gives a Continue button with no text above it.

The **two `###` separators are load-bearing**. The first reveals our answer the instant the student clicks Continue — the `echo = TRUE` chunk shows our code *and* its result together. **Give that answer no label** — no "Our plot:", "Our code:", "Our result:" heading — because after Continue it is obviously ours; a label is noise. The second `###` makes the student pause on our code and result, comparing it to their own, before a final Continue reveals the knowledge drop. That knowledge drop does one or both of two jobs: it teaches a concept (often new terminology, like *faceting*), and/or it points out something specific in the result the student probably missed — ideally something that leads into the next exercise.

Showing our code *and* its result, via `echo = TRUE`, is the **default for every answer** — we often show students our code precisely so they learn something from comparing it with their own. (This is about *our* code in the tutorial: the student's own rendered document always hides its code via `execute: echo: false`, because readers of an analysis want the graphics, not the code.) Still, the *output* is the real object of comparison: we mostly care that the student's result is right, not that their code matches ours. A project that wants students to study the code itself, such as one teaching modeling functions, records that inversion as an override in its own guide. A plain three-backtick block (code only) is an acceptable fallback, and the right choice when the code would take more than ~5 seconds to run, but the live `echo = TRUE` chunk is preferred.

**Which evidence to collect** — `show_file()` for QMD work, a bash command for shell work, and the few exceptions — is set out once, in §5, *Submission evidence*.

### Question types

**Students only code, using AI, and explain out loud.** Every exercise has the student *do* something (prompt AI to change the QMD and render, or run a command) and submit evidence, or record a spoken answer (see *Voice questions*, below). There are **no multiple-choice or written quiz questions**, and no cold recall questions. A concept is taught first — by an exercise whose output displays it, then named in the knowledge drop — and only afterward may a voice question ask the student to restate what a recent drop said. Variable types, for example, are taught by having the student compute an average of a numerical variable and count the levels of a categorical one, not by asking "what type is this variable?" Looking up a help page and pasting part of it is a legitimate exercise, because it is something analysts do, but use one only when the help page teaches something the source does not, such as a dataset's collection details or an error in its documentation. *Tutorials for Books* asks for a help-page exercise for every dataset; most of those waste the student's time. A fact from a help page can go in a knowledge drop without an exercise, quoted.

**Text questions (the default).** `learnr2::question(text, type = "reflection", show_text = FALSE)`: one Submit, then the box locks and our answer appears after Continue, so it cannot be copied back. The prompt lives in the prose above the chunk; `text` carries a plain-text copy (no backticks or Markdown) so the downloaded answers still show what was asked, and `show_text = FALSE` keeps it from printing twice. A **screenshot question** adds `allow_image = TRUE, allow_text = FALSE` (see *Submission evidence*).

**Voice questions.** `learnr2::question(text, type = "reflection", allow_audio = TRUE, allow_text = FALSE, max_seconds = 45)`: the student records a spoken answer in the browser, and our model answer appears after Continue. **Their main purpose is to check that a student is actually there**, so they are easy on purpose. They are also practice at talking about data and ideas, and never a test (philosophy, *Build, then explain*). **Each tutorial has about three.** These are the most common types:

1. **Describe the graphic you just made.** *"Describe what this graphic shows."* Almost every topic ends with a graphic, so there is nearly always one to describe. Simply saying what it shows is enough.
2. **Describe the dataset or table you just made.** *"Describe what this table shows."* Explaining what it shows in the simplest way is enough. Do not ask students to solve puzzles about why it looks that way or what it reveals.
3. **Answer a question from the last couple of knowledge drops.** *"In your own words, what is a relative path?"* The drops she has just read give the answer, so she only has to restate it. This encourages students to read and understand the knowledge drops instead of clicking past them.

**Tutorials about tools**, such as Git, terminals, or Quarto, have few graphics or tables, so most of their voice questions are the third type. Do not ask the student to describe terminal output, a file, or a web page, unless the last question or two explained how to read it. *"Describe what the output of `git status` shows"* is a bad question when nobody has told her what `git status` shows. Instead, explain it in the knowledge drop, *"`git status` compares the files in your folder with what Git has saved, and reports the differences,"* and then ask her to repeat it: *"In your own words, explain what `git status` does."*

Follow these rules for every voice question:

- **A voice question is its own exercise.** The exercise that creates the graphic or prints the table collects its screenshot or `show_file()` evidence and shows our code and output, as usual. The voice question follows as the next exercise (or right after the last of the knowledge drops it asks about), with the prompt in the prose above the chunk, a plain-text copy in `text`, and `show_text = FALSE`, like any text question, followed by `###`, our model answer, `###`, and a knowledge drop.
- **Straightforward for 90% of students — never a puzzle.** The answer is either a graphic or table she just made, or something she read in the last question or two. For a question that is not about a graphic or table, point to the sentence that answers it before you keep it. If there is no such sentence, change the question, or add the sentence to the knowledge drop just before it. Write the knowledge drop and the question together. Never ask *"why"* a graphic or table looks the way it does, what hidden pattern it reveals, *"what would happen if"*, or *"what did that command do"*, and never ask about a concept the recent drops did not just explain.
- **The model answer is short, plain prose**: one to three sentences after the first `###`, where our answer always goes. For a graphic or table, state plainly what it shows and the main numbers or pattern visible on the screen (and, for a finished plot, the takeaway in its subtitle). For a knowledge-drop question, restate the point from those drops clearly.
- **Short.** `max_seconds` between 30 and 60. `check_tutorial()` warns when a tutorial's `max_seconds` add up to more than ten minutes, because every tutorial on the same site shares about 5 MB of browser storage.
- **Voice only.** `allow_text = FALSE`, always. A typed answer invites pasting.
- **Only a collection's first tutorial tells students to use Chrome or Edge** (§1, *Assumed skills*). The **learnr2** vignette suggests that sentence for every tutorial with a voice question. Leave it out of the later ones.
- **Never mention cheating**, in the tutorial or in the prompt.

**Yes-answer questions.** When the student writes something that has a model answer, the call is the same. The model answer is simply what we show after Continue. learnr2 never grades a text answer. Under *Students only code, using AI, and explain out loud* (above), never use a written question for definitional or conceptual recall.

**Editable questions.** Two kinds use `type = "reflection_editable"` (an Edit/Submit cycle) instead of locking on submit.

The first is **the minutes question** at the end of every tutorial. It also takes `validate = "integer"`, which blocks Submit until the response is a whole number.

The second is **any question whose answer is a URL** (the repo page, the published GitHub Pages site): students often paste the wrong address and must be able to correct it after seeing ours. Every other text question locks on submit.

---

## 4. Structure of a whole tutorial

**Length: 25 to 35 exercises, aiming for 30.** A tutorial takes students 30 to 60 minutes. The count includes the Introduction and the Summary, and it is the same for every collection. Exercises vary in time, so a tutorial of slow exercises, such as API requests or maps, sits near 25, and one of quick ones near 35.

Every tutorial follows this order:

1. **Introduction** — overview of packages/functions covered; exercises to set up the repo, QMD, and libraries.
2. **Two topic sections**, of roughly equal length, about 12 to 14 exercises each. What the topics are is project-defined (see §7, *Choosing topics*, and your project's guide). Each section starts from data, follows an exploratory path, and ends with a plot, built in one exercise and improved in the next, whose subtitle states the takeaway.
3. **Summary** — mirrors the Introduction in past tense (*Openings*, below); if the tutorial publishes a result to the web, it finishes with the publish step and the resulting URL (and, for GitHub-based tutorials, a final commit/push).

**Don't quiz concepts the student hasn't reached.** In a sequenced tutorial set — especially one paired with a book — a tutorial's questions may only ask about concepts introduced in its own chapter or an earlier one. Never build an exercise on a concept the curriculum introduces later. (Do not point forward to it either: §5, *Mentioning other tutorials*.) Which concept is introduced where is project-specific; consult the project's guide for the schedule.

### Openings

**The description.** The `description:` in the YAML header, which appears below the title, is a single sentence that summarizes the tutorial. *"A tour of the working environment - the bash Terminal, the R Terminal, and GitHub Copilot."*

**The Introduction opens with two full sentences**, in one paragraph, that say what the tutorial covers and what students will do. Every tutorial has them, and nothing else goes in that paragraph. A Continue button (`###`) comes between this opening and the first exercise.

**The first three tutorials in a collection add one sentence about where the student is working.** It is its own paragraph, after the two opening sentences and before the Continue button: *"You probably started the tutorial from a [GitHub Codespace](https://github.com/features/codespaces), as set up [here](https://ppbds.github.io/techne.book/getting-started.html)."* In the first tutorial, the browser reminder follows it, in the same paragraph: *"Open the tutorial in Chrome or Edge, because some exercises ask you to record a spoken answer."*

**Every other section that has exercises opens with two sentences** that summarize its main points. *"The **bash Terminal** is a text-based interface in which you type commands to tell the computer what to do. You send a command, the terminal executes it, and it (usually) gives you something back."*

**The Summary keeps the promise of the Introduction.** The Introduction says that students will do X. The Summary says that they did X. So the Summary opens with nearly the same two sentences, in the past tense: *"You will run commands in both terminals"* becomes *"You ran commands in both terminals."* Both must be true of what the tutorial teaches now. When you add or remove an exercise, check the description, the Introduction, and the Summary together. Details of what students found or built may follow, in a separate paragraph.

**Two clicks at most from a section's title to its first exercise.** The student first sees the title and the two-sentence summary. She presses Continue and sees an image, some more information, or both. She presses Continue again and sees the first exercise, or the next section when this one has no exercises. The middle step is optional, but there is usually something worth mentioning. In the file, that is one bare `###` at most, because learnr2 adds the second button itself, before `### Exercise 1`. If the information does not fit in one step, move the rest to the knowledge drop of the exercise where it matters.

**One step for each part of a screen.** When a section or an exercise explains several parts of a window or a page, do not list them as bullets above one picture. Give each part its own step: about two sentences, then a picture with that part outlined in red, then Continue. The sentences say where the part is and what the student uses it for, and name the one or two things in it that matter most: *"The **Activity Bar** is the column of icons on the far left. Its two most important icons are **Explorer**, which shows your files, and **Source Control**, which is where you work with Git."* The pictures can be the same screenshot with a different part outlined each time, or each can show just a portion of the screen. Parts that share one explanation, such as three buttons that do the same thing, share a step and are all outlined. This is the one exception to the two-click limit above: there is one bare `###` before each part.

### Introduction exercises (standard sequence)

1. Open the first exercise with the **standard repo line**, verbatim: *"Create a repo named `whatever` for the files you will make in this tutorial, and connect to it."* — where `whatever` is the tutorial's id (`census-and-r`, `baseball`, …). Do not write *"You should be doing this tutorial in a repo …"* A tutorial is not done in a repo. It is a web page that students fill in, in their browser. The repo holds the files they make along the way. Do not add a sentence for students who already have the repo, because they almost never do. Then create `analysis.qmd` with a **Title-Case** document title ([style rules](style.md) §3), render it (this first render is the one place you spell out `quarto render analysis.qmd`), open `analysis.html` with Live Server, and **establish the "Render" shorthand** here — *"Open `analysis.html` with Live Server and keep the tab open. It refreshes on every render. We have you run `quarto render` yourself so that you can see what the AI does behind the scenes. Very quickly, you will stop running this command and just tell the AI to render. Going forward, we will just say 'Render.' Either way, look at the refreshed Live Server tab afterwards."* Leave out the two sentences about the AI once a collection's early tutorials have explained it. Then create `.gitignore` with `analysis_files`, commit and push, and submit `show_file(".gitignore")` — followed by the standing note *"If that fails, it is probably because you have not yet loaded `library(learnr2)` in the R Terminal."* Our answer is the `show_file()` call and the file's one line, `analysis_files`, between R prompts. Keep this lean — making a repo is an assumed skill (§1), so don't re-walk it. **Do not name a specific environment.** Students may work locally or in a Codespace (§1, *Two ways to work*), so these exercises must not mention Codespaces or any repo template. (The sentence in *Openings*, above, is the only exception.) "Connect to it" deliberately leaves out the mechanics, so it covers both cases.
2. Add the libraries the tutorial needs in one chunk with `#| message: false`, add `execute: echo: false` to the YAML, render, and submit `show_file("analysis.qmd")`. Show our answer — the `show_file()` call and the chunk's inner lines, between R prompts — in a ```` ```{.output} ```` block (see *Displaying code verbatim*).
3. **Only if the tutorial downloads data to a local `data/` directory:** ask the student to **create a `data/` directory at the top level of the repo** — *state the goal, not the command* (they will usually have AI do it; that's fine). Confirm it with `ls` in the **bash Terminal**; CP/CR. Our answer is the faked `ls` output showing `data` now present. (Use the bash Terminal, **not** R-Terminal `dir.create()` — students should rarely issue R-Terminal commands directly, and bash fluency is itself worth building.) The canonical wording: *"Create a data directory at the top level of the `whatever` repo. In the bash Terminal, run `ls`."* then `CP/CR.` A tutorial that pulls its data live from an API, with nothing to download, skips this step; its intro is just steps 1–2. **Exception — introductory scaffolding:** in a student's first two data-science tutorials, spell out the specific commands instead — `getwd()`, `dir.create("data")`, `list.files()` in the R Terminal — so students see exactly what is happening; the second warns that we will soon stop giving the commands and just have AI do it. Every other tutorial uses the goal-stated form above. This mirrors the download-instruction sequencing rule in §6 (*Data handling*).

**No render-confirm exercise.** Do not add a standalone "render again and confirm the page refreshes" step — students already render and inspect Live Server in steps 1 and 2, so a third is pure boilerplate.

Replace `XX` placeholders with actual repo names, titles, and knowledge drops.

Keep introductions short. Avoid repeating details that the exercises will teach. If students must read several paragraphs before the first exercise, cut the prose down. Do not split it with more Continue buttons (*Openings*, above).

**Companion-text link.** If a tutorial is the companion to a specific chapter of a book or other text, its **first sentence** should name and link that **exact chapter** — not merely the work as a whole. A reader should be able to click straight through to the matching chapter.

### Topic exercises

**The shape of a topic.** Every topic follows the same five steps:

1. **Get the data and print it, in one chunk.** Load it from a package, read a downloaded file, or make the request. A chunk whose package reports what it is doing in messages, as API packages do, gets `#| message: false`.
2. **Refine the data while it is still the last chunk**, one exercise per change: a request's arguments, a filter, the columns kept.
3. **Cache it, if the chunk is slow** (§2, *Caching*). After the cache arc, "Start a new chunk" begins the working chunk. A fast data chunk is not cached, and the same chunk goes on evolving.
4. **Explore in the working chunk:** a count, a table, a rough plot, then the improved plot whose subtitle states the takeaway (*Analysis path*, below), followed by a voice question describing the graphic (§3, *Voice questions*).
5. **Commit**, unless this is the last topic (*Git commit exercises*, below).

The rest of this section, and *Analysis path*, fill in these steps.

- Begin by getting data into the student's project. Often this means asking AI to create `data/`, download a file from a stable URL, and record where it came from.
- Ask for one concrete edit per exercise. Do not micromanage individual R function arguments unless the detail is pedagogically important.
- Render after every meaningful edit. The rendered HTML is the student's feedback loop.
- If a chunk is slow, include the **caching arc** (see §2, *Caching*): three separate exercises that clean up the chunk, add `#| cache: true` and render, then add the cache directory to `.gitignore`. A tutorial with nothing slow has no arc.
- Use several linked exercises to build an analysis path: inspect the data, notice a pattern or problem, refine the data, make a rough plot, then improve it and state its takeaway in the subtitle.
- The final section should make the rendered artifact look good enough to publish (whether or not the tutorial actually publishes it).
- Before including a visualization exercise, ask what it shows that the preceding table or exercise did not. If the answer is nothing new — the same finding in a different form — cut the exercise and communicate the finding in the table's knowledge drop instead.

### Git commit exercises

Every topic but the last ends with a dedicated commit exercise, placed as the last exercise in that section, after the final plot or analysis output (and any voice question on it). Do not fold it into another exercise. The last topic has no commit: the Summary's final commit (*Summary exercises*, step 1) closes it, so students never commit twice in quick succession. In a two-topic tutorial, a commit closes the first topic, and the Summary's commit closes the second.

The exercise asks students to commit `analysis.qmd` with a specific descriptive message. Students may use any of three methods — all are acceptable:

- **AI agent**: "Ask AI to stage `analysis.qmd`, commit with the message `"Add X analysis"`, and push to GitHub."
- **VS Code Source Control panel**: click the branch icon in the sidebar, stage the file, enter the message, and sync.
- **Command line**: `git add analysis.qmd && git commit -m "Add X analysis" && git push` in a bash Terminal.

### Analysis path

Build topic sections from linked exercise units. A typical path:

1. Download or load data and document the source.
2. Inspect rows and individual variables before plotting relationships: printed tibbles, `summary()`, `count()`, histograms, missingness checks, top categories, random/sample rows, or `glimpse()` (avoid `glimpse()` on wide datasets — it prints one line per column).
3. Make students discover the data structure. If a variable will matter later, have students ask AI or consult documentation to learn what it means before using it in a final plot.
4. Notice a problem or opportunity: too many categories, missing values, outliers, awkward variable names, an important subgroup, unclear variable meaning, suspicious data structure, or an unclear plot.
5. Treat incomplete, sampled, truncated, or otherwise suspicious data as a teachable discovery. Ask students to uncover the limitation with summaries or plots, then explain what conclusions are and are not supported.
6. Ask AI to refine the analysis.
7. Make a rough plot or table.
8. Improve labels, grouping, ordering, scale, caption, and visual polish.
9. **State the takeaway in the subtitle.** The exercise that improves a plot also asks for a subtitle stating the one thing a reader should remember (style rules §6). That subtitle is the student's written interpretation: there is no separate exercise asking for typed prose (§3, *Question types*), though a voice question follows the plot to have the student describe it out loud. Per *Tutorials in the Age of AI*, each topic ends with a plot built in one exercise and improved in the next.

**Structural exploration for downloaded or unfamiliar datasets.** Before moving to plots, add exercises that let students discover the dataset's shape and vocabulary. Three steps work well together, all done in the QMD's working chunk and read from the render: print the column names so students have them exactly when prompting; show the structure (types and a few example values) of a column group of ≤ ~15 columns; and show summary statistics for key numeric columns to catch placeholder values and establish scale before plotting. Do not use `glimpse()` on the full dataset when it has more than ~15 columns — split by column group first (e.g., `select(starts_with("artist")) |> glimpse()`). These exercises are most valuable for downloaded CSVs and unfamiliar datasets; they are less necessary for well-known built-in datasets where the column structure is self-evident from the first print. Place any "what does this variable mean?" exercise immediately after students first see the column name — not after they have already used it in a summary or plot.

**Categorical comparisons.** For comparisons across categories, scaffold the student's choice rather than prescribing it: first have students count observations per category so they can see what is plentiful, then ask them to choose two categories with enough data to compare (e.g., at least 100 rows each), then build the comparison plot. This gives students practice making an informed analytical decision rather than following a script.

**The most teachable datasets hide a discoverable anomaly.** The strongest analysis paths are the ones where a naive first look seems fine, but a clue hints that something is off, and a further step — very often a plot — reveals the mystery and then explains it. (The canonical example: a time-series plot of weekly chart rankings exposes a sharp discontinuity that the summary statistics completely hide.) When a dataset has this property, build the path so students *discover* the problem themselves rather than being told about it. Such structure is far more common in rich, sizable datasets than in small clean ones — a reason to favor richer data when the choice is open (topic/data selection itself is project-specific; see §7, *Choosing topics*, and the project guide).

The final artifact should be a finished product with a meaningful result about the world, not just a completed worksheet — a published page or website for the common case, or simply the rendered local document when the tutorial puts nothing on the web.

### Summary exercises (standard sequence)

1. **Final render, then commit and push — the evidence is the committed file's URL on GitHub.** Render one last time and check the finished product (a website's landing-page prose exercise comes before this). Commit and push. Then: *"Open your repo on GitHub, click `analysis.qmd`, and paste the URL of that page below."* Our answer is the URL pattern, `https://github.com/your-username/<id>/blob/main/analysis.qmd` (`index.qmd` for a website). That link is our record of the whole file and proves the work is committed and pushed. Do **not** ask for a `show_file()` paste of the whole QMD: the bare call prints only the last chunk (see *Submission evidence*), and a `start = 0` paste of an entire file is long and teaches nothing. Do **not** add a separate "paste the URL of your repo" exercise; the file URL contains it.
2. **Publish the final version to the web — only if the tutorial puts a result there.** Match the command to what the tutorial builds: a single page uses `quarto publish gh-pages analysis.qmd`; a website publishes the whole project (e.g. `quarto publish gh-pages` from the project root, or the host-specific command). The accompanying question is always about the **URL of the published product**. **Omit this step entirely** for tutorials that produce nothing on the web.

Most tutorials build a single page in a GitHub repo and publish it to GitHub Pages, so most include both steps in that form. Neither is automatic: a tutorial that does not live on GitHub has no file URL to ask for (end with a final `show_file()` of the last chunk instead), and one that publishes nothing omits step 2.

---

## 5. Writing rules

### Writing student prompts to AI

Describe the **goal**, not the implementation. Students should tell AI what they want to see — a plot of X by Y, a table of the top 10, the distribution of Z — and let the AI choose the functions. This is how professionals actually work, and it gives students practice evaluating whether the AI's approach is correct.

**Don't narrate the AI.** State each task as a direct instruction — *"Add a chunk to `analysis.qmd` that plots X by Y, then render"* — not *"ask your AI agent to add a chunk that…"*. Every exercise simply states the goal, and the student knows AI is how they get there. Repeating "ask your AI agent to…" on every exercise is noise.

**Don't recommend or praise AI.** AI is wonderful, so wonderful that we hardly need to tell students to use it. They should always be using it, and our exercises more or less force them to. Cut general advice such as *"an AI is often the quickest way to get an answer"* and *"Use AI however you like."* An exercise that gives students a specific task to hand to an AI is fine.

**Don't discuss chunk labels.** Students no longer write the code, so they no longer use labels or worry about them. The AI decides whether a chunk has a label and what it is. Do not explain labels, ask students to add one, or name one in a prompt, and leave them out of the student code that we show. This rule is about students' documents. The chunks in a tutorial's own source file still need labels (§6, *Code chunk conventions*).

- **Do not** list functions for students to include in their AI prompt (e.g., "use `geom_histogram()` and `scale_x_log10()`").
- **Do not** dictate the pipe steps or function arguments students should pass to AI.
- **Never paste a block of analysis code for the student to copy.** State the goal — what the code should *produce* — and let AI write it. If a goal is too complex to state cleanly, split it into several smaller questions that build the result step by step ("first read the file and pull out the features; then flatten those into a table; …"). It is fine if the student can't produce it on their own — that is exactly why the question is followed by our good code and its result. (Giving the `library()` lines to load is the one routine exception: that's setup, not analysis.)
- **When a transformation is itself the lesson** (reshaping rows↔columns, joining tables, aggregating groups), state it as a **concept and a goal**, not a function — "reshape the data so each variable is its own column, which makes the plot easier," not "use `pivot_longer()`." The student should carry away what reshaping *is* and *why* it helps later analysis and plotting; the function name is noise. There is essentially no case where a function name in a student's prompt beats describing what they want and why.

### Knowledge drops

**Every knowledge drop does one of three jobs.** Generic, reusable drops about the working environment — *"Professionals keep their data science work in the cloud because laptops fail,"* *"the tidyverse is a family of packages…"*, *"QMD World and R World are not the same"* — teach the assumed skills (§1), not the tutorial's topic, so they do not belong here. A knowledge drop must instead:

1. **Make a key point from the source** (§7): the book chapter or article, or, when the source is a statistical concept, the concept itself. Students usually don't read the source, so the tutorial is where we *pull out* the points they most need to carry away.
2. **Talk about the data** the tutorial works with — its source, its units of observation, how it was collected, a quirk or limitation worth knowing.
3. **Comment on what the most recent command displayed** — point out something in the plot or table the student just produced that they probably didn't notice, or that guides them toward the next question.

If a drop isn't doing one of these three, cut it. Do **not** reach for a canned infrastructure lesson to fill the slot.

**Every drop teaches something true.** Two faults to look for:

- *It teaches nothing.* Before you keep a drop, say what the student knows after reading it that she did not know before. *"This report is short, and you will read many like it"* has no answer. *"`git status` compares the files in your folder with what Git has saved, and reports the differences. It never changes anything, so it is always safe to run"* has one.
- *It claims that students will do by hand what they will leave to AI.* They will not read `git status` reports, write commit messages, or type commands every day, because they will ask AI. It is still good to have a student run an underlying command once, to see what it does and to confirm that the last step worked. Say what the command shows, not that she will use it often.

**The third kind is the most common.** Most knowledge drops are simply an observation about the result the student has just displayed — something interesting in the plot or table that she may not have noticed. Very often that observation leads directly into the next question, so the drop doubles as the setup for what comes next.

- Every exercise must have a knowledge drop after submission, and it must be one of the three kinds above. This holds even when the exercise is mostly setup, committing, publishing, or verification — for those, pull a key point from the source or say something about the data, rather than narrating the mechanics. Some voice questions ask about a point from the last couple of drops (§3, *Voice questions*), so state each drop's point clearly enough for a student who just read it to put it in her own words.
- **At most two sentences.** Students will not read a paragraph of prose; if you are lucky, they read two sentences. A third sentence is a rare exception that needs a reason, and a second paragraph is never acceptable. When a drop has more to say, keep the single most important point and cut the rest.
- Keep drops **brief in word count, but they may be richer visually**: a small concrete example — a five-line sample of the raw file format, a tiny named list, a one-line snippet — often teaches a concept far better than prose. Show the example and stop; do not follow it with discussion.
- Teach what something **is**, with a simple example, rather than narrating what a package *can do* with it. The reader assumes the package works ("would be surprised if it couldn't"); the concept is what they need to carry away. Prefer *"a named list labels each element — `list(name = ..., year = ...)`"* over *"`tidyr` can unnest a named list-column."*
- Place after students submit an exercise and after the expected output/answer. The usual pattern is question chunk, `###`, expected output/answer, `###`, knowledge drop.
- Place before the question only when context is needed to answer.
- Reference our example output when the answer chunk displays a plot, tibble, or summary. When the answer chunk reveals specific numbers, use them — "496 zero values (nearly 5%)" rather than "many zero values." Concrete numbers make knowledge drops credible and easier for students to verify against their own output.
- Tell students what to notice in their rendered output, explain why it matters, or identify the next natural data-science move.
- In the age of AI, knowledge drops should emphasize concepts students need to steer and audit AI-generated work: data shape, units of observation, missingness, filtering, variable meaning, plot interpretation, domain context, and whether a result supports the claim being made.
- When AI handles syntax or transformations under the hood, name the concept and explain it in plain language after students see the result. Students do not need to memorize syntax immediately, but they do need to recognize what AI did and why it matters.
- Do not use recycled/default knowledge drops. Each drop is tied to the current exercise, current data, or current infrastructure issue.
- Use knowledge drops to teach the data science ecosystem for the tutorial's area: gold-standard data sources, common measures, important packages, file formats, APIs, data-quality issues, and standard patterns analysts look for.
- **Discuss packages and libraries, not specific functions.** Students don't write code, so they don't need to learn individual functions — a knowledge drop should rarely name one. What students *do* need is a map of the **infrastructure**: which packages exist, what each is for, and which alternative packages they could have used for this job even though the tutorial didn't (e.g. mention **data.table** or **arrow** alongside **dplyr**; **httr2** alongside a domain API package). We teach infrastructure, not code, and packages are part of the infrastructure. When a transformation matters, teach the **concept** and the reason for it — "turning rows into columns so each variable has its own column makes plotting and modeling easier" — not the function that does it (`pivot_wider()`). The concept transfers; the function name does not.
- No road signs ("In the next section..."). Teach something real.
- No rhetorical questions.

### Mentioning other tutorials

**Do not mention other tutorials, past or future, except in special circumstances.** Each tutorial is self-contained: its Introduction says what it will cover, and its Summary says that it covered those things. Mentioning an earlier tutorial is mostly a waste of the student's time, because no student goes back to review an old tutorial. Give the reminder itself, in a few words, where it is needed: *"A **repo** is a folder that Git watches, with a copy kept on GitHub,"* not *"Recall from the Workflow tutorial: a repo is …"* Cut phrases such as *"as you did in the Workflow tutorial."* The special circumstance is a later tutorial that cannot work without something the student made or set up earlier, such as an API key. When students may want more than a short reminder, and the collection has a companion book, link to the exact section of the book, which is easy to open. Without such a book, leave the link out.

**Do not announce what comes later.** No *"The next tutorial, 'Publishing,' puts your document on the web"* and no *"The next tutorial covers it properly."* A Summary ends with what students did in this tutorial, not with an advertisement for the next one.

**Do not say what a tutorial assumes students have already done.** No *"This tutorial assumes that you have completed the previous tutorials."* Instructors are responsible for assigning tutorials in a sensible order, and they almost always do.

### Terms and advanced ideas

**Use no term that the student has not met, and leave an advanced idea to the tutorial about it.** An early tutorial gives students the basic knowledge they need for the next step, and no more. *"The report shows a repo on a branch called `main`, with one untracked file"* uses two terms, *branch* and *untracked*, that a beginner has not met. Do not fix this by explaining them. Cut the sentence, or say the same thing in plain words: *"Git has not saved this file yet."* Branches, untracked files, and history belong in a tutorial about Git. The terms that a tutorial may assume (§1), such as *repo* and *render*, need no explanation.

- Real output may contain such words, because students see them on the screen. Show the output, and explain only the part they need now.
- Before you cut an explanation, check that a later tutorial covers it. If none does, move it there.

### Points that often confuse students

Some points confuse many students, even after a tutorial has explained them. Remind students of these more than once, in several tutorials, each time at the step where the mistake happens. Keep the reminder to a sentence or two: what goes wrong, and what to do instead. Add to this list whenever a new one turns up.

- **Open with Live Server works only from the Explorer.** Students right-click the file in the Source Control view, which looks a lot like the Explorer to them, and it does not work. *"The right-click only works in the Explorer, not in the Source Control view."*

### Problems that students are unlikely to have

**Explain a problem once, and do not warn about one that students are unlikely to have.** Give the fix at the step where the problem happens, and do not repeat it later in the same tutorial. Before you write a warning, check that the problem is real: read the code, or make it happen. A warning about something that almost never happens makes every student read, and worry about, what almost no student needs. *"The reload may stop this tutorial. Restart it the same way you started it"* fails on both counts. The exception is a mistake that many students make, as in the list above.

### Submission evidence

CP/CR means **Copy/Paste the Command/Response**. Use CP/CR only for terminal or R Terminal submissions where students paste both the command they ran and the response they got. Do not add extra wording like "the command and response" or "the terminal output"; that is already implied by CP/CR. Students already know what CP/CR means (§1, *Assumed skills*), so do **not** explain it; just use the shorthand. Put the `CP/CR.` instruction on its own line at the end of the prompt.

**The evidence forms.** Pick the form by what the exercise does. **There is no copy-from-HTML form.**

- **A plot or map → a screenshot.** The student renders, then takes a screenshot of the plot in the rendered page and pastes it: a screenshot question (below). The picture is what the exercise is about, so the student's plot and our `echo = TRUE` answer, code and plot, sit side by side.
- **Anything else done in the QMD → `show_file("analysis.qmd")`** (CP/CR) — the default, and by far the most common. The student edits the working chunk and renders to see the result in the HTML (that is their feedback loop), then submits the chunk's *code*, so their code and our `echo = TRUE` answer sit side by side. This holds **whatever else the chunk produces** — a printed tibble, a `summary()`, a `dbListTables()`, a lazy-table preview, a single collected value. Do **not** ask the student to copy printed output from the HTML, and do **not** treat "printed data" as a separate form. (R Terminal.)
- **File contents → `show_file()`** (CP/CR) — `show_file(".gitignore")` and other files without code chunks, which print whole. A variant of the above. (R Terminal.)
- **File-set change or operational step → bash Terminal command → CP/CR.** When the exercise mostly changes the set of files (or is best examined from the shell): `ls` after creating `data/` or after a cache directory appears, plus `quarto render`, `quarto publish gh-pages`, `git add/commit/push`, `pwd`. The student runs the one command in the bash Terminal; the command and its response are the evidence.
- **Commit and push → `git log --oneline -3` in the bash Terminal → CP/CR.** A mid-tutorial commit question gives the commit message in a ```` ```default ```` block, then asks for `git log --oneline -3`; our answer is a faked `{.output}` transcript in which the log's top line carries that message. Never *"CP/CR, or write a short note describing how you committed and pushed"*: prose proves nothing. The Summary's final commit is evidenced by the committed file's GitHub URL instead (see *Summary exercises*).

**Screenshot questions, and the how-to.** A screenshot question adds `allow_image = TRUE, allow_text = FALSE` to `question()`. It is the evidence for every plot and map, and for web pages and other things that do not copy as text. Taking a screenshot and pasting it is an assumed skill (§1), so no tutorial after a collection's first (§1, *Assumed skills*) explains it, repeats the key combinations, or paraphrases them. The question just says what to capture: *"Take a screenshot of the plot in your rendered page and paste it below."* Use one, too, when nothing else can verify a step (signed in, a window open), or when a run of small steps ends in one screen that looks right only if all of them were done. Ask for one specific screenshot, never a choice.

**Answer a screenshot question with a picture.** When students submit a screenshot, our answer should look like it, so that they can compare the two at a glance. Do not type out the text of the page, or describe what the screenshot should show, in place of the picture. Show only the document or the part of the page that matters. Students often capture their whole screen, and that is fine. Make the picture from the real page, in the state it has at that exercise. Words may follow the picture, to point out what to notice. The exception is a plot or map: our `echo = TRUE` answer chunk already draws it, so it needs no separate picture unless the question is about the whole page.

**Showing our answer.** Almost every exercise should be followed — as the *first* thing after the student submits and clicks Continue — by **our answer**, in the §3 form (an unlabeled `echo = TRUE` chunk). The `echo = TRUE` chunk shows code and its result with no prompt, because it stands for what the student's page contains. An answer that comes from a terminal is a transcript, with its prompts (next paragraph).

**An answer from a terminal looks like the terminal.** When students copy a command and its response, our answer (unless it is a live `echo = TRUE` chunk, as above) is a ```` ```{.output} ```` block that shows what students type and see: the prompt with the command, the result, and then the next, empty prompt. Seeing the command and its result in context helps students more than the result alone. In the bash Terminal:

````
```{.output}
analysis-1 $ ls
AGENTS.md  work_files  work.html  work.qmd
analysis-1 $
```
````

The R Terminal works the same way, with its own prompt:

````
```{.output}
R 4.6.2> getwd()
[1] "/workspaces/analysis-1"
R 4.6.2>
```
````

- The bash prompt names the folder the student is really in at that step (§6, *Conventions for prompts and answers*).
- We can't run these commands in a live chunk, so the result is our best guess at what the command prints. Never leave it as prose ("Your `data` directory should now include `X`").
- Cut a long result with a line of `...`, but keep the first prompt, the command, and the last prompt.
- Follow the answer with a `###`, so the student presses Continue again before the knowledge drop.

**The two `show_file()` usages — and how the faked answer differs.** `show_file()` is called one of two ways, and our faked answer differs by which:

- **`show_file("analysis.qmd")`** — no `chunk` argument. `chunk = "auto"` resolves to `"Last"` for any file with code chunks, so this prints only the *inner lines* of the last chunk (its `#|` options and code), with no ` ```{r} ` fence. This is the default evidence. Our answer is the live `echo = TRUE` chunk when the code has a result worth showing. Otherwise it is a transcript: the prompt with the `show_file()` call, those inner lines, and the next prompt. It is **not** a whole-file check: a tutorial whose shown answer is the entire QMD against this call is wrong.
- **`show_file("analysis.qmd", start = 0)`** — the *entire file*: YAML, prose, and every chunk with its fences. (`chunk = "All"` prints every chunk's inner lines without the prose. Don't ask for a chunk by its label, because the AI chooses the labels.) No tutorial asks for the whole QMD any more: the Summary collects the committed file's GitHub URL instead. A file with no code chunks — `.gitignore`, a `.yml` — prints whole with no argument. If a whole QMD ever is the answer, put it in a four-backtick ```` ````{verbatim} ```` block, which shows the inner fences without running them.

**Never leave a *literal* own-line ` ```{r} ` or ` ``` ` fence inside an ordinary answer block.** A last-chunk answer has no fence to reproduce (`show_file` returns the inner lines only), so this rarely comes up. An answer that must show fences — a whole file, or a chunk with its header — goes in a four-backtick ```` ````{verbatim} ```` block. The older `<pre><code>` form with `&#96;` entities is retired; `check_tutorial()` flags it.

So for a question whose evidence is `show_file("analysis.qmd")` on the chunk containing `#| message: false` and `library(tidyverse)`, our answer is:

````
```{.output}
R 4.6.2> show_file("analysis.qmd")
#| message: false
library(tidyverse)
R 4.6.2>
```
````

**The "if your result doesn't match ours, replace your code" fallback is now rare — and never a second paste.** We ask a question, then show our code and its result (the `echo = TRUE` answer). Most of the time that is the end of it: the next exercise rewrites the chunk anyway, and small differences from our code don't matter. Only when it genuinely matters — we are about to **save an object whose shape the rest of the section depends on** (a cached data pipeline) — do we add a short line asking the student to compare, and, if their result differs, replace their code with **the code we just showed above**. Never re-paste the code in a second block, and never make the student paste two pieces; if anything is pasted at all, it is one chunk. And keep **caching a separate question** — never fold "add `#| cache: true`" into the copy-our-code question.

**Two terminals, two roles.** The **R Terminal** is for `show_file()`, the occasional package install, and the occasional look at an intermediate object (see §2, *Almost everything happens in the QMD*); that last one's CP/CR is acceptable evidence. The **bash Terminal** carries the shell steps listed above. Prefer it for anything shell-shaped (create a `data/` directory and confirm with `ls`, not R-Terminal `dir.create()`), because building bash-Terminal fluency is itself a goal.

### Prose and formatting

Prose, formatting, and tool names follow the [style rules](style.md) §1–§3. Two additions for tutorials:

- The style rule against semicolons applies to knowledge drops above all.
- Abbreviation: CP/CR = Copy/Paste the Command/Response (see *Submission evidence*).

---

## 6. Mechanics and checking

### Code chunk conventions

- **Every chunk has a `#| label:` on its own line inside the chunk**, never the inline `{r label}` form. The question chunk is `section-name-N` and our answer chunk `section-name-N-answer` (`billboard-3`, `billboard-3-answer`). When an exercise is added, removed or moved, or a section renamed, renumber the labels after it to match.
- **Number exercises and labels by hand.** learnr2 has no `make_exercise()` or `check_current_tutorial()`. `learnr2::check_tutorial()` reports a missing, inline, or duplicated label, but renumbers nothing.
- **`#| echo: false` on every widget chunk** — `student_info()`, `question()`, `download_answers_button()`, `tutorial_options()` — so the student sees the widget, not the call. Our answer chunk is `#| echo: true`.
- There is no global `echo` setting: each chunk says what it is. The routine `#| echo: true` chunk is our answer shown after the question (see §3 and *Submission evidence*).
- **Per-chunk options use Quarto's `#| key: value` syntax on lines inside the chunk** ([style rules](style.md) §4). So the answer chunk is

  ```
  ```{r}
  #| label: section-name-N-answer
  #| echo: true
  # our code
  ```
  ```

  not `{r section-name-N-answer, echo = TRUE}`. This is the canonical style across the curriculum, and `check_tutorial()` flags an inline label — use it for `echo`, `message`, `warning`, `cache`, `eval`, and every other chunk option.
- **Code style** — the native pipe, one pipe expression over intermediate variables — follows the [style rules](style.md) §4. It matters most in answer chunks, which students study.
- Images are plain Markdown, `![](images/thing.png){width=90%}` — no chunk, nothing to label or hide.
- Avoid exercise code chunks. Use question chunks for evidence submissions and answer chunks for our example output.
- Students evolve one working chunk per topic rather than adding a chunk per exercise; a finished `analysis.qmd` is the chunk that loads the packages plus roughly one chunk per topic (plus any separate data-download/preparation chunks). See *One evolving working chunk per topic* (§2).
- **Boilerplate.** `## Student Information` holds `learnr2::student_info()` (`student-information-1`). The closing section, `## Your Answers`, holds the minutes question (`your-answers-1`) and `learnr2::download_answers_button(filename_prefix = "<name>")` (`your-answers-2`). `check_tutorial()` checks that both are present. There are no child documents.

### Setup chunk

This section is about the tutorial's own source file. **Students never hear about a "setup chunk."** It was a feature of R Markdown, and Quarto has no such thing. A student's document has an ordinary code chunk that loads the packages. Call it that.

```{r}
#| label: setup
#| include: false
knitr::opts_chunk$set(out.width = "90%")
library(tidyverse)
# ...the other libraries our answer chunks need...
# ...the data objects our answer chunks use, read as data/<file>...
```

It runs once, when the tutorial is rendered, never in the student's browser. Pre-compute only what our answer chunks need to show examples after submission; do not load data merely to support student exercise code chunks. Nothing from learnr belongs here — no `library(learnr)`, no `tutorial.*` options. The one document-wide chunk option is `knitr::opts_chunk$set(out.width = "90%")`, which sizes our plots like the tutorial's images (*Images*). It changes only how large a plot is shown, not what it shows. Tutorial-wide switches go through `learnr2::tutorial_options()` in its own `#| echo: false` chunk, at most once, never a new YAML key; the defaults (`require_submission = TRUE`, `allow_skip = FALSE`) are what we want.

### Answer chunk output

Answer chunk output should be scannable in a few seconds. If it scrolls, it is too long. Apply these fixes before committing:

**Wide tibbles (many columns)** — `glimpse()` prints one line per column; on a 79-column dataset that is 81 lines. Print the tibble directly instead (`billboard`, not `glimpse(billboard)`): tibbles auto-truncate to 10 rows and summarise extra columns on one line. Reserve `glimpse()` for narrow datasets (≤ ~15 columns) where the column-by-column view is genuinely useful.

**CSV column-spec messages** — `read_csv()` prints a column-spec block (one line per column) before the tibble. Suppress it with `show_col_types = FALSE`:

```r
read_csv("data/music.csv", show_col_types = FALSE)
```

**Long model or computation output** — wrap with `suppressMessages()` or redirect progress with `refresh = 0, silent = 2` (for **brms**). Only show the final object students need to check.

**Plots** — always fine; they produce a single visual, not scrolling text.

**The rule of thumb**: if the rendered answer chunk output is taller than a laptop screen, shorten it.

### Data handling

- The general data rules — no fragile URLs at render time, the full dataset, no hidden limitations, recorded provenance — are in the [style rules](style.md) §5. What follows is specific to tutorials.
- **A tutorial's own source data lives in a `data/` directory inside the tutorial folder** — `inst/tutorials/<name>/data/<file>`, next to `<name>.qmd` and alongside `images/`. The package's setup and answer chunks read it with the *same relative path a student writes* — `read_csv("data/music.csv")`, not `../../extdata/...` — because a tutorial renders with its own folder as the working directory. Putting the data where the student puts it makes our answer code identical to the student's code. Document each file's provenance in a short `data/README.txt`, which ships with the package beside the data, so the package tests can check that every data file is documented.
- **Student-facing download URLs point at that same in-tutorial location on GitHub** (`.../raw/refs/heads/main/inst/tutorials/<name>/data/<file>`). Students download into their own project's `data/` directory and read `data/<file>`.
- Students usually create their own `data/` directory inside their project and download or copy data there.
- **Match the download instruction to where the tutorial sits in the sequence.** In a student's *earliest* data-science tutorials, an explicit, working command — `download.file("<url>", "data/<file>")` — is a helpful scaffold; giving it is fine. In later tutorials, just tell them to download the file from the stable URL into their `data/` directory and let them choose whether to run `download.file()` themselves or ask AI to fetch it — they will usually ask AI, which is fine. Either way, confirm with `ls data` and show that the file is now present. (A tutorial where the download *mechanics* are themselves the lesson always spells out the command.)
- Shipping data inside `inst/tutorials/<name>/data/` means it is built into the package, which can push a data-heavy package over CRAN's size limit. That is an accepted trade-off for having the package's code match the student's; a project records how it handles distribution (CRAN or not) in its own guide.
- **Every package of tutorials ships its own copy of the data it needs**, never reading a file from another package, and ships each file once. A file several of its tutorials use lives in the `data/` of the first tutorial that uses it; a later tutorial ships no copy. Its download prompt gives the first tutorial's URL, and its setup chunk copies the file in at render with `file.copy(system.file("tutorials", "<first>", "data", "<file>", package = "<pkg>"), "data")`, after `dir.create("data", showWarnings = FALSE)`. Rendering works on a copy of the tutorial's folder, so the copy never reaches the package, and answer chunks still read `data/<file>`. The `think.stats` package is the working example, tests included.
- **Data files ship byte for byte.** The package's `.gitattributes` holds `inst/tutorials/*/data/** -text`, and `.Rbuildignore` lists `^\.gitattributes$`. Otherwise Git on Windows checks text data out with CRLF line endings, which some readers keep: rvest read a saved page's dates as `"\r Released: 1999-05-19\r"` and failed to parse them (`wickham.r4ds`).
- When a teaching dataset is incomplete, sampled, capped, or otherwise artificial, build an exercise path that lets students discover the limitation themselves (§4, *Analysis path*).

### Data from an API

Some tutorials have students request data live, from an API that needs a key, such as the Census Bureau's. The tutorial itself must still render with no key and no network, because CI has neither and the style rules ban web calls at render time. So **each request is made once, by us, and its result saved** as `inst/tutorials/<slug>/data/<object>.rds`.

- **The setup chunk reads each file**, with the exact request and `write_rds()` line that made it recorded in a comment directly above, so anyone can remake it:
  ```r
  # born_in_mexico <- get_acs(geography = "state", variables = "B05006_150",
  #                           year = 2020)
  # write_rds(born_in_mexico, "data/born_in_mexico.rds")
  born_in_mexico <- read_rds("data/born_in_mexico.rds")
  ```
  Keep a script that re-runs every recorded request and reports whether each result is the same as the saved file ([`walker.census/tools/check_saved_data.R`](https://github.com/learnr2-tutorials/walker.census/blob/main/tools/check_saved_data.R) is one), and run it after writing a tutorial.
- **The saved object has the name the student gives theirs**, so our answer chunks are the code a student writes.
- **Our answer to a request exercise is not a live chunk.** It is the `show_file()` transcript of the chunk's code in a ```` ```{.output} ```` block, followed, when the exercise prints the result, by a live `#| echo: false` chunk that prints the saved object.
- **Sort a request whose rows come back in no fixed order**, in the prompt and in the recorded request, so the student's first rows match ours and the check script does not report a difference.
- **Spatial data is saved the same way**, with `compress = "xz"`. Mind the size, since the files ship in the package: prefer the source's smaller requests, and generalized boundaries.
- **The key.** The first tutorial that makes a request installs the key, in an Introduction exercise after the library exercises: the signup link, the full command, and a check that prints `[1] TRUE`, such as `nzchar(Sys.getenv("CENSUS_API_KEY"))`. Later tutorials assume the key (§7, *A tutorial builds on the ones before it*). Each one that makes a request ends its Introduction with a short exercise that names the tutorial that installs the key and runs the same check, so a student without one finds out before the first request fails. Never put a key in a tutorial, an answer chunk, or the repo, and test that none is there. A tutorial that makes no request has no key exercise.
- **A student's numbers can differ from ours** when the provider revises a dataset. That is expected and needs no comment.

### Images

- Store in `images/` directory alongside `<name>.qmd`.
- Include with plain Markdown, `![](images/example.png){width=90% fig-alt="…"}`. There is no chunk to label or hide, and the width attribute keeps the image a sensible size on screens of any width.
- Crop a screenshot to what its sentence is about: the menu, the panel, or the button in question. It shows no email address.
- **All the pictures in a package show the same GitHub account**, and at the very least all the pictures in one tutorial do. Choose an account whose name looks like a student's, and use it for everything: screenshots, example output, and sentences such as "with your username in place of ...". A picture that shows another account must be retaken, never edited.

### Alt text

**Every graphic we put in a tutorial has alt text: every plot, map, and image.** A chunk that draws one, which is usually our answer chunk, carries `#| fig-alt:` after its label. An image carries a `fig-alt` attribute (see *Images*). A screen-reader user gets the alt text in place of the picture, so it has to carry what a sighted student takes from it.

- **Say what kind of plot it is and what it shows**: the chart type, the variable on each axis, and what color, fill, size, and panels encode. *"Bar chart of the proportion of patients who had a stroke, by treatment group, with one panel for 30 days and one for 365 days."*
- **Then say what it shows.** For a finished plot, state the takeaway in the same terms as its subtitle. For a rough plot, describe the pattern a student can see, such as the shape of a distribution, a trend, or an outlier.
- **Only what the plot shows.** Every number and name in the alt text must be visible in the rendered output. Read the render, not just the code.
- **One or two sentences, plain text.** No Markdown, no "Image of", no "A plot showing". Start with the chart type.
- **A book figure keeps the book's alt text** when the book has one and its license allows the copy. Otherwise, write our own.

**Never ask the student for alt text.** The rule covers the graphics we include, not the ones students make. The plot a student draws in their own document needs none, so no prompt asks for it.

### Text or a screenshot, never both

**Do not show the same thing twice, as text and as a screenshot of that text. Keep the screenshot.** A student who is watching the Terminal recognizes the picture at once, and a second copy is only more to read. Check that the screenshot shows everything the text did and is still current, and put the words that matter in its alt text. Two things are still text, with no screenshot: a command or prompt that students copy, and our answer to a CP/CR question, which students compare with what they pasted.

### Displaying code verbatim in tutorials

Every fenced block names what it is (learnr2's "Code, commands and output" convention, which `check_tutorial()` enforces): a command to type carries its language (```` ```r ````, ```` ```bash ````, ```` ```yaml ````), text to type that is in no language — a commit message, a `.gitignore` line, a URL — is ```` ```default ````, and anything the student compares against — our answer after Continue, a transcript, an `ls` listing — is ```` ```{.output} ````. Never a bare ```` ``` ```` fence, and never `<pre><code>` with `&#96;` entities (the pre-learnr2 form). When it is not obvious where a command runs, label its block: ```` ```{.bash filename="bash Terminal"} ````.

When the content represents a **single** QMD chunk (our answer for a `show_file("analysis.qmd")` question that is not a live `echo = TRUE` chunk), include only the **code inside** the chunk — `#|` options and code lines — in a ```` ```{.output} ```` block, and **omit the ` ```{r} ` opening and ` ``` ` closing wrappers**. That is what `show_file()` prints, and with no fence there is nothing for knitr to misparse. The prompts go around it, as in any transcript (§5, *Submission evidence*):

````
```{.output}
R 4.6.2> show_file("analysis.qmd")
#| message: false
library(tidyverse)
R 4.6.2>
```
````

When the content must show chunk fences — a whole QMD file (`show_file("analysis.qmd", start = 0)`, which no Summary asks for any more), or a chunk with its header — put it in a four-backtick ```` ````{verbatim} ```` block. Quarto displays its contents literally, inner ` ```{r} ` fences included, without running them:

`````
````{verbatim}
---
title: "Baseball"
---

```{r}
#| message: false
library(tidyverse)
```
````
`````

Inside these blocks, placeholders such as `<your name>` and `<your-github-username>` are plain text; nothing needs HTML escaping.

**Wrap long lines of code, but not output.** VS Code wraps a long line in a file, so a tutorial should too. A line that runs off to the right confuses students. Set this in the YAML header of every tutorial:

```yaml
format:
  live-html:
    code-overflow: wrap
```

This wraps the blocks that hold code, files or text to type, including ```` ````{verbatim} ```` blocks. It changes only the display: a wrapped line still copies as one line. ```` ```{.output} ```` blocks do not wrap, and should not, because wrapping scrambles the columns of a wide table. An early tutorial in a collection explains wrapping once, beside a picture of a wrapped line in VS Code: the line has one line number, so it is still one line.

When showing multiple commands for students to copy/paste, make sure they render as separate lines. Do not let Markdown collapse separate commands into one paragraph.

### Conventions for prompts and answers

- **Only the last chunk.** `show_file("analysis.qmd")` shows only the last chunk, so never ask the student to edit a chunk that is not the last one: the evidence would show the wrong chunk. Refine a chunk while it is still last, and start a new one when the topic moves on.
- **An answer chunk has no option the student was not told to set.** Quarto does not echo `#|` lines, so a hidden `#| fig-width: 8` or `#| message: false` gives us a page the student cannot get: a clipped subtitle, or a message above the table. If the answer needs an option, the prompt asks for it. Otherwise make the code work at the defaults: wrap a long title or subtitle with `\n`, and use `.by` in `summarize()` so no regrouping message appears. `#| fig-alt:` is the exception, since it changes nothing the student sees.
- **A cached chunk replays its warnings on every render.** When a chunk warns, the exercise that caches it also has the student add `#| warning: false`.
- **The bash prompt in a faked answer** is the working directory's basename, a space, and a dollar sign: `hello-data $`, and `~ $` in the home directory. Never GitHub's stock long prompt, and never a bare `$`. The R prompt is the R version and `>`, such as `R 4.6.2>`, never a bare `>`. Use the version students have now, which is the one in the course's Codespace image, and the same one throughout a collection. When the image moves to a new R, search every tutorial for the old number (`grep -rn "4\.6\." inst/tutorials`), and change it in the prompts, the prose, and any printed version string or release date. Retake pictures that show it.
- **Refer to a tutorial by its title** in prose, never its directory name. Quote a title written out as one (*the API key that you installed in "Census and R"*). Short attributive references (the Hello Data tutorial) stay unquoted. Keep the directory name for paths, URLs, `run_tutorial()` calls, and ids.
- **Every plot a topic finishes** gets `theme_minimal()`, or `theme_void()` for a map (style rules §6), and the prompt that finishes it asks for that theme, alongside the title, subtitle, and caption.

### Authoring with AI agents

When changing or creating subject-area tutorials, use an AI agent iteratively:

- Ask the agent to inspect the existing tutorial and propose changes before editing.
- Correct the agent's plan when it misses project rules, especially the render + Live Server workflow, no exercise code chunks, data handling, and knowledge drops.
- Make one section correct first. Render it, inspect the result, and revise before applying the same pattern elsewhere.
- Ask the agent what it will do in the next section before it edits.
- Keep expected output, prose, prompts, knowledge drops, and displayed example plots in sync when the data or analysis changes.

### Checking a tutorial

**Check statically after every change. Render only when asked.** Run `learnr2::check_tutorial("inst/tutorials/<name>")` after every change. It is fast and catches broken labels, missing `echo: false`, and boilerplate errors. A real render is slow, so do one only when the person you are working for asks; CI renders every tutorial on every push. A tutorial should render in **not much more than 15 seconds**. If it takes much longer, treat that as a signal (an uncached slow chunk, an accidental web call) worth fixing.

**Always confirm numbering after adding, deleting, or reordering exercises.** Exercise headers (`### Exercise N`) and chunk labels (`section-name-N`, `section-name-N-answer`) must stay sequential and in sync within each section. Confirm it by reading the file; `learnr2::check_tutorial()` reports a missing or duplicated label but does not renumber.

1. **Static checks**: `learnr2::check_tutorial("inst/tutorials/<name>")` — labels, `echo: false` on widgets, boilerplate, bare fences, packages. Run it constantly while authoring.
2. **Real render**: `learnr2::render_tutorials("inst/tutorials/<name>")` — open the resulting HTML in a browser.
3. **Full check**: `devtools::check()` (`Cmd/Ctrl + Shift + E`) — must pass before any PR.
4. **Student perspective**: `devtools::load_all()` then `learnr2::run_tutorial("<name>", "<your package>")`. Without `load_all()`, `run_tutorial()` reads the *installed* copy, not your working files.

The package's tests run `check_tutorial()` and `render_tutorials()` over every tutorial (`learnr2::available_tutorials(package = "<your package>", type = "quarto")$path`), so a tutorial that fails either fails `devtools::check()`.

These checks find broken files. To find steps that no longer work and screenshots that are out of date, an AI completes the tutorial as a student would. [`checking.md`](checking.md) explains how. That is a separate job, done when someone asks for it.

---

## 7. From source to tutorial

Every tutorial starts from a source. Most often it is a book chapter. It can also be an article, or simply a statistical concept that someone wants taught. The source decides where the tutorial's content comes from. The rest of this guide applies the same way whichever source you start from.

### A book chapter

*"Here is a book chapter. Make a tutorial."* This is the most common request. The chapter usually comes from someone else's book, such as [*Introduction to Modern Statistics*](https://openintrostat.github.io/ims/) by Mine Çetinkaya-Rundel and Johanna Hardin.

**One tutorial per chapter, by default.** A book becomes one tutorial package, with one tutorial per chapter, in the book's order. The writer may choose otherwise, such as two tutorials for a long chapter or one for two short ones. That choice goes in the project guide, and the rules below adapt to it. A split chapter's tutorials, for example, take consecutive `ordering` values, which then no longer match chapter numbers.

- **Directory**: a slug of the chapter title, with no chapter-number prefix (Chapter 1, "Hello data", is `hello-data`). Keep it short enough that no file in the built package has a path over 100 bytes, the limit for portable tarballs: the name appears twice in its own `.qmd`'s path, so about 30 characters is the most a directory name can be. Shorten the slug when needed (`linear-regression-single`, not `linear-regression-with-a-single-predictor`).
- **Title**: the chapter title in Title Case, even when the directory is shortened.
- **Order**: the chapter number, set in the YAML header as `learnr2:` / `ordering: <chapter>`.
- **Work repo**: the student's repo is named after the directory (§4, *Introduction exercises*).
- **Length**: two topics and 25 to 35 exercises (§4).

**Read the chapter's source, whole, before designing anything.** Most open books are written in R Markdown or Quarto, with the source on GitHub. Work from that file, not the web page, so that every sentence you copy is exact and every figure is the original.

**Link the exact chapter.** The Introduction's first sentence is *"This tutorial covers [Chapter N: Title](url) from [*Book Title*](url) by Author and Author."* (§4, *Companion-text link*). Its second says what students will learn. The Summary repeats that paragraph in the past tense ("covers" becomes "covered"), without the links ([style rules](style.md) §2), then points to one or two of the best further readings, ideally a source the chapter cites that an earlier knowledge drop already mentioned.

**A tutorial is an analysis of one or two datasets, not a tour of the chapter.** A tutorial that gives every example in the chapter its own exercise has nothing to discover, and its final page shows whatever came last. Instead:

- Pick, per topic, one or two of the chapter's datasets or requests that reward a closer look. The student loads or requests each once and spends the rest of the topic on it: print it, count it, sort it, find what is odd about it, plot it, improve the plot.
- Build the path around a discovery the chapter's data supports (§4, *Analysis path*).
- The chapter's other examples become knowledge drops, attached to the exercise whose output they illuminate.

**Follow the chapter.**

- **Its order.** The chapter's sections become the tutorial's topics, in the same order, merged into two. The one license to reorder within a chapter is to let a topic end on its plot.
- **Its data.** Every dataset a tutorial uses is one the chapter uses, so the tutorial and the chapter tell the same story. Keep the chapter's places, variables, and years, and state the year in the prompt, since defaults move. When the chapter gives data only as a table or as counts, build a small CSV with the chapter's exact numbers and record that in `data/README.txt`.
- **Its schedule.** Ask only about concepts this chapter or an earlier one introduces (§4, *Don't quiz concepts the student hasn't reached*). Skills students bring from earlier courses, such as the tidyverse, are fair game even when the book teaches them later.
- **Its kind of exercise.** When the chapter works a formula by hand, or runs a simulation on made-up numbers, the tutorial may do the same, even though no dataset is involved. If the author thinks an example is worth working through, we want students to try it. We defer to the author's judgment.
- **Not its outdated code.** Packages change after a book is written. Follow each package's current version: write its current syntax, follow a function's current behavior, use a bug fix the book could not, and never copy a book sentence that names a removed or renamed argument. The project guide records the package versions it requires, in `DESCRIPTION` and in prose, and the book's version where it differs.
- **Not its exercises.** A book's end-of-chapter exercises are usually open-ended, with no answer to compare against, so they are not ours to assign.

**A tutorial builds on the ones before it.** A book's chapters assume the reader has read the earlier ones, and its tutorials assume the student has done the earlier tutorials. A tutorial may use, without comment, what earlier ones taught: the chapter 6 tutorial need not work, or make sense, for a student who skipped chapters 1 to 5. One-time setup, such as an API key, is taught once, in the first tutorial that needs it. A later tutorial that relies on it says so and names the tutorial that teaches it, rather than repeating the steps. A skill or idea an earlier tutorial taught is different: use it, with a short reminder when one helps, and do not point back (§5, *Mentioning other tutorials*). The collection's homepage names every tutorial that later ones depend on (§8, *The homepage: suggested paths*).

**Use the book's own words.** Students usually don't read the chapter, so the knowledge drops carry its most important ideas, in its own terms (§5, *Knowledge drops*). How much text we may copy, and whether we may change it, depends on the book's license (*The source's license*, below). Within that limit, the more of the book that reaches students, the better, but a knowledge drop is still at most two sentences, so the job is to pick the chapter's best sentence for each exercise.

- The usual drop is one book sentence plus one of ours, which ties the book's sentence to the output the student just produced, with a number from that output.
- **No quotation marks.** A sentence copied from the book is the tutorial's own prose, not a quotation. Italicize a term where the book defines it in bold.
- **Acknowledge once.** The Summary's last paragraph credits the book for every sentence and figure the tutorial copies, so no single sentence or figure carries its own credit. Its wording depends on the license.
- **Other sources keep their quotation marks.** A help page, a paper, or an agency's web page is quoted as usual.

**The book's figures.** Students skip a third sentence but look at a figure, so a knowledge drop may be one of the book's figures plus at most two sentences, when the license allows copying figures.

- **Which.** Use the book's *diagrams and screenshots*: figures that teach something no dataset produces, like a tree of variable types or a screenshot of a data portal. Never copy a plot of data, a map, or a table as an image. If a tutorial wants one, it builds it from R code. Leave out any figure the book credits to someone else: it is not the book's to license.
- **Where.** In the drop of the exercise whose output it explains, with sentences that tie it to that output.
- **Source.** The book's repo: rendered figures (often under `_freeze/<chapter>/figure-html/`) and hand-made images (often in `images/` or `img/`).
- **Size.** Shrink each so its longer side is at most 1600 px, but only when it is larger (`sips -Z 1600` enlarges a smaller image), and compress it (`pngquant --quality=80-95 --strip`). A line diagram ends up around 10 to 50 KB.
- **File.** `inst/tutorials/<slug>/images/fig-<name>.png`, where `<name>` is the book's own figure label or file name, with a `fig-` prefix. `inst/COPYRIGHTS` covers every `images/fig-*.png` by that name, so a book figure must use it and nothing else may.
- **Markup.** A Markdown image with no caption, since the Summary's acknowledgment credits it, and alt text (§6, *Alt text*): `![](images/fig-variables.png){fig-alt="Types of variables are broken down into numerical and categorical."}`.

### The source's license

Read the source's license before writing anything, and record it in the project guide: its name, version, and link, and which of the rules below it puts the project under. Where the book's website and the license file in its repo disagree, cite the website and say so.

The package itself is MIT. Whatever it copies from the source stays under the source's license. Three files record that: `inst/COPYRIGHTS` (which names the copied material, such as `images/fig-*.png` and the copied sentences), the DESCRIPTION `Copyright:` field, and `LICENSE.md`.

**CC BY, CC BY-SA, CC BY-NC, or CC BY-NC-SA: copy and adapt.** We may copy the book's sentences and figures and change them to fit, with attribution.

- Adjust only what the new context needs: case, punctuation, a pronoun, a singular for a plural. "This chapter introduced…" becomes "This tutorial introduced…".
- **The chapter's own summary.** When a chapter ends with a summary paragraph, the tutorial's Summary copies it, as plain prose between the past-tense paragraph and the further readings. Cut any claim about material the tutorial did not cover, and reword references to figures and other chapters, or cut them.
- **Under SA** (BY-SA or BY-NC-SA), the copied sentences and figures stay under the book's license.
- **Under NC** (BY-NC or BY-NC-SA), the package, and anything built from it that carries the book's sentences or figures, may never be sold.
- **Acknowledgment**: *"Many sentences in this tutorial, and its figures, come from the chapter, used under the book's [CC BY-SA 3.0 license](https://creativecommons.org/licenses/by-sa/3.0/)."* Name the book's own license and version, linked to its deed, such as [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Say "its figure" when there is one, and drop the figures clause when there are none.

**CC BY-ND or CC BY-NC-ND: unaltered or not at all.** We may share the book's text and figures, whole or in part, but not adapted. These rules follow from the license. Breaking one breaks the license.

- A sentence goes in **exactly as the book has it**, with its Markdown (bold package names, backticked code, italics), or the sentence is entirely our own. Never adapt one: no changed pronoun, no "tutorial" for "chapter", no trimmed clause, no merged sentences.
- A part of a sentence is allowed, but only as an unbroken run of the book's words, and only where it reads naturally. Prefer whole sentences.
- **Skip sentences that need repair**: one with a citation (`[@author2021]`), a cross-reference (`\@ref(...)`), or a reference to a table or figure the tutorial does not show. A sentence that opens with "This" or "It" works only if our previous sentence supplies what it points at.
- **Figures are whole**: never cropped, redrawn, recolored, or annotated. Resizing and compressing are technical changes, which the license allows.
- **No chapter summary paragraph**, since fitting it to the tutorial would adapt it.
- **Check every tutorial** with a script that labels each prose sentence `BOOK` (found exactly in the chapter's source) or `OURS`. A sentence you meant to copy that comes back `OURS` has been altered: fix it or rewrite it as your own. [`walker.census/tools/verbatim.py`](https://github.com/learnr2-tutorials/walker.census/blob/main/tools/verbatim.py) is one: copy it into the project's `tools/` and build-ignore that directory.
- **Under NC**, the package, and anything built from it that carries the book's sentences or figures, may never be sold.
- Keep each excerpt short, attributed, and in service of an exercise. The Creative Commons FAQ says an unaltered excerpt used "to illuminate an idea or provide an example in another larger work" is generally not an adaptation.
- **Acknowledgment**: *"Many sentences in this tutorial come from the chapter, unaltered, used under the book's [CC BY-NC-ND 4.0 license](https://creativecommons.org/licenses/by-nc-nd/4.0/)."* With figures: *"Many sentences in this tutorial, and its figures, come from the chapter, unaltered, …"*.

**All rights reserved, or no license stated: restate.** Restate the chapter's points in our own words, and copy no figures. A short quotation, in quotation marks and attributed, is fine where the exact wording matters, as with any source. There is no acknowledgment paragraph beyond the Introduction's link.

A project's tests check that every tutorial carries its license's acknowledgment.

### An article

*"Here is an article. Make a tutorial."* An article — a paper, a report, a piece of data journalism — works like a book chapter. Link it in the tutorial's first sentence, follow its argument in order, and pull its key points into the knowledge drops. Its license decides how much text we may copy and whether we may change it (*The source's license*). Use the article's own data when it is published. When it is not, propose a public dataset that lets students test the article's main claim, and agree on it with the person before writing.

### A statistical concept

*"We want to teach selection effects using baseball data. Make a tutorial."* There is no text to follow, so do not start writing. First settle these with the person, which usually takes some back-and-forth:

- **The example and the dataset.** Propose a few candidates. Prefer rich data with an anomaly a student can discover (§4, *Analysis path*). Confirm the data is available from a stable source ([style rules](style.md) §5).
- **The question and the analysis path** — what the student will find, and in what order.
- **An outline** — the tutorial's topics and the exercises in each.

Then write. The knowledge drops teach the concept itself, with its proper terms, and link a high-quality source on it ([style rules](style.md) §2).

### Choosing topics

For a book, the topic model is set: by default one tutorial per chapter, its sections merged into two topics (*A book chapter*, above). For any other kind of collection, how a tutorial's subject is chosen is **project-specific**, and the project guide defines it. Whatever the model, each topic section starts from data, follows an exploratory path, and ends with a plot whose subtitle states the takeaway — that part is universal (see the start of §4, and *Analysis path*).

---

## 8. The package

A tutorial collection is an R package in its own repo, whether it teaches R or Python (§1, *R or Python*), in the [learnr2-tutorials](https://github.com/learnr2-tutorials) organization. The current packages (see [`projects.md`](projects.md)) are the working examples of everything below. Copy their files when starting a new one.

### Naming the package

Naming is artisanal. Take time over each name, and pick a good one. The rules below are rough: they record what we have done so far, and a better name may break one of them.

The repo and the package have one name. Students type it in `library()` and in every `run_tutorial()` call.

- **Identify the source, not just its subject.** The organization will hold hundreds of collections, and many books share a subject, or nearly a title. A subject alone, such as `us.census` or `modern.statistics`, does not say which book.
- **Usually, who and then what.** A book on its own takes its lead author's surname and one distinctive word from its title: `walker.census`. A series whose books share authors takes the series name in place of a surname, since a surname would not tell its books apart: `openintro.statistics`, `openintro.modern`, `openintro.highschool`, `openintro.randomization`, `openintro.biomedical`.
- **No `tutorials`.** The organization's name says that already.
- **No initials**, unless nearly every student would know them, as with `r4ds`. `ims` means nothing to someone who has not read the book.
- **Short.** A whole book title is too long.
- **Follow R's rules for package names:** letters, numbers, and dots, starting with a letter. Use lowercase. There are no hyphens or underscores.
- **Clash with no package on CRAN or Bioconductor**, above all the one the source teaches. A companion to *Analyzing US Census Data* cannot be called `tidycensus`. Check with `"<name>" %in% rownames(available.packages())`. A name that only begins with another package's name, such as `openintro.modern` beside **openintro**, is fine.

Record each name, and any rule it breaks, in [`projects.md`](projects.md).

### Files and format

```
DESCRIPTION            Imports: learnr2 (from CRAN, no Remotes); Suggests: every package a tutorial uses
PROJECT-GUIDE.md       the project guide (§1); build-ignored
CLAUDE.md              the single line @PROJECT-GUIDE.md; build-ignored
README.Rmd, README.md  the homepage: install line, suggested paths, tutorial list; README.Rmd is build-ignored
NEWS.md                one entry per release; entries are historical, never rewritten
R/<pkg>-package.R      package documentation, including the tutorial list
LICENSE, LICENSE.md    MIT, plus the license of anything copied from the source (§7)
inst/COPYRIGHTS        what was copied from the source, and under what license
inst/tutorials/<slug>/ one directory per tutorial (§1, *Project layout*)
tests/testthat/        test-tutorials.R, and test-downloads.R if students download files
tools/                 helper scripts, such as a verbatim checker (§7); build-ignored
_pkgdown.yml           the package website, at https://learnr2-tutorials.github.io/<pkg>/
.github/workflows/     R-CMD-check.yaml and pkgdown.yaml
```

- **Each tutorial is a learnr2 Quarto document**, `inst/tutorials/<slug>/<slug>.qmd`, with `format: live-html` (and its `code-overflow: wrap`, §6, *Displaying code verbatim in tutorials*), `engine: knitr`, `learnr2: ordering: <n>`, and `toc-depth: 2` (which keeps the `### Exercise N` headings out of the sidebar) in its YAML header. Read learnr2's [`AGENTS.md`](https://github.com/PPBDS/learnr2/blob/main/AGENTS.md) before writing one: it is the authoring guide for the file format.
- **The boilerplate.** `## Student Information` holds `learnr2::student_info()`, and the closing `## Your Answers` holds the minutes question and `learnr2::download_answers_button(filename_prefix = "<slug>")` (§6, *Code chunk conventions*).
- **Never** `library(learnr)`, `library(tutorial.helpers)`, child documents, a `tutorial: id:` field, `{webr}` cells, or exercise code chunks.
- **Never mention learnr or tutorial.helpers in anything a student reads.** Students know only learnr2.
- The `_extensions/` directory and other render byproducts (`*.html`, `*_files/`, `.quarto/`) are git-ignored and build-ignored, never committed.
- A tutorial's `.qmd` file name and its `filename_prefix` always equal its directory name.

### The homepage: suggested paths

The README is the collection's homepage, both on GitHub and as the front page of its website. Besides the install line and the tutorial list, it has a section for instructors, **Suggested paths**. Many books' prefaces suggest courses, paths through the chapters for a semester. *Regression and Other Stories*, for one, suggests chapters 1 to 5 for review and then 6 to 12 for a course in basic linear regression. A collection does the same for its tutorials.

- **When the preface suggests paths**, restate them as tutorials and link the preface. Restate them in our own words unless the book's license allows copying (§7, *The source's license*).
- **When it suggests none**, propose one or two short paths from how the chapters depend on each other, or say that the tutorials follow the book in order.
- **Name every tutorial that later ones depend on**, and why, whatever path a course takes (§7, *A tutorial builds on the ones before it*): *"Later tutorials require a Census API key, so every student should complete the tutorial for Chapter 1, which installs it."*

### Suggests

**Every package a tutorial uses goes in `Suggests`**, including data packages, and nothing else goes there. `Imports` holds only learnr2. `Suggests` is the complete list of what the tutorials need, so R CMD check, which installs it, renders every tutorial, and anyone setting up an environment for students knows what to install.

A Python collection lists its Python packages in `SystemRequirements` instead (§1, *R or Python*).

A collection makes no promise about any particular student environment. Whoever runs the tutorials for a course installs the collection with its `Suggests` (`pak::pkg_install("<org>/<pkg>", dependencies = TRUE)`), and a collection is never tested against one course's image.

### Adding a tutorial

1. Read the source, whole (§7).
2. Create `inst/tutorials/<slug>/<slug>.qmd`, copying the project's reference tutorial, with `ordering:` and `filename_prefix` set.
3. Add every package its chunks use to `Suggests`.
4. Put its data in `data/` with a `data/README.txt`, or, for API data, save each request (§6, *Data from an API*).
5. Run `learnr2::check_tutorial()` and `learnr2::render_tutorials()` on its directory, read the rendered answers, and check every number a knowledge drop cites against them.
6. List it in README.Rmd (then re-render README.md), in `R/<pkg>-package.R` (then run `devtools::document()`), and in NEWS.md.
7. `R CMD INSTALL .`, then `devtools::test()`, must pass: the tests read the *installed* tutorials.

### Renaming a tutorial

A tutorial's place in the list is its `ordering:`, so reordering never renames anything. Renaming a directory fans out to: the `.qmd` file name and `filename_prefix`; the work repo's name, which is the directory name (the repo-name line, the data-directory prompt, and the example URLs); every download URL, which names the tutorial's `data/` directory; every `run_tutorial()` call; README.Rmd and README.md; `R/<pkg>-package.R`; and the project guide.

### Tests and CI

The core test is `learnr2::check_tutorials("<pkg>")`: the static checks on every tutorial, a real render of each, and a check that each rendered page's download names the package, its version, and the tutorial. Around it, `tests/testthat/test-tutorials.R` checks the rules a tutorial could drift from:

- the `.qmd` name and download prefix equal the directory name;
- no package path passes 100 bytes;
- every image and data file a tutorial names exists, and every file in `images/` and `data/` is used;
- the source's license is acknowledged (§7, *The source's license*);
- the boilerplate sections are present, and no API key appears anywhere.

A tutorial that has students download files also checks, with no network, that every download URL names a file in that tutorial's own `data/`, so a rename that misses a URL fails the tests.

CI runs `R CMD check` on Linux and Windows, which installs `Suggests` and runs the tests, so every tutorial renders there, and builds the pkgdown site.

When a check fails and its message is not enough, look in `<pkg>.Rcheck/tests/testthat.Rout.fail`, beside the package directory. `R CMD check` keeps the `<pkg>.Rcheck` folder only when it fails. Two failures are easy to miss locally:

- **A package missing from `Suggests`.** It works on your machine, where the package is installed, and fails in CI, which installs only what DESCRIPTION lists.
- **A file renamed only in case**, such as `Quarto.png` to `quarto.png`. Git on macOS and Windows may keep the old name, so CI, on Linux, cannot find the file. Rename it to a different name instead, in its own commit.
