#!/usr/bin/env python3
"""Fill in a tutorial's page with saved answers, as a student would.

    python3 answer_page.py URL ANSWERS.json OUT.json [NAME [EMAIL]]

ANSWERS.json comes from run_steps.py. Opens the page in Chromium with empty
storage, submits the name and email, goes through the page with its Continue
buttons, types each answer, pastes each picture, loads each recording, presses
Submit, then presses Download My Answers and saves the file as OUT.json. Needs
the playwright package (see page_shot.py). Exits with an error if a question has
no answer or the page refuses one.
"""
import base64
import json
import sys

from playwright.sync_api import sync_playwright

PASTE = """([node, url]) => fetch(url).then(r => r.blob()).then(blob => {
  const data = new DataTransfer();
  data.items.add(new File([blob], 'picture.jpg', {type: blob.type}));
  node.dispatchEvent(new ClipboardEvent('paste', {clipboardData: data, bubbles: true}));
})"""
STORE = """([id, state]) => {
  const page = location.href.split('#')[0];
  localStorage.setItem('learnr2-' + page + '#' + id, JSON.stringify(state));
}"""


def main(url, answers_file, out, name="Student", email="student@example.com"):
    with open(answers_file) as f:
        answers = json.load(f)
    problems = []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1200, "height": 900}, accept_downloads=True)
        page.goto(url, wait_until="load", timeout=90000)
        for label, answer in answers.items():
            if answer.get("audio"):
                page.evaluate(STORE, [label, {**answer, "submitted": False}])
        page.reload(wait_until="load", timeout=90000)
        page.wait_for_selector(".learnr2-question-rendered", state="attached", timeout=60000)

        fields = page.locator(".learnr2-info-input")
        fields.nth(0).fill(name)
        fields.nth(1).fill(email)
        page.locator(".learnr2-info-rendered .learnr2-submit").click()

        for node in page.locator(".learnr2-question-rendered").all():
            label = json.loads(base64.b64decode(node.get_attribute("data-learnr2-question")))["id"]
            for _ in range(60):
                if node.is_visible():
                    break
                page.locator(".learnr2-continue").first.click(timeout=15000)
            answer = answers.get(label)
            if answer is None:
                problems.append(f"no answer: {label}")
                continue
            if answer.get("image"):
                box = node.locator(".learnr2-image-paste")
                page.evaluate(PASTE, [box.element_handle(), answer["image"]])
                node.locator(".learnr2-image-paste-preview").wait_for(timeout=15000)
            elif not answer.get("audio"):
                node.locator("textarea, input[type=text], input[type=number]").first.fill(answer["value"])
            node.locator(".learnr2-submit").first.click()
            message = node.locator(".learnr2-feedback").first.inner_text().strip()
            if message:
                problems.append(f"{label}: {message}")

        # Anything after the last question
        while page.locator(".learnr2-continue").count():
            page.locator(".learnr2-continue").first.click(timeout=15000)
        with page.expect_download(timeout=60000) as download:
            page.locator(".learnr2-download-answers-btn").first.click()
            confirm = page.locator(".learnr2-confirm-dialog-confirm")
            page.wait_for_timeout(500)
            if confirm.count() and confirm.is_visible():
                problems.append("the page says: " + page.locator(".learnr2-confirm-dialog-message").inner_text())
                confirm.click()
        download.value.save_as(out)
        browser.close()
    with open(out) as f:
        saved = json.load(f)
    given = sum(a["answer"] is not None for a in saved["answers"])
    print(f"{saved['tutorial']}: {given} of {len(saved['answers'])} answered")
    if problems:
        sys.exit("\n".join(problems))


if __name__ == "__main__":
    if not 4 <= len(sys.argv) <= 6:
        sys.exit(__doc__)
    main(*sys.argv[1:])
