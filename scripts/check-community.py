"""Check the two project lists, policy translations and shared issue forms."""

from collections import Counter
from pathlib import Path
import re
import sys

import yaml


def check(projects):
    public = set(projects.splitlines()) - {".github"}
    if not public:
        raise ValueError("Expected the public Cerune-Lang repository names")
    for lang in ("ja", "en"):
        path = Path(f"docs/projects.{lang}.md")
        names = re.findall(r"\]\(https://github\.com/Cerune-Lang/([\w.-]+)\)", path.read_text(encoding="utf-8"))
        counts = Counter(names)
        if counts != Counter(public):
            raise ValueError(f"{path}: missing {public - counts.keys()}, extra {counts.keys() - public}, "
                             f"repeated {[name for name in counts if counts[name] > 1]}")
    for doc in ("CODE_OF_CONDUCT", "CONTRIBUTING", "SECURITY", "SUPPORT"):
        for path in (Path(f"{doc}.md"), Path(f"translations/{doc}.en.md")):
            if not path.read_text(encoding="utf-8").strip():
                raise ValueError(f"Empty policy: {path}")
    for name in ("bug_report", "feature_request"):
        form = Path(f".github/ISSUE_TEMPLATE/{name}.yml")
        data = yaml.safe_load(form.read_text(encoding="utf-8"))
        ids = [f["id"] for f in data["body"] if f["type"] != "markdown"]
        if not ids or len(ids) != len(set(ids)):
            raise ValueError(f"{form}: expected unique form field IDs")
    print(f"Checked {len(public)} projects, four policy pairs and two issue forms")


if __name__ == "__main__":
    check(Path(sys.argv[1]).read_text(encoding="utf-8"))
