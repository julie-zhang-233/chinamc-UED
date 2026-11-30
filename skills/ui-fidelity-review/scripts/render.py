"""Generate a self-contained review from two images and the reviewed findings."""
import argparse
import base64
import html
import json
from pathlib import Path
import uuid

from PIL import Image

parser = argparse.ArgumentParser(description=__doc__)
for arg in ("design", "screenshot", "issues", "output"):
    parser.add_argument(arg, type=Path)
parser.add_argument("--title", default="UI 还原度走查")
args = parser.parse_args()
template = (Path(__file__).resolve().parents[1] / "assets/review.html").read_text()
for path in (args.design, args.screenshot):
    with Image.open(path) as image:
        mime = Image.MIME[image.format]
        image.verify()
    if mime not in {"image/png", "image/jpeg", "image/webp"}:
        raise ValueError("Use PNG, JPEG or WebP")
    data = base64.b64encode(path.read_bytes()).decode()
    template = template.replace("{{IMAGE}}", f"data:{mime};base64,{data}", 1)
issues = json.loads(args.issues.read_text())
assert isinstance(issues, list)
for issue in issues:
    assert isinstance(issue["title"], str) and issue["title"].strip()
    assert isinstance(issue["detail"], str)
    assert len(issue["points"]) == 2
    for point in issue["points"]:
        assert point is None or (len(point) == 2 and all(isinstance(v,(int,float)) and 0 <= v <= 100 for v in point))
    issue["ok"] = False
template = template.replace("{{ID}}", uuid.uuid4().hex).replace("{{TITLE}}", html.escape(args.title))
payload = json.dumps(issues, ensure_ascii=False).replace("<", r"\u003c")
args.output.write_text(template.replace("{{ISSUES}}", payload), encoding="utf-8")
