#!/usr/bin/env python3
"""Checks the modules of this repository and writes the list that Gryfid Studio reads.

  build.py            only checks
  build.py <folder>   checks, then writes modules.json and the files for the release into the folder

Uses nothing but Python itself. Studio checks every file once more, more strictly, before it uses it.
"""
import hashlib, json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
END = ".gryfidmod"
MOST_BYTES, MOST_PINS = 4 << 20, 100
# These come with the program.
BUILT_IN = {"gryfid-" + n for n in ("dzielnik", "ne555", "wzmacniacz", "filtr", "klucz", "zener", "stabilizator-5v", "licznik", "kostka")}


def text(value, most, needed=False):
    if value is None:
        return not needed
    return isinstance(value, str) and len(value) <= most and (value.strip() != "" or not needed) and not any(ord(c) < 32 and c not in "\r\n\t" for c in value)


def one(path):
    """The entry of a module in the list, and what is wrong with it."""
    wrong = []

    def need(right, why):
        if not right:
            wrong.append(why)
        return right

    data = path.read_bytes()
    need(len(data) <= MOST_BYTES, "the file is larger than 4 MB")
    try:
        paper = json.loads(data.decode("utf-8-sig"))
        m = paper["module"]
        assert isinstance(m, dict)
    except (ValueError, KeyError, TypeError, AssertionError):
        return None, ["this is not a module file; save it in Studio with \"Save to file…\""]
    need(paper.get("format") == "gryfidmod/1", "unknown format")
    ident, version, author = m.get("id"), m.get("version"), m.get("author")
    if need(isinstance(ident, str) and re.fullmatch(r"[A-Za-z0-9_-]{1,64}", ident), "the id is missing or has characters that are not allowed"):
        need(path.name == ident + END, f"the file has to be called {ident}{END}")
        need("--" not in ident, "the id must not have two dashes together")
        need(ident not in BUILT_IN, "a module with this id comes with the program")
        need(not ident.startswith("gryfid-") or author == "Gryfid", "ids that begin with gryfid- are kept for the modules of the program's maker")
    need(isinstance(version, str) and re.fullmatch(r"[0-9]{1,4}(\.[0-9]{1,4}){0,3}", version), "the version has to be numbers with dots, such as 1.0")
    need(text(author, 200, True), "the author is missing")
    need(text(m.get("name"), 60, True), "the name is missing or longer than 60 characters")
    need(text(m.get("description"), 4000, True), "the description is missing")
    pins = m.get("pins")
    if need(isinstance(pins, list) and 0 < len(pins) <= MOST_PINS, "the pins are missing"):
        need(all(p is None or isinstance(p, dict) and text(p.get("name"), 24, True) and p.get("way") in ("in", "out", "io", "power") for p in pins), "a pin has no name or no direction")
    need(isinstance(m.get("board"), dict) and m["board"].get("parts"), "there are no parts in it")
    need(m.get("colour") is None or isinstance(m["colour"], str) and re.fullmatch(r"#[0-9a-fA-F]{6}", m["colour"]), "the colour has to look like #1f6f4a")
    tags = m.get("tags") or []
    need(isinstance(tags, list) and len(tags) <= 40 and all(text(t, 60, True) for t in tags), "the tags are not right")

    words = {"en": {"name": m.get("name"), "description": m.get("description"), "category": m.get("category")}}
    beside = path.with_suffix(".json")
    if beside.exists():
        try:
            words = json.loads(beside.read_text("utf-8"))
        except ValueError:
            words = None
        if not need(isinstance(words, dict) and words and all(re.fullmatch(r"[a-z]{2,3}", k) and isinstance(w, dict) and text(w.get("name"), 60, True) and text(w.get("description"), 4000) and text(w.get("category"), 60)
                    and set(w) <= {"name", "description", "category"} for k, w in words.items()), f"{beside.name}: each language needs a name, and may have a description and a category"):
            words = {}
        else:
            need("en" in words, f"{beside.name}: the English texts are missing")
    if wrong:
        return None, wrong
    entry = {
        "id": ident, "version": version, "file": f"{ident}--{version}{END}", "size": len(data), "sha256": hashlib.sha256(data).hexdigest(), "author": author,
        "words": words, "pins": [p and {"name": p["name"], "way": p["way"]} for p in pins],
    }
    entry.update({k: m[k] for k in ("colour", "housing", "marking") if m.get(k)})
    if tags:
        entry["tags"] = tags
    return entry, []


def main():
    entries, bad = [], 0
    for path in sorted((ROOT / "modules").iterdir()):
        if path.suffix == ".json":
            wrong = [] if path.with_suffix(END).exists() else ["there is no module of this name"]
        elif path.suffix != END:
            wrong = [f"only {END} and .json files belong here"]
        else:
            entry, wrong = one(path)
            if entry:
                entries.append((entry, path))
        for why in wrong:
            print(f"{path.name}: {why}", file=sys.stderr)
            bad += 1
    if bad:
        sys.exit(1)
    print(f"{len(entries)} modules, all right")
    if len(sys.argv) > 1:
        out = Path(sys.argv[1])
        (out / "files").mkdir(parents=True, exist_ok=True)
        for entry, path in entries:
            shutil.copyfile(path, out / "files" / entry["file"])
        (out / "modules.json").write_text(json.dumps({"format": "gryfidmods/1", "modules": [e for e, _ in entries]}, ensure_ascii=False, indent=1) + "\n", "utf-8")


main()
