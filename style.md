# Style rules

These rules cover the prose, facts, formatting, code, data, figures, and numbers of every tutorial. The code examples are in R. Where a rule has a Python counterpart, it is given beside the rule, and the guide lists the rest (§1, *R or Python*). Read this file along with the [tutorial guide](guide.md), which does not repeat these rules. A project may override a rule here the same way as one in the guide: on the record, in its `PROJECT-GUIDE.md`, with a reason.

## Contents

1. **Prose**
2. **Facts and links**
3. **Formatting**
4. **Code**
5. **Data**
6. **Figures**
7. **Numbers and math**

---

## 1. Prose

- **Short sentences are good sentences.** One idea per sentence. Do not use a semicolon unless you have a good reason to. Where you would write one, end the sentence and start another: *"AI tools read a file named `AGENTS.md` before they do anything. The file tells whichever AI you use how to work with a student."* Before you finish, search the prose and the question text for semicolons. (Semicolons inside code, transcripts, and URLs are not prose.)
- **Every sentence teaches.** A sentence stays only if it gives a fact, or tells the reader what to notice, what to do, or why. The test: delete the sentence. If nothing is lost, leave it deleted. Cut in particular:
  - commentary on the artifact itself (*"There is no magic here --- the script says so itself"*) and narration of the reader's experience (*"You will see this shorthand throughout"*);
  - reassurance and rhetorical flourishes;
  - hedging filler (*"It might be worth noting that…"*, *"As we mentioned before…"*, *"It is important to recognize that…"*);
  - self-negating tails (*"X is the habit we want to build, not the habit you have to justify"*: keep the positive statement, cut the tail);
  - restatements of what the reader has just seen or done.
- **Never delegate a step to memory.** A reader may not remember an earlier tutorial, and will not go back to it, so do not refer to one (guide §5, *Mentioning other tutorials*). Every command or click the reader must perform appears in full where it is needed. *"Cache the data the way you did last time"* is not an instruction. One-time setup that an earlier tutorial taught, such as installing an API key, is the exception: name that tutorial instead of repeating its steps (guide §7, *A tutorial builds on the ones before it*).

## 2. Facts and links

- **Don't make things up.** If you do not know an actual number, leave the fact out rather than guess. Vague assertions (*"research suggests…"*, *"most experts agree…"*) have no place. A fact worth including is specific and verifiable.
- **Say exactly what a command does, step by step.** Name each thing that it creates, changes, or connects, in order, and check the list against the command's own code or help, and its real output. Not *"`connect-repo` opens your repo,"* but *"`connect-repo` creates (or finds) a repo with the name you give it, creates a folder with the name of that repo, connects that folder to GitHub, and then places your bash Terminal into that folder."* When a command does several things, say so before students run it, and afterward point out each step in the output.
- **Link to high-quality sources:** a package's own documentation, Posit, *R for Data Science*, the original data provider, the paper itself. Never link to ad-supported sites.
- **Link to a page only once in a tutorial**, at its first mention. Later mentions, in the Summary too, have no link. Students almost never follow the links anyway. The exception is a page an exercise tells the student to open: link it each time, because the student needs to click it there.

## 3. Formatting

- **Code in prose.** Keyboard input, inline code, object names, and file names go in `backticks`.
- **Function names** always include parentheses: `read_csv()`, not `read_csv`.
- **Package names** in prose are bold throughout. The first mention in each tutorial is also linked to the package's own documentation site, or its GitHub page when it has no site; CRAN is the fallback (e.g. **[ggplot2](https://ggplot2.tidyverse.org/)**, **[dplyr](https://dplyr.tidyverse.org/)**). Later mentions stay bold, with no repeated link. Package names are never in backticks in prose, and never bold or linked inside code, including strings such as a plot caption.
- **Dollar signs in prose are escaped**, `\$88,985`, or Quarto reads a pair of them as math.
- **Titles and headings.** A document's title (a tutorial, an `analysis.qmd`) is in Title Case: `"Sampling"`, not `"sampling"`. Section and subsection headings are in sentence case.
- **Quotation marks.** Commas and periods go inside a closing quotation mark.
- **Tool names.**
  - Terminal names are capitalized, including the shell name: `R Terminal` and `bash Terminal`, never "bash terminal".
  - Always name which terminal: *"In the bash Terminal, run `quarto render analysis.qmd`"*, never a bare "the Terminal". The vocabulary, as [`vscode.tutorials`](https://github.com/PPBDS/vscode.tutorials) teaches it: the **Panel** is the bottom region, **the Terminal** is the Terminal view in the Panel, and each **terminal** is one session, selected by its **tab**.
  - VS Code's file sidebar is the **Explorer**, not "File Explorer" (that is the Windows file manager).
  - Write the names of repos, folders, and views as VS Code shows them, which is never in all caps: `codespace-starter` and **Terminal**, not `CODESPACE-STARTER` or **TERMINAL**. A picture that shows them in all caps is from an old version, so retake it.
  - Write **"Commit and push"**, never "Save and push". Saving is assumed, and you cannot push without committing first.

## 4. Code

- **The native pipe `|>`** in all displayed R code, never the magrittr `%>%`. In Python, the counterpart is method chaining: `df.dropna().groupby("species")`, wrapped in parentheses with one method per line when it is long.
- **One pipe expression over intermediate variables.** Chain operations from source to result in one unbroken pipe, or one unbroken method chain in Python, rather than assigning partial results to named intermediate variables. Intermediate assignments obscure the data flow, add names that mean nothing outside their three-line scope, and make it harder for a reader to study the whole transformation at once. Break the chain only to create a genuinely reusable object, one used in more than one later expression, or a step expensive enough to cache on its own.
- **Concise and modern.** Readers study our code and compare it with their own, so it should be worth studying.
- **No cargo-culted helpers.** If you are unsure whether a function or argument is needed, test with and without it and keep the simpler version.
- **Chunk options are Quarto `#| key: value` lines** inside the chunk (`#| echo: false`, `#| fig-cap: "…"`), never the inline `{r, key = value}` header form or knitr's dotted names (`fig.cap`).

## 5. Data

- **Never depend on a fragile third-party URL at render time.** Read data from a package or from a stable copy shipped with the artifact.
- **Use the full dataset.** Do not down-sample to make a slow step faster. If the data are too large or a model too slow, raise it with the author. The fix may be a model fitted in advance and saved as an `.rds` file, a cached chunk, a different model, or, by agreement, a smaller teaching file.
- **Never hide a limitation.** If the data are incomplete, sampled, capped, or otherwise artificial, say so, and let the reader see how it affects what the data can support.
- **Record where each data file came from.**

## 6. Figures

**Four labeled slots on every plot:**

- **Title**: the variables shown, short and declarative. *"Height by Sex Among USMC Recruits"*.
- **Subtitle**: the takeaway, the one thing a reader should remember. *"Male recruits are on average about 16 cm taller than female recruits"*. Without a subtitle, a plot just shows data.
- **Caption**: the data source, with the year range when relevant. *"Source: American Community Survey, 2018–2022"*.
- **Axis labels**: human-readable, with units. *"Height (cm)"*, not *"height"*.

**Labels read the way a person says the value.**

- Legend labels follow the axis rule. Title-case categorical values before plotting (`str_to_title()`), so a legend shows *"Black / White"*, not *"black / white"*.
- Show proportions as percentages: `scale_x_continuous(labels = scales::label_percent())`. The data stay as proportions; only the tick labels change.
- Show other raw units the way people say them: `label_dollar()`, `label_comma()`, `label_number(suffix = " cm")`, `label_date()`. A variable stored in units of $10,000 gets `label_dollar(scale = 10000)`. When the tick labels carry the unit, drop it from the axis title: `"Tuition"`, not `"Tuition ($10,000)"`.

**Particular plots.**

- **Density plots drop the y-axis entirely** (`y = NULL`, with `axis.text.y` and `axis.ticks.y` set to `element_blank()`). Density values are not interpretable, and a numeric axis invites readers to read values off it. Histograms keep their y-axis, because counts are meaningful. The rule is for finished plots: a rough density plot along the way, which the student will build on, keeps the default axis.
- **Distribution plots state `n`** when missing values or filters exclude rows. Put it in the subtitle or caption, so readers know whether they are seeing all the data.

**Style.** Use `theme_minimal()` or `theme_classic()`, never a custom theme. A map is the exception: it uses `theme_void()`, because a map has no axes worth keeping. Keep ggplot's default colors unless a palette does real work (a red–blue scale for US political parties, say).

**In Python**, the same rules hold, with **Matplotlib** or **Seaborn** in place of ggplot2. The title is `fig.suptitle()`, the subtitle is `ax.set_title()`, and the caption is `fig.text()`. The counterpart of `theme_minimal()` is to hide the top and right spines (`ax.spines[["top", "right"]].set_visible(False)`) and add a light grid (`ax.grid(True, alpha=0.3)`), with the library's default colors. Tick labels use a formatter, such as `matplotlib.ticker.PercentFormatter`, the way R uses `scales`.

**Alt text.** Every plot, map, image, and screenshot that a tutorial shows carries alt text describing what it shows: `#| fig-alt:` for a chunk, and a `fig-alt` attribute for a Markdown image, `![](images/file.png){fig-alt="…"}`. Not the bracketed text: Quarto shows that as a visible caption. This covers our graphics only: never ask a student to add alt text to a plot they make (guide §6, *Alt text*).

## 7. Numbers and math

**One rounding, everywhere the reader sees a number.** A value shown in a table, in a formula, and in the prose carries the same digits in all three. Never *"the intercept is 162.18"* in the prose while the table shows 162.9. Verbal rounding in a plain-language summary (*"about 163 cm"*) is fine, because it is explicitly verbal.

**Round finer than the uncertainty.** Each estimate and its interval bounds must stay visibly distinct. Use a fixed number of decimal places, `round(x, n)`, chosen one finer than the smallest standard error in the table, never `signif()`. (`signif(3)` turns an intercept of 162.94 with interval [162.38, 163.49] into 163 / 162 / 163, and the estimate matches its own upper bound.)

| Smallest standard error | Decimal places |
|---|---|
| ≥ 0.5 | 1 |
| 0.05 – 0.5 | 2 |
| 0.005 – 0.05 | 3 |
| smaller | 4 or more |

Use the same number of places across a table's rows, so the columns align. A row whose scale is very different (a residual variance next to log-odds coefficients) gets its own block, formatted to suit it.

**Math in LaTeX.**

- **Readable names in math mode.** Write `\text{Graduation Rate}`, not `\text{grad\_rate}`. Escaped underscores sometimes render with a literal backslash, and the label is for the reader, not the computer.
- **Hats mark estimates.** Use `\widehat{\text{Graduation Rate}}`, which spans multi-character text, not `\hat{}`. An estimated, hatted equation has no error term, and an equation with an error term has no hat.
- **Wrap long formulas** (more than about three terms) with `aligned`, breaking after each term, with `&{}` before a continuing minus sign so it spaces as a binary operator:

```latex
$$
\begin{aligned}
\widehat{\text{Graduation Rate}} =\ & 0.487 + 0.090 \cdot \text{Tuition} \\
&{} - 0.078 \cdot \text{Highly Selective} \\
&{} - 0.205 \cdot \text{Non-selective}
\end{aligned}
$$
```
