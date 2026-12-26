#!/usr/bin/env python3
"""Compare a companion book with the tutorial package it follows.

    python3 check_book.py TUTORIALS_REPO BOOK_REPO [--only SLUG ...]
                          [--copy-images] [--details]

Both arguments are local clones. Needs only Python 3 and git.

Expects tutorials at inst/tutorials/<slug>/<slug>.qmd (or tutorial.Rmd) and a
Quarto book whose _quarto.yml is at the top of the book repo or one folder
down. A chapter matches a tutorial when their names are equal, ignoring any
leading number such as 04-.

PROBLEMS (exit status 1): tutorials without a chapter, chapters out of order,
images that are missing, not shown, or different from the tutorial's copy, and
tutorial-only pieces left in a chapter.

TO READ (never affects the exit status): commands, code, inline code and links
that are in a tutorial but not word for word in its chapter, and tutorials
whose text changed since the last sync. A person or an AI has to judge these.
--details lists every item instead of the first few.

--copy-images copies missing and out-of-date images from the tutorials into
the book. An image is out of date when the book's copy is an earlier version
from the tutorials' git history, so the clone needs its full history. A copy
that was never in the tutorials was changed for the book on purpose, or by
mistake: it is reported and never overwritten. Chapters are never edited, so
read the text around each copied image.

The last sync is the tutorials commit written in the file .tutorial-sync at the
top of the book repo. Write it after a full update:

    git -C TUTORIALS_REPO rev-parse HEAD > BOOK_REPO/.tutorial-sync
"""

import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

IMAGE = r"[^\s\"'()<>{}]+\.(?:png|jpe?g|gif|svg|webp)"
IMAGE_REF = re.compile(
    rf"!\[[^\]]*\]\(\s*({IMAGE})"
    rf"|include_graphics\(\s*[\"']({IMAGE})"
    rf"|<img[^>]*?src=[\"']({IMAGE})",
    re.IGNORECASE | re.DOTALL,
)
FENCE = re.compile(r"^[ \t]*(`{3,}|~{3,})(.*)$")
INLINE_CODE = re.compile(r"(?<!`)`([^`]+)`(?!`)")
TUTORIAL_ONLY = [
    ("question or answer widget", r"\b(?:question(?:_text)?|student_info|download_answers_button)\("),
    ("'Exercise N' heading", r"^#+\s+Exercise\s+\d+"),
    ("bare ### divider", r"^###\s*$"),
]


def read(path):
    text = path.read_text(encoding="utf-8")
    return re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)


def bare(name):
    return re.sub(r"^\d+[-_]", "", name)


def git(repo, *args):
    result = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True
    )
    return result.stdout.strip() if result.returncode == 0 else None


def find_tutorials(repo):
    """Return [(slug, path)] in teaching order."""
    found = []
    for folder in sorted((repo / "inst/tutorials").iterdir()):
        for name in (f"{folder.name}.qmd", "tutorial.qmd", "tutorial.Rmd"):
            path = folder / name
            if path.is_file():
                header = re.match(r"---\n(.*?)\n---", read(path), re.DOTALL)
                order = header and re.search(
                    r"^\s*ordering:\s*(\d+)", header.group(1), re.MULTILINE
                )
                rank = int(order.group(1)) if order else float("inf")
                found.append((rank, folder.name, path))
                break
    return [(slug, path) for _, slug, path in sorted(found)]


def find_chapters(repo):
    """Return the book's folder and its chapter files, in order."""
    configs = [repo / "_quarto.yml", *sorted(repo.glob("*/_quarto.yml"))]
    for config in configs:
        if config.is_file():
            text = config.read_text(encoding="utf-8")
            if re.search(r"^\s*chapters:", text, re.MULTILINE):
                files = re.findall(
                    r"^\s*-\s*(?:(?:part|file|href):\s*)?[\"']?([\w./-]+\.(?:qmd|Rmd|md))\b",
                    text,
                    re.MULTILINE,
                )
                return config.parent, [config.parent / f for f in files]
    sys.exit(f"No Quarto book (_quarto.yml with chapters:) found in {repo}")


def split_blocks(text):
    """Return (prose, [(language, is_executable, lines)])."""
    prose, blocks, fence = [], [], None
    for line in text.splitlines():
        match = FENCE.match(line)
        if fence is None and match:
            fence, info = match.group(1), match.group(2).strip()
            language = re.match(r"\{?\.?([\w-]*)", info).group(1).lower()
            executable = bool(re.match(r"\{(?!verbatim)[A-Za-z]", info))
            blocks.append((language, executable, []))
        elif fence is not None:
            closes = (
                match
                and match.group(1).startswith(fence)
                and not match.group(2).strip()
            )
            if closes:
                fence = None
            else:
                blocks[-1][2].append(line)
        else:
            prose.append(line)
    return "\n".join(prose), blocks


def squash(text):
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def rendered(text):
    """Drop code that is only displayed, leaving prose and executable chunks."""
    prose, blocks = split_blocks(text)
    prose = INLINE_CODE.sub("", prose)
    chunks = ["\n".join(lines) for _, executable, lines in blocks if executable]
    return "\n".join([prose, *chunks])


def images_in(text, document):
    """Return {file name: path on disk} for the images a document shows."""
    found = {}
    for groups in IMAGE_REF.findall(rendered(text)):
        ref = next(g for g in groups if g)
        if not re.match(r"[a-z]+://", ref, re.IGNORECASE):
            path = document.parent / ref
            found[path.name] = path
    return found


def specifics(text):
    """Commands, code, inline code and links that a chapter should cover."""
    prose, blocks = split_blocks(text)
    items = []
    for language, executable, lines in blocks:
        code = "\n".join(lines)
        if language == "output" or re.search(TUTORIAL_ONLY[0][1], code):
            continue
        for line in lines:
            line = squash(line)
            if len(line) > 3 and not line.startswith("#|"):
                items.append(line)
    items += [squash(s) for s in INLINE_CODE.findall(prose)]
    items += re.findall(r"\]\((https?://[^)\s]+)", prose)
    return list(dict.fromkeys(i for i in items if len(i) > 1))


def check_images(tutorial_text, tutorial, chapter_text, chapter, past, copy):
    problems = []
    shown = images_in(chapter_text, chapter)
    for name, source in images_in(tutorial_text, tutorial).items():
        if not source.is_file():
            problems.append(f"{name}: the tutorial itself has no such file")
            continue
        target = shown.get(name)
        if target is None:
            problems.append(f"{name}: not shown in the chapter")
            target = chapter.parent / chapter.stem / "images" / name
        if not target.is_file():
            state = "missing from the book"
        elif target.read_bytes() != source.read_bytes():
            if git(chapter.parent, "hash-object", str(target.resolve())) not in past:
                problems.append(f"{name}: the book's own version, never in the tutorials")
                continue
            state = "out of date"
        else:
            continue
        if copy:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            print(f"copied {name} ({state}) for {chapter.name}")
        else:
            problems.append(f"{name}: {state}")
    return problems


def check_leftovers(text):
    text = rendered(text)
    problems = []
    for label, pattern in TUTORIAL_ONLY:
        count = len(re.findall(pattern, text, re.MULTILINE))
        if count:
            problems.append(f"{label} left in the chapter ({count})")
    return problems


def last_sync(tutorials_repo, book_repo):
    marker = book_repo / ".tutorial-sync"
    if not marker.is_file():
        return None, "no .tutorial-sync file, so text changes were not checked"
    commit = marker.read_text().strip()
    if git(tutorials_repo, "cat-file", "-e", f"{commit}^{{commit}}") is None:
        return None, f"commit {commit} is not in the tutorials clone (shallow?)"
    return commit, None


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("tutorials", type=Path)
    parser.add_argument("book", type=Path)
    parser.add_argument("--only", nargs="+", metavar="SLUG")
    parser.add_argument("--copy-images", action="store_true")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()

    tutorials = find_tutorials(args.tutorials)
    if not tutorials:
        sys.exit(f"No tutorials found in {args.tutorials}/inst/tutorials")
    _, chapter_files = find_chapters(args.book)
    chapters = {bare(path.stem): path for path in chapter_files}
    names = [bare(slug) for slug, _ in tutorials]
    objects = git(
        args.tutorials, "rev-list", "--objects", "--all", "--no-object-names"
    )
    past = set((objects or "").split())
    commit, sync_note = last_sync(args.tutorials, args.book)

    problems, to_read = {}, {}
    order = [name for name in chapters if name in names]
    if order != [name for name in names if name in chapters]:
        problems["book"] = ["chapters are not in the tutorials' order"]
    extra = [path.name for name, path in chapters.items() if name not in names]
    if extra:
        to_read["book"] = [
            "no matching tutorial (fine for front matter): " + ", ".join(extra)
        ]
    if sync_note:
        to_read.setdefault("book", []).append(sync_note)

    for slug, tutorial in tutorials:
        if args.only and slug not in args.only:
            continue
        chapter = chapters.get(bare(slug))
        if chapter is None or not chapter.is_file():
            problems[slug] = ["no chapter"]
            continue
        tutorial_text, chapter_text = read(tutorial), read(chapter)
        found = check_images(
            tutorial_text, tutorial, chapter_text, chapter, past, args.copy_images
        ) + check_leftovers(chapter_text)
        if found:
            problems[slug] = found

        notes = []
        if "CP/CR" in chapter_text:
            notes.append("mentions CP/CR: fine to explain it, not to ask for it")
        if commit:
            path = tutorial.relative_to(args.tutorials)
            if git(args.tutorials, "diff", "--name-only", commit, "HEAD", "--", str(path)):
                notes.append(f"text changed: git diff {commit[:9]} HEAD -- {path}")
        everything = squash(chapter_text)
        absent = [i for i in specifics(tutorial_text) if i not in everything]
        if absent:
            limit = None if args.details else 5
            notes.append(f"{len(absent)} specific(s) not found word for word:")
            notes += [f"    {item[:140]}" for item in absent[:limit]]
            if limit and len(absent) > limit:
                notes.append("    ... (--details lists all)")
        if notes:
            to_read[slug] = notes

    for title, group in (("PROBLEMS", problems), ("TO READ", to_read)):
        print(f"\n{title}" + ("" if group else ": none"))
        for where, lines in group.items():
            print(f"  {where}")
            for line in lines:
                print(f"    - {line}" if not line.startswith("    ") else f"  {line}")
    print(f"\n{len(tutorials)} tutorials, {len(order)} matching chapters")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
