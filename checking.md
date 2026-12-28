# Checking tutorials

This is the guide for **checking tutorials that already exist**: one tutorial or a whole package. It is written for any AI agent. Read it with the [guide](guide.md) and the [style rules](style.md), which say what a tutorial should be, and the package's own guide, which says where that package differs. In this organization that is its `PROJECT-GUIDE.md`. A package elsewhere may keep it in `AGENTS.md`. If [`agents/`](agents/) has a file for the AI you are, read that too. It covers what is particular to your tools.

Checking always means all of this, for every tutorial, in one run:

- **Complete it as a student would**, with commands that are really run, and save its answer file.
- **Compare every picture with the real screen**, and replace the wrong ones.
- **Check everything else on the way**: commands, sample output, menu and button names, numbers, links, and claims.
- **Fix what is wrong**, in a pull request, and write a report.

The static checks and the render (guide §6, *Checking a tutorial*) find broken files. Only doing the tutorial finds a button that has moved, a step that fails, or an instruction that a student would misread.

The process is general. Take the steps from the tutorial itself. Never write a recipe for one tutorial here.

## Contents

1. **What you need**
2. **Ground rules**
3. **The start: everything the person must do**
4. **Set up**
5. **For each tutorial**
6. **Pictures**
7. **Saving the answer files**
8. **The report**
9. **Publish**
10. **Finish**
11. **The helper scripts**

---

## 1. What you need

An AI can follow this guide only if it can:

- **Control a web browser**: click, type, run JavaScript in the page, and take screenshots.
- **Run commands where the student would work**: VS Code with a bash Terminal, R, Quarto, Git, and the package installed. That is a GitHub Codespace or a computer set up for the course.
- **Read and push to the tutorials' repo**, and open a pull request.
- **Save files where the person can find them.**

Without the browser, you can still run the commands and check the output, numbers, and links. Say in the report that the pictures and the page itself were not checked.

**The environment.** Use a new Codespace for the run, so that nothing left over from earlier work hides a problem. If the package's guide names a starter repo, start from that. The [`techne.tutorials`](https://github.com/PPBDS/techne.tutorials) package uses [`PPBDS/codespace-starter`](https://github.com/PPBDS/codespace-starter). Work on the person's own computer only if they ask for it.

## 2. Ground rules

- **Do every tutorial in the run**, in `ordering` order. Don't do one and wait for a reply.
- **Copy real output.** Never copy the tutorial's example answer, invent output, or fake a picture.
- **If a step can't be done as written, say so** in the answer (*"I skipped this question"*) and in the report. Don't stop to ask.
- **Never type a password, one-time code, key, or token, and never approve account access.** The person does every sign-in.
- **Fill in the name form as yourself**: the AI's name, "for" the person, with an address that belongs to nobody. An answer file must never look like a student's.
- **Use one new Codespace for the whole run**, plus extra ones only where a tutorial needs them. Never use or change any other.
- **List everything you create**: repos, packages, branches, Codespaces. At the end, delete exactly those. If a repo with the name you need already exists, it is the person's. Use another name, and never delete it.

## 3. The start: everything the person must do

The person helps once, at the start, and then leaves. First do what needs nobody:

1. Check that the browser works and shows the person signed in to GitHub.
2. Check that you can push: `gh api repos/<owner>/<repo> --jq .permissions`.
3. Search every tutorial for things only the person can do: `grep -niE "sign in|log ?in|auth|token|secret|api key|password|account|authorize" inst/tutorials/*/*.qmd`. Read each hit, and keep only what must really be done. Sign-ins to companies other than GitHub are easy to miss.
4. Look for approvals the person has already given, wherever you keep notes about them. Don't ask for those again.
5. Create the Codespace and note its name. Some pictures need a brand-new Codespace. Take those now, for every tutorial, before doing anything else in it.

Then ask for everything left in **one short message**, one line per item, in plain words:

- **Sign-ins.** One for GitHub inside the Codespace, and one for any other service the tutorials use, such as an AI agent. Get codes and sign-in pages ready only when the person is there, because they expire within minutes.
- **A place for the answer files**, and whatever permission you need to save there without a click each time.
- **Permission to create public practice repos, websites, and Codespaces**, and to delete them afterwards.
- **Any cost, terms of service, test token, or account setting** the tutorials involve. Use the shortest life for a token. Write down each setting's state before changing it, and undo the change at the end.
- **Whether to merge** the pull request once its checks pass, or leave it for them to review.

If an unexpected sign-in turns up later, skip what is behind it, finish everything else, and report it.

**GitHub in the Codespace.** Sign in before the tutorials' own steps do, with the clean-up permissions included, so that nobody is needed at the end:

```bash
env -u GITHUB_TOKEN gh auth login --hostname github.com --git-protocol https --web --scopes delete_repo,delete:packages
```

The person enters the code at <https://github.com/login/device>. One sign-in covers the run in that Codespace and survives a restart. The sign-in screens appear only once, so capture any that a tutorial shows.

**An AI agent that a tutorial uses.** A new Codespace starts signed out of it. Finish the GitHub step first, and any step that switches VS Code to another folder, because switching closes the terminals. If the agent has a mode that skips its permission prompts, use it only in the run's own Codespace. Turn it off to check what a tutorial says about those prompts.

## 4. Set up

- A Codespace stops after about 30 minutes idle. Reopening its address restarts it, still signed in, but the tutorial server must be started again.
- Name the results folder once: `<package>-<YYYY-MM-DD-HHMM>/`, in the person's local time.
- Work from the latest `main` of the tutorials' repo, and install that version of the package.
- Copy [`tools/`](tools/) from this repo to the Codespace, and start the tutorial server with `start_server.sh <package> <tutorial>`. Open the tutorial at `http://127.0.0.1:7446/<package>/<tutorial>/`, or in a Codespace at `https://<codespace>-7446.app.github.dev/<package>/<tutorial>/`.

## 5. For each tutorial

1. **Read the whole `.qmd` and look at every picture.** List each picture with what the reader has just done and what the text says it shows. If the package uses `TODO` comments to mark what needs checking, do what each says and then delete it.
2. **Start where the student starts.** Open the folder the tutorial begins in. Close leftover editors, chats, and terminals.
3. **Do every step.** Run each command for real. Give the tutorial's prompts, as worded, to the AI agent it names. `run_steps.py` (§11) runs a list of commands and saves what they print. Read what came back: a failed command is a finding, not an answer.
4. **Stop where each picture belongs**, and compare it with the real screen (§6).
5. **Compare everything the tutorial shows with what happened**: sample output, prompts, names, numbers, and claims. Fix small errors. Report anything larger instead of rewriting it.
6. **Answer every question on the page**, and submit it. Submitted answers lock, so check each one first. For the minutes question, give an honest number.
7. **Save the answer file** (§7).
8. **Add the tutorial to the report**, and save that too, so that the person can read about early tutorials while later ones are in progress.

**Check what a student sees, not what this account sees.** The person's own dotfiles, synced VS Code settings, and extensions apply in every Codespace they own. They can add steps, hide steps, or cause errors. Before calling something wrong, or deleting a step, find out why it differs. Look for `/workspaces/.codespaces/.persistedshare/dotfiles`, run `git config --show-origin --get-regexp credential`, and check extension versions. Then repeat the step without the personal settings, for example `GIT_CONFIG_GLOBAL=/tmp/empty GH_CONFIG_DIR=/tmp/none <command>`, and stop before any sign-in finishes. If you can't tell, leave the text alone.

**Practice repos.** Set a neutral name (`git config user.name tutorial-student`) before the first commit, because the history shows it. If a practice repo needs a different name from the tutorial's, copy its contents, with `.git`, into a folder with the tutorial's name and work there. Prompts and paths then look right.

**Answering on the page:**

- *Text.* Put the text in the question's box and press Submit.
- *A picture.* The box accepts only a pasted image. Shrink it to a small JPEG or WebP. Put it in a `File` in a `DataTransfer`, dispatch that as a `paste` event on the question's `.learnr2-image-paste`, and press Submit.
- *A recording.* A computer voice is fine. The page keeps each answer in `localStorage` under `learnr2-<page address>#<question label>`. Store `{"value": "", "audio": "<data URL>", "seconds": <n>, "submitted": false}` there, reload the page, and press Submit.
- *Storage.* All tutorials on one server share about 5 MB. When the page says there is no room, use **Start Over** on a tutorial whose answer file is already saved.

**With VS Code and Codespaces:**

- If VS Code asks about trust in the run's own Codespace, trust the folder.
- With Copilot Chat, keep the files it makes. Read each command it asks to run before allowing it once.
- A Codespace made from one of GitHub's templates asks to sign in the first time it publishes. Press Allow, choose the account, then press publish again.
- If VS Code gets slow after many folder switches, end the leftover extension hosts. If a rebuild or a start looks stuck, reload the page before deciding that it failed.

## 6. Pictures

- **Out of date:** names, buttons, menus, icons, files, or layout differ in a way that could confuse a student, or the picture contradicts the text. Replace it.
- **Fine:** only window size, theme shade, timing, or wording that varies from run to run differs. Leave it.
- **Not a screenshot:** a figure copied from the source (`images/fig-*`), or a decorative picture. Leave it. The source's license may forbid any change (guide §7, *The source's license*).

To retake one:

- Set the browser window to about 640 to 760 pixels wide, so that text is sharp. Take the screenshot, then crop. Zooming adds no detail.
- Show the same thing as the old picture, with the same arrows and boxes, and keep the file name. `annotate.py` crops, marks up, and makes old-and-new pictures. Look at every one.
- If only one area is at fault, crop the old picture instead.
- Leave out personal account details, promotions, passing tips, and anything the browser failed to draw.
- Check that the alt text still describes the picture.
- If one can't be retaken, keep the old one and report it.

Before deciding that a picture is out of date, rule out your own browser. A view that stays blank or an icon that is missing may be a fault of the browser you control, not a change in VS Code.

Two things change terminal pictures in a Codespace made from `codespace-starter`:

- A yellow warning icon appears on every terminal tab once Copilot signs in. Take terminal pictures before that.
- Resizing the window wipes the READY banner from the first terminal. Set the size first, then run `rm -f ~/.config/codespace-starter/banner-shown; clear; exec /bin/bash`.

Files made in a terminal may not show their Git letter until Source Control is refreshed.

## 7. Saving the answer files

Save one answer file per tutorial to the results folder, as `<tutorial>-answers.json`, as soon as that tutorial is done.

The page's **Download My Answers** button opens a save window in some browsers, and only a person can answer that. If you can't get past it:

1. **Capture the file's text in the page.** Replace `URL.createObjectURL` with your own function before pressing the button, and read the text from the `Blob` it receives.
2. **Move it** to a place you can read. `file_drop.py` accepts a `POST` from the page. If your own machine and the Codespace can't reach each other, `send_files.sh` encrypts the file and pushes it to a temporary branch, and `receive_files.sh` fetches it. Never merge that branch.
3. **Never retype a file** or copy encoded text by hand. Compare the SHA-256 after moving one.

Check each file: the right tutorial, `answered` equal to `of_questions`, pictures and recordings present, no personal email address, and no token.

## 8. The report

`report.md` in the results folder, in plain words:

- Package, version, date, time taken, and the pull request.
- What was found and fixed, by tutorial. Lead with what would have stopped or confused a student.
- What was found and not fixed, and why.
- Questions skipped, or answered differently from how a student would.
- A table of tutorials: questions answered, pictures checked, pictures replaced.

## 9. Publish

1. Run `learnr2::check_tutorials("<package>")`. Check that every image a `.qmd` uses exists, and that every file in each `images/` folder is used.
2. Never rename a question's label. It is the key a student's saved answer is stored under.
3. Open one pull request for the whole run, on a new branch from the latest `main`. Include a `NEWS.md` entry.
4. In the pull request, list each change with its reason, show the old and new pictures, and say what was not checked.
5. Wait for the automatic checks, and fix the failures that this change caused.
6. Merge only if the person said so at the start. Then confirm that `main` has the changes.

## 10. Finish

1. Check that the results folder holds one answer file per tutorial and the final `report.md`.
2. Delete the practice packages, then the repos (`gh repo delete <owner>/<name> --yes`), after checking that each was created during this run.
3. Delete the temporary branch, and any test token or secret. Put changed settings back.
4. Delete the run's Codespaces last, once the answer files are safe. Read the name in each confirmation. Then list what remains.
5. Send one short message: how many tutorials, what was fixed, where the folder is, the pull request, and anything skipped.
6. If the package has a companion book, say that the book is now behind ([`books.md`](books.md)).
7. If something general turned out wrong in this guide, fix it here. If it is true only of your own tools, fix your file in [`agents/`](agents/).

## 11. The helper scripts

They are in [`tools/`](tools/), and all are optional. The first lines of each say how to use it.

| Script | What it does |
|---|---|
| [`start_server.sh`](tools/start_server.sh) | Starts the tutorial server and the file drop |
| [`run_steps.py`](tools/run_steps.py) | Runs a tutorial's commands in bash and R, and saves what they print, with pictures and recordings |
| [`page_shot.py`](tools/page_shot.py) | Takes a picture of a web page |
| [`annotate.py`](tools/annotate.py) | Crops a picture, draws arrows and boxes, and puts old and new together |
| [`file_drop.py`](tools/file_drop.py) | Passes files between the tutorial's page and the machine it runs on |
| [`send_files.sh`](tools/send_files.sh), [`receive_files.sh`](tools/receive_files.sh) | Move encrypted files between machines through a temporary branch |

`run_steps.py` saves its answers where the tutorial's own page can read them, at `/_check/<tutorial>.json`. It does not fill in the page. That stays with you, because the page is part of what is being checked.
