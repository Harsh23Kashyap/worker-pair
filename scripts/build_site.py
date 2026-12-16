"""Publish only explicit runtime assets derived from the sealed first census."""

from pathlib import Path
from html.parser import HTMLParser
import json, hashlib, shutil

R = Path(__file__).resolve().parents[1]
site = R / "site"
for p, h in json.loads((R / "SCIENCE_SEAL.json").read_text())["files"].items():
    assert hashlib.sha256((R / p).read_bytes()).hexdigest() == h, p
raw = json.loads((R / "results/first-results.json").read_text())
summary = json.loads((R / "results/first-analysis.json").read_text())
assert raw["complete"] and summary["complete"]
graphs = []
for item in raw["graphs"]:
    name = "graph-" + item["graph"]["id"] + ".json"
    blob = (json.dumps(item, separators=(",", ":")) + "\n").encode()
    (site / name).write_bytes(blob)
    graphs.append(
        {
            "id": item["graph"]["id"],
            "asset": name,
            "sha256": hashlib.sha256(blob).hexdigest(),
        }
    )
slim = json.loads(json.dumps(summary))
for g in slim["graphs"]:
    g.pop("all_positive_regret_masks")
blob = (
    json.dumps({"graphs": graphs, "summary": slim}, separators=(",", ":")) + "\n"
).encode()
(site / "study.json").write_bytes(blob)
sha = hashlib.sha256(blob).hexdigest()
(site / "data-hash.txt").write_text(sha + "\n")
html = (
    '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Inspect a frozen worker-recovery study: greedy steps, joint pairs and exact gradient-coding coefficient losses."><meta name="study-sha256" content="'
    + sha
    + '"><title>Worker Pair — which two workers?</title><style id="app-style">'
    + (site / "screen.css").read_text()
    + "</style></head><body>"
    + (site / "body.html").read_text()
    + "</body></html>"
)
for name in ["app.js", "presentation.js"]:
    html = html.replace(
        'src="' + name + '"',
        'src="'
        + name
        + "?v="
        + hashlib.sha256((site / name).read_bytes()).hexdigest()[:16]
        + '"',
    )


class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []

    def handle_starttag(self, tag, attrs):
        if "id" in dict(attrs):
            self.ids.append(dict(attrs)["id"])


c = Check()
c.feed(html)
assert len(c.ids) == len(set(c.ids))
(site / "index.html").write_text(html)
files = (
    ["index.html", "app.js", "presentation.js", "study.json", "data-hash.txt"]
    + [g["asset"] for g in graphs]
    + [str(p.relative_to(site)) for p in sorted((site / "fonts").iterdir())]
)
out = R / "_site"
if out.exists():
    shutil.rmtree(out)
out.mkdir()
manifest = {}
for name in files:
    target = out / name
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(site / name, target)
    manifest[name] = hashlib.sha256(target.read_bytes()).hexdigest()
(R / "SITE_MANIFEST.json").write_text(json.dumps(manifest, indent=2) + "\n")
print("19science seals pass;", len(files), "explicit runtime files built")
