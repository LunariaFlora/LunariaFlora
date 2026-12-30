"""Render one public commit per project. Ignore forks, archives and the profile itself."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import html
import json
import re
import subprocess

USER = "LunariaFlora"
START, END = "<!-- recent:start -->", "<!-- recent:end -->"


def request(endpoint):
    return json.loads(subprocess.check_output(["gh", "api", endpoint]))


projects = request(f"users/{USER}/repos?type=owner&sort=pushed&per_page=100")
updates = []
for repo in projects:
    name = repo["name"]
    if (name.lower() == USER.lower() or repo["fork"] or repo["archived"]
            or repo["visibility"] != "public" or not repo["size"]
            or not re.fullmatch(r"[A-Za-z0-9._-]+", name)):
        continue
    commits = request(f"repos/{USER}/{name}/commits?per_page=1")
    if not commits:
        continue
    head = commits[0]
    commit = head["commit"]
    date = datetime.fromisoformat(commit["committer"]["date"].replace("Z", "+00:00"))
    day = date.astimezone(timezone(timedelta(hours=8))).strftime("%Y-%m-%d")
    title = commit["message"].partition("\n")[0].strip() or head["sha"][:7]
    if len(title) > 82:
        title = title[:79].rstrip() + "…"
    title = html.escape(title).replace("|", "&#124;").replace("`", "&#96;")
    title = "".join("&#%d;" % ord(c) if c in "[]*_~\\" else c for c in title)
    base = f"https://github.com/{USER}/{name}"
    updates.append((date, f"| {day} | [{name}]({base}) | [{title}]({base}/commit/{head['sha']}) |"))
    if len(updates) >= 8:
        break

if not updates:
    raise RuntimeError("No public updates found")
path = Path("README.md")
old = path.read_text(encoding="utf8")
before, rest = old.split(START)
_, after = rest.split(END)
rows = ["| Beijing date | Project | Latest commit |", "|---|---|---|"]
rows.extend(row for _, row in sorted(updates, reverse=True)[:4])
path.write_text(before + START + "\n\n" + "\n".join(rows) + "\n\n" + END + after, encoding="utf8")
