# making-tutorials

This repo explains, mostly to AI agents, how to take a source and turn it into a
learnr2 tutorial. The source is usually a book chapter, but it can also be an
article, or simply a statistical concept. The repo also holds example tutorials
made this way. It also explains how to check tutorials that already exist, and how
to turn a package of tutorials into a companion book. It belongs to the
[learnr2-tutorials](https://github.com/learnr2-tutorials) organization and is shared
publicly so others can read, borrow, and adapt it.

**This guidance builds on [*Tutorials in the Age of AI*](philosophy.md),** an
essay that sets out the philosophy: "Students no longer code. They check." Read it
first. The guide turns it into working rules.

The guidance is plain Markdown and is not tied to any one AI tool. What is true of
only one AI's tools is kept apart, in [`agents/`](agents/README.md). Each project
keeps its own rules in a `PROJECT-GUIDE.md` (see below), and whatever instruction
file its agent reads (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`,
`.github/copilot-instructions.md`, …) only points to that file.

## What a tutorial is

An interactive learnr2 lesson that ships inside an R package. It teaches in R or in Python. A student works
through it at their own pace. Most steps have the student direct an AI to change a
QMD file, render it, and paste evidence of what they did. Then the page shows our
answer and a short "knowledge drop".

## What you will be asked to do

Most often, make a tutorial from one of three kinds of source:

1. **A book chapter.** "Here is a book chapter. Make a tutorial." This is the most
   common request. Current examples:
   [`openintro.modern`](https://github.com/learnr2-tutorials/openintro.modern), with one
   tutorial per chapter of
   [*Introduction to Modern Statistics*](https://openintrostat.github.io/ims/) by
   Mine Çetinkaya-Rundel and Johanna Hardin, and
   [`walker.census`](https://github.com/learnr2-tutorials/walker.census),
   with one tutorial per chapter of
   [*Analyzing US Census Data: Methods, Maps, and Models in R*](https://walker-data.com/census-r/)
   by Kyle Walker.
2. **An article.** "Here is an article. Make a tutorial." A paper, a report, or a
   piece of data journalism works much like a book chapter.
3. **A statistical concept.** "We want to teach selection effects using baseball
   data. Make a tutorial." Expect back-and-forth with the person before writing
   anything, to find a good example and dataset.

Or work with tutorials that already exist:

- **Check them.** "Check all the tutorials in this package." Complete each one as a
  student would, compare every picture with the real screen, and fix what is wrong.
  See [`checking.md`](checking.md).
- **Make or update a companion book.** "Make a book from these tutorials." See
  [`books.md`](books.md).

## Start here

1. Read [*Tutorials in the Age of AI*](philosophy.md), the philosophy behind it all.
2. Read the [guide](guide.md). §7 covers each kind of source.
3. Read the [style rules](style.md): prose, facts and links, formatting, code,
   data, figures, and numbers.
4. Read the project's `PROJECT-GUIDE.md`, at the root of its repo.
5. To check tutorials, read [`checking.md`](checking.md). For a companion book, read
   [`books.md`](books.md). Then read the file for your AI in
   [`agents/`](agents/README.md), if there is one.

## Example tutorials

[`projects.md`](projects.md) lists every tutorial package in the organization, the
book or other source each one is built from, and each tutorial with a link to the
chapter it covers. Use those tutorials as models: when the guide and a tutorial
disagree, the guide wins and the tutorial needs fixing, unless the project's
`PROJECT-GUIDE.md` records the difference as a departure.

## How projects use this repo

The guide and style rules are the **default contract**. Every tutorial collection
also has a **`PROJECT-GUIDE.md`** at the root of its repo, always, even when it
departs from nothing. That file:

- links to this repo, which is the default wherever the project guide is silent;
- says what the guide leaves to each project, such as the sources, their licenses,
  and how topics are chosen;
- records every way the collection departs from the guide or the style rules, each
  labeled as a departure, with the rule it departs from and the reason. A gap not
  yet fixed is recorded the same way. Silent divergence is a bug.

It is build-ignored (`^PROJECT-GUIDE\.md$` in `.Rbuildignore`), because it is for
authors and does not belong in an installed package. The guide (§1, *The project
guide*) gives the details. Together, this repo, a project's `PROJECT-GUIDE.md`, and
its sources should be enough to rebuild the collection from scratch. A lesson that
applies to every project gets fixed here, not in the project.

The projects that build on this repo are listed in [`projects.md`](projects.md).

## Layout

```
README.md      this file
philosophy.md  Tutorials in the Age of AI: why tutorials look the way they do
guide.md       the tutorial guide
style.md       the style rules
checking.md    how to check tutorials by completing them
books.md       how to make a companion book from tutorials, and keep it in step
projects.md    every tutorial package in the organization, and its sources
agents/        notes for one AI each, such as Claude
tools/         helper scripts for checking.md and books.md
```

## License

[MIT](LICENSE).
