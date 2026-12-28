# Companion books

This is the guide for **turning a package of tutorials into a Quarto book**, with one chapter per tutorial, and for keeping the two in step. It is written for any AI agent. **The tutorials lead and the book follows.** To go the other way, from a book to tutorials, use the [guide](guide.md) instead.

This works for any tutorial package. Take the specifics from the tutorials themselves and from the two repositories' own guides: the tutorial package's `PROJECT-GUIDE.md`, and the book's `AGENTS.md` (section 3). **Where a repository's guide differs from this one, the guide wins.** The first book made this way is [`techne.book`](https://github.com/PPBDS/techne.book), a good model of layout and depth.

## Who the book is for

Most students do only the tutorials. The book is for two others:

- The **curious** student who wants the background and the reasons.
- The **stuck** student who needs a slower walk through the same steps.

**The test of a chapter:** a student who reads it first finds the tutorial almost trivial, because every idea, command, screen and pitfall has already been explained.

## 1. Start

1. Clone the latest `main` of both repositories, with full history. Read their guides and the package's `NEWS.md`.
2. Work out which job this is: a **new book**, **new chapters**, or an **update**. For an existing book, run the check in section 5 now. It shows how much there is to do.
3. Ask for everything needed from the person in one message, then work alone. Usually that is only:
   - for a new book, the repository name, and a yes to creating it and to publishing the site publicly
   - whether to merge once checks pass, if they haven't already said so
4. Fix nothing in the tutorials from here. If a tutorial is wrong, write the chapter correctly, and report the error so the tutorial can be fixed.

If the tutorial images may be out of date too, update those first ([`checking.md`](checking.md)). Otherwise the work on the book is done twice.

## 2. Rules for every chapter

**Match the tutorials one for one.**

- One chapter per tutorial, with the same title and in the same order. In a learnr2 package the order is `ordering:` in each tutorial's header.
- Name the file after the tutorial's folder, `<slug>.qmd`, with images in `<slug>/images/`. The order lives only in `_quarto.yml`, so moving a chapter never changes its address.
- Front matter, such as a welcome page, needs no tutorial. Record any other exception in the book's guide.

**Leave nothing out.**

- Every image in the tutorial appears in the chapter, as an identical copy under the same file name. Extra images are welcome.
- Every fact, command, shortcut, file, setting, warning and link in the tutorial appears too, including those in answers and in the short notes between exercises.

**Add what a tutorial has no room for.**

- Say what each thing is, why it works that way, what happens behind the screen, and what commonly goes wrong.
- Depth comes from facts, not padding. A chapter that only restates the tutorial in longer sentences has failed. Leave out filler, pep talk and comments about the book itself.
- Check facts that could have changed, and link to the source. If a fact can't be confirmed, leave it out.

**Explain, never ask.**

- Turn each exercise into prose: what we want, the command or prompt, the real result, what it means. Keep the tutorial's `##` sections and order. Use descriptive `###` headings in place of "Exercise N".
- Drop everything that exists only to run or grade a tutorial: question and answer widgets, name and download sections, bare `###` dividers, "paste your answer", "take a screenshot", "how long did this take".
- Where the tutorial has a student submit something, show the finished thing instead.

**Show the code, the prompt and the result.**

- Code is visible, not folded, unless the book's guide says otherwise.
- Where the tutorial has students ask an AI for something, show three things: a prompt they might write, the complete code or files that come back, and what each part does and why. The reader is learning to check AI's work.
- Run code when the book is built where practical, so results are real. Otherwise use output that was really produced, by you or in the tutorial. Never invent it.

**Sound like the tutorials.** Same names for things, same example repositories and paths, same prompts in transcripts, same rules for headings and code blocks. The [style rules](style.md) and the tutorial package's own guide have these. If the tutorials quote or adapt someone else's work, carry the credit across and keep to its license.

## 3. A new book

1. Create the repository, with the book in `book/`: `_quarto.yml`, a welcome page, `DESCRIPTION` listing the R packages that chapters use, and a `.gitignore` for the built site.
2. Write an `AGENTS.md` holding only what is particular to this book: which package it follows, its audience if different, exceptions to the rules above, and settings such as folded code. State the general rules briefly so that the repository stands alone.
3. Add the publishing workflow: on a pull request, build the book. On a push to `main`, build and publish it. Copy [`check_book.py`](tools/check_book.py) into `.github/scripts/` and run it in the workflow against a clone of the tutorials.
4. Write one chapter fully, build it, and compare it with its tutorial line by line. Settle the depth and style there before writing the rest.
5. Write the others in order, since later chapters lean on earlier ones. Open one pull request for the lot.

## 4. An update

1. Run the check. It lists changed images, and which tutorials' text has changed if the book has a `.tutorial-sync` file (section 5). Without that file, find the last synced tutorials commit from the book's own history, then read `git diff <commit> HEAD -- inst/tutorials`.
2. Copy the images with `--copy-images`. It replaces only copies that match an earlier version in the tutorials. Any it calls "the book's own version" were changed in the book: look at both before deciding, and if the book's is kept, record why in the book's guide.
3. **Look at every new picture beside its paragraph in the chapter**, even where the tutorial's text didn't change. A chapter describes its pictures in more detail than the tutorial does, so a new picture often makes a book-only sentence wrong: a button's name, the order of rows, which tab is selected, a number, a note that the picture is old. Match any change in the picture's width.
4. For each text change in a tutorial, find every place the chapter covers it, and usually there are several. Change those and leave the rest of the chapter alone.
5. A renamed, added, removed or reordered tutorial means the same for its chapter and `_quarto.yml`. Search the whole book for the old title or repository name.
6. If the same fact appears in front matter or another chapter, fix it there too.

## 5. Check

```bash
python3 tools/check_book.py <tutorials clone> <book clone>
```

The script is [`tools/check_book.py`](tools/check_book.py) in this repo. It needs only Python 3 and Git.

- **Problems** must reach zero: missing chapters, wrong order, images that are missing, unused or different from the tutorial's, leftover tutorial pieces. The only ones that may stay are exceptions recorded in the book's guide.
- **To read** is a list to judge, not to clear. It shows commands, code and links from the tutorial that aren't word for word in the chapter. Many are fine because they are worded differently. Open each one (`--details`) and add what is really missing.
- The script can't tell whether an idea was explained. For each new or rewritten chapter, go through the tutorial from top to bottom and confirm that every point has a home in the chapter.
- Older checks in a book's own repository may look only for *missing* images. Run this one as well, because it also finds images that have changed.

Then build the whole book (`quarto render book`) and look at the pages you changed. If Quarto or R isn't available to you, let the pull request's build do it, and say so.

When the book fully matches, record the tutorials commit it matches, so that the next update knows where to start:

```bash
git -C <tutorials clone> rev-parse HEAD > <book clone>/.tutorial-sync
```

Write it only after a complete update. After a partial one, it would hide what is left.

## 6. Publish and finish

1. Use one new branch and one pull request for the whole run. Say which chapters changed and why, which tutorials commit they match, and anything left undone.
2. Wait for the build and fix what this change broke. Merge once it passes, if the person has said to go all the way through without them.
3. Open the published site and confirm that the changes are there.
4. Send one short message: chapters written or updated, images replaced, errors found in the tutorials, anything not done, and the link.
5. If something general turned out wrong, fix this guide. Put details about one book in that book's guide, not here.
