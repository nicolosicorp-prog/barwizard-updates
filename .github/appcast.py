"""Adds a published release's appcast-item.xml to appcast.xml, or takes an unpublished or deleted one out.

Each entry sits between <!-- vX.Y.Z --> and <!-- /vX.Y.Z --> so it can be found again.
"""
import os
import pathlib
import re
import subprocess
import sys

tag = os.environ["TAG"]
action = os.environ["ACTION"]
if not re.fullmatch(r"v\d+\.\d+(\.\d+)?", tag):
    sys.exit(f"not a version tag: {tag!r}")

path = pathlib.Path("appcast.xml")
text = path.read_text(encoding="utf-8")
start, end = f"<!-- {tag} -->", f"<!-- /{tag} -->"
text = re.sub(r"[ \t]*" + re.escape(start) + r".*?" + re.escape(end) + r"\n?", "", text, flags=re.S)

if action == "published" and os.environ.get("PRERELEASE") != "true":
    item = pathlib.Path(os.environ["RUNNER_TEMP"]) / "appcast-item.xml"
    subprocess.run(["gh", "release", "download", tag, "--pattern", "appcast-item.xml", "--output", str(item), "--clobber"], check=True)
    entry = item.read_text(encoding="utf-8").rstrip()
    if "<enclosure" not in entry or "edSignature" not in entry:
        sys.exit("appcast-item.xml has no signed enclosure")
    marker = "<!-- items -->"
    # Newest first.
    text = text.replace(marker, f"{marker}\n        {start}\n{entry}\n        {end}", 1)

path.write_text(text, encoding="utf-8")
