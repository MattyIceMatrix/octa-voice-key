#!/usr/bin/env python3
"""Site checks for the OCTA Voice Key public pages.

Blast radius: reads this repository's files only. Writes nothing, installs
nothing, opens no network connection. Standard library only.

Four checks, each a public-facing rule:
  1. every HTML page is balanced (no unclosed or stray tags);
  2. every local href/src points at a file that exists in the repository;
  3. no page or document claims quantum-safety, post-quantum, CNSA 2.0, FIPS,
     NIAP, certification or compliance, unless that sentence is a disclaimer
     ("not a certification", "not legal advice" ...);
  4. every page that shows the product says "Simulated" in text a reader can
     see, because no hardware exists yet.
Exit 1 with one line per problem; exit 0 with a summary when all pass.
"""
import html
import html.parser
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
# Pages a reader sees as the product; each must say it is simulated in visible text.
PRODUCT_PAGES = ["index.html", "demo/device.html", "demo/scene.html"]
FORBIDDEN = re.compile(
    r"quantum[- ]?(safe|proof|resistant)|post[- ]?quantum|\bpqc\b|cnsa\s?2|\bfips\b|\bniap\b|"
    r"\bcertified\b|\bcertification\b|\bcompliant\b|\bcompliance\b|\baccredited\b|\bguarantee[sd]?\b",
    re.I,
)
DISCLAIMER = re.compile(r"\bnot\s+(legal advice|a certification|an offer|a conformity assessment|certified|compliant)\b", re.I)
# A sentence that only says a feature is a later "compliance change" is about
# engineering scope, not a claim; listed explicitly so the rule stays strict.
ALLOWED_SENTENCES = [re.compile(r"hardware\s+and\s+compliance\s+change\s+rather\s+than\s+a\s+redesign", re.I)]


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors, self.links, self.text = [], [], [], []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src") and v:
                self.links.append(v)
        if tag in ("script", "style"):
            self._skip += 1
        if tag not in VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src") and v:
                self.links.append(v)

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self._skip:
            self._skip -= 1
        if tag in VOID:
            return
        if self.stack and self.stack[-1][0] == tag:
            self.stack.pop()
        else:
            self.errors.append(f"line {self.getpos()[0]}: </{tag}> does not close the open <{self.stack[-1][0] if self.stack else 'nothing'}>")

    def handle_data(self, data):
        if not self._skip:
            self.text.append(data)


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n{2,}", re.sub(r"[ \t]+", " ", text)) if s.strip()]


def claim_problems(name, text):
    out = []
    for s in sentences(text):
        if FORBIDDEN.search(s) and not DISCLAIMER.search(s) and not any(a.search(s) for a in ALLOWED_SENTENCES):
            out.append(f"{name}: claim needs a disclaimer or removal: \"{s[:140]}\"")
    return out


def main():
    problems, pages = [], sorted(p for p in ROOT.rglob("*.html") if ".git" not in p.parts)
    for path in pages:
        rel = path.relative_to(ROOT).as_posix()
        p = Page()
        p.feed(path.read_text(encoding="utf-8"))
        p.close()
        problems += [f"{rel}: {e}" for e in p.errors]
        problems += [f"{rel}: <{t}> opened on line {n} is never closed" for t, n in p.stack if t not in ("html", "body", "head", "p", "li")]
        for link in p.links:
            if re.match(r"^(https?:|mailto:|data:|#|javascript:)", link):
                continue
            target = (path.parent / link.split("#")[0].split("?")[0]).resolve()
            if link.split("#")[0] and not target.exists():
                problems.append(f"{rel}: local link {link!r} points at a missing file")
        visible = html.unescape(" ".join(p.text))
        problems += claim_problems(rel, visible)
        if rel in PRODUCT_PAGES and not re.search(r"\bsimulated\b", visible, re.I):
            problems.append(f"{rel}: shows the product but never says \"Simulated\" in visible text")
    for md in sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts):
        problems += claim_problems(md.relative_to(ROOT).as_posix(), md.read_text(encoding="utf-8"))
    missing = [p for p in PRODUCT_PAGES if not (ROOT / p).exists()]
    problems += [f"{p}: listed as a product page but does not exist" for p in missing]
    if problems:
        print("\n".join(problems))
        return 1
    print(f"site checks passed: {len(pages)} HTML pages balanced, local links resolve, no unqualified claims, "
          f"{len(PRODUCT_PAGES)} product pages say Simulated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
