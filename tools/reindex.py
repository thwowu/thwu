"""Rebuild the Hobbies page from the article pages.

To add an article, create docs/research/<name>.md with a `title:` (a quoted
string) in the front matter, then run:
    python3 tools/reindex.py
"""
import html
import json
import re
from pathlib import Path

docs = Path(__file__).resolve().parent.parent / "docs"
# card order and the line shown on each card
CARDS = {"model-as-judge": "Agreement, bias and how to validate an evaluator.",
         "same-person": "Record linkage, error types and evaluation.",
         "noticing-change": "Lost baselines, slow drift and alarms nobody hears.",
         "hashed-is-not-anonymous": "Pseudonymisation, re-identification and the law.",
         "proving-without-showing": "What zero-knowledge proofs guarantee, and their cost.",
         "retiring-an-algorithm": "Lessons from the long goodbye to MD5 and SHA-1.",
         "time-and-interest": "Testing a proxy against a second measure.",
         "what-is-missing": "Gaps that leave no blank cell.",
         "rules-and-evidence": "Why limits persist and what would back them.",
         "splitting-shared-revenue": "Two sensible splits, and why credit is not impact.",
         "how-far-to-trust-a-segment": "Clusters, traveller types and how to break both.",
         "following-the-path": "What traces record, whom they miss and what watching changes."}


# listed under "Outside work", in this order
OUTSIDE = ["three-games-in-a-bag", "songs-and-a-ceiling", "one-detective-many-books", "the-guide-who-does-not-look-back",
           "one-more-go", "two-data-books", "museums-and-a-language", "why-the-museum-matters", "target-first", "what-the-drawer-remembers",
           "the-night-before", "rehearsals-after-the-lights"]


def title(f):
    return html.escape(json.loads(re.search(r"^title: (.*)$", f.read_text(), re.M)[1]), quote=False)


files = {f.stem: f for f in (docs / "research").glob("*.md")}
assert set(files) == set(CARDS) | set(OUTSIDE), f"each article needs a line in CARDS or OUTSIDE: {set(files) ^ (set(CARDS) | set(OUTSIDE))}"
# raw HTML: zensical adds one "../" itself on this page
cards = "".join(f'<a href="../research/{n}/"><b>{title(files[n])}</b><span>{about}</span></a>\n' for n, about in CARDS.items())
items = "".join(f'<li><a href="../research/{n}/">{title(files[n])}</a></li>\n' for n in OUTSIDE)
block = f'<div class="cards notes">\n{cards}</div>\n\n<h2>Outside work</h2>\n<ul class="notebook">\n{items}</ul>'
hobbies = docs / "nav" / "hobbies.md"
text, n = re.subn(r"(<!-- list -->\n).*?(<!-- /list -->)", lambda m: m[1] + "\n" + block + "\n\n" + m[2], hobbies.read_text(), flags=re.S)
assert n == 1, "hobbies.md needs the <!-- list --> markers"
hobbies.write_text(text)
print(len(files), "notes listed")
