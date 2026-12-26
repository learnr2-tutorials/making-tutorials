# Notes for Claude

Read [`checking.md`](../checking.md) first. These notes cover checking tutorials with the Claude desktop app's built-in browser (`Claude_Browser`), from a session that runs either in the app or in the cloud and is linked to the person's computer. Tool names change, so check them against your own tool list.

## What to ask for at the start

Add these to the one message in `checking.md` §3:

- The Claude desktop app open, on a computer that is plugged in, with the lid open, and kept awake (`caffeinate -d` on a Mac).
- The card that connects the session to the computer.
- Write access to the folder for the results (`device_request_folder_access`, not read-only). It replaces a Save click for every tutorial.

Each approval lasts for one session. Standing approvals belong in project memory, never in this repo.

Claude can do these without the person: open the tutorials, sign in to Copilot (click its Sign In in the status bar, which uses the GitHub sign-in), trust folders, and press GitHub's Allow button for a Codespace made from a template.

## Sign-ins in the built-in browser

- **GitHub** may ask the person to "Confirm access". The passkey fails in this browser. Tell them to click "Use your password", or to enter the code in their usual browser.
- **A terminal program that opens a web page to sign in**, such as Antigravity's `agy`: read the address from VS Code's "open the external website?" box, press Cancel, and open the address in a second tab. If the box is gone, hover over the link in the terminal for two seconds, then Cmd+click it.
- **Pasting a code into the terminal**: Cmd+V fails in this browser. The person uses **Edit → Paste** from the Mac's menu bar.
- **`invalid_grant`** means that the code expired. Start that sign-in again.

## Using the browser

- Take a new screenshot after every resize, and before clicking by position. Move the mouse away before a final picture.
- Bring a tab to the front (`tabs_select`) before typing. Typing into a background tab can be lost.
- In a terminal, wait a second after clicking, type, check that the text is there, then send Return separately. Scroll down before reading. Ctrl+C does not arrive.
- Keep one batch of browser actions under about 50 seconds.
- Pop-ups are blocked. Go to the address the button would open. An open pop-up or a "Leave site?" question blocks every tab, so close it first.

## What the built-in browser draws wrongly

None of these is a change in the tutorial.

- **VS Code's web panels**, such as the plot viewer, stay blank. For a plot, save it with `png()` in R. For a preview page, open the forwarded port in a normal tab.
- **Icons and syntax colors that come from extensions** are missing. Open those views from the Command Palette. If a picture must show the Activity Bar, serve the extensions' real SVG files from a temporary terminal (`python3 -m http.server`, with the icons under `~/.vscode-remote/extensions/*/`), read them in a second tab, and set them as `mask-image` data addresses on `.activitybar .action-label.uri-icon`. Say so in the pull request.

## Saving files

The browser's download opens a save window that only the person can answer, so capture each answer file in the page (`checking.md` §7). From a cloud session:

1. Make a key with `openssl rand -hex 24`. Save it as `~/.check/key` in the Codespace and in a file on Claude's own machine.
2. In the Codespace, run `send_files.sh`. On Claude's own machine, run `receive_files.sh` inside a clone of the same repo.
3. Write the file to the results folder with `device_commit_files`.

If that fails, carry on with the tutorials. At the end, save all the answer files as one download, which needs a single click, and split it.

## Pull requests

- Use a new branch name for each run, so that a force-push is never needed.
- A 403 when pushing usually means that the Claude GitHub App is not installed for that organization.
- Follow the checks through pull request notifications instead of polling.
