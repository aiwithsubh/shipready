"""Rebuild ROADMAP.md from this repo's GitHub milestones and issues.

GitHub Issues are the single source of truth:
- a closed feature issue      -> "Shipped"
- open issues in the current milestone (the earliest open one) -> "Shipping now"
- open issues in later milestones -> "Next"
- open issues labelled "later" (no milestone) -> "Later"

Run it locally:   uv run python scripts/update_roadmap.py
It also runs automatically from .github/workflows/roadmap.yml when an issue changes.
Only the Python standard library is used, so it needs no extra install.
"""

import json
import os
import urllib.request
from datetime import date

REPO = os.environ.get("GITHUB_REPOSITORY", "aiwithsubh/shipready")
API = f"https://api.github.com/repos/{REPO}"
OUTPUT_FILE = "ROADMAP.md"


def get_json(path):
    """GET one GitHub API path and return the parsed JSON."""
    request = urllib.request.Request(API + path, headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:  # optional locally, provided automatically in GitHub Actions
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def get_issues():
    """All issues (open and closed), skipping pull requests, which the API also returns."""
    issues, page = [], 1
    while True:
        batch = get_json(f"/issues?state=all&per_page=100&page={page}")
        issues += [item for item in batch if "pull_request" not in item]
        if len(batch) < 100:
            return issues
        page += 1


def label_names(issue):
    return [label["name"] for label in issue["labels"]]


def issue_line(issue):
    return f"- [{issue['title']}]({issue['html_url']}) (#{issue['number']})"


def count_issues(issues):
    """Open and closed issues per milestone title, counted from the issues themselves.
    (GitHub's own milestone counters can lag behind after issues move between milestones.)"""
    counts = {}
    for issue in issues:
        if issue["milestone"]:
            title = issue["milestone"]["title"]
            open_count, closed_count = counts.get(title, (0, 0))
            if issue["state"] == "open":
                open_count += 1
            else:
                closed_count += 1
            counts[title] = (open_count, closed_count)
    return counts


def build_markdown(milestones, issues):
    # Milestones are named after versions (v0.1.0 ...); sort them by due date.
    milestones = sorted(milestones, key=lambda m: m.get("due_on") or "9999")
    counts = count_issues(issues)
    open_milestones = [m for m in milestones if m["state"] == "open" and counts.get(m["title"], (0, 0))[0] > 0]
    current = open_milestones[0]["title"] if open_milestones else None

    shipped, now, upcoming, later = [], [], [], []
    for issue in issues:
        milestone = issue["milestone"]["title"] if issue["milestone"] else None
        if issue["state"] == "closed" and "wontfix" not in label_names(issue):
            shipped.append(issue)
        elif issue["state"] == "open" and milestone and milestone == current:
            now.append(issue)
        elif issue["state"] == "open" and milestone:
            upcoming.append(issue)
        elif issue["state"] == "open" and "later" in label_names(issue):
            later.append(issue)

    lines = [
        "# ShipReady roadmap",
        "",
        (
            f"Generated from GitHub [milestones](https://github.com/{REPO}/milestones) and "
            f"[issues](https://github.com/{REPO}/issues) by `scripts/update_roadmap.py`. "
            "Don't edit by hand. Release notes: [CHANGELOG.md](CHANGELOG.md)."
        ),
        "",
        f"_Last updated: {date.today().isoformat()}_",
        "",
        "## Releases",
        "",
        "| Version | Theme | Due | Progress |",
        "|---|---|---|---|",
    ]
    for m in milestones:
        open_count, closed_count = counts.get(m["title"], (0, 0))
        total = open_count + closed_count
        due = (m.get("due_on") or "")[:10]
        status = "✅ shipped" if total and open_count == 0 else f"{closed_count}/{total} features"
        theme = (m.get("description") or "").split(".")[0]
        lines.append(f"| [{m['title']}]({m['html_url']}) | {theme} | {due} | {status} |")

    def section(title, items, empty):
        out = ["", f"## {title}", ""]
        out += [issue_line(i) for i in sorted(items, key=lambda i: i["number"])] or [empty]
        return out

    lines += section(f"🚧 Shipping now ({current or 'nothing open'})", now, "_Nothing in progress._")
    lines += section("⏭️ Next", upcoming, "_Nothing planned yet._")
    lines += section("💡 Later (ideas, not scheduled)", later, "_No ideas logged._")
    lines += section("✅ Shipped", shipped, "_Nothing shipped yet._")
    return "\n".join(lines) + "\n"


def main():
    markdown = build_markdown(get_json("/milestones?state=all&per_page=100"), get_issues())
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(markdown)
    print(f"Wrote {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
