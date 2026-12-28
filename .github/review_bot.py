"""Review bot: reports functions without a docstring, bare excepts and eval calls in a PR's added lines."""

import ast
import base64
import json
import os
import re
import urllib.request

MARKER = "<!-- ckm-review-bot -->"
REPO = os.environ["GITHUB_REPOSITORY"]
PR = os.environ["PR_NUMBER"]


def api(path, data=None):
    """Call the GitHub REST API."""
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/{path}",
        data=json.dumps(data).encode() if data else None,
        headers={"Authorization": f"Bearer {os.environ['GH_TOKEN']}", "Accept": "application/vnd.github+json"},
    )
    with urllib.request.urlopen(req) as res:
        return json.load(res)


def added_lines(patch):
    """Return the new-file line numbers a unified diff adds."""
    lines, number = set(), 0
    for row in patch.splitlines():
        hunk = re.match(r"@@ -\S+ \+(\d+)", row)
        if hunk:
            number = int(hunk.group(1))
        elif row.startswith("+"):
            lines.add(number)
            number += 1
        elif not row.startswith(("-", "\\")):
            number += 1
    return lines


def findings_for(path, source, added):
    """Return (line, message) findings for one Python file."""
    found = []
    for node in ast.walk(ast.parse(source)):
        span = set(range(getattr(node, "lineno", 0), (getattr(node, "end_lineno", None) or 0) + 1)) & added
        if not span:
            continue
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and not ast.get_docstring(node):
            found.append((min(span), f"`{node.name}` has no docstring. Add one that says what it does and returns."))
        elif isinstance(node, ast.ExceptHandler) and node.type is None:
            found.append((node.lineno, "Bare `except:` hides every error. Catch the specific exception."))
        elif isinstance(node, ast.Call) and getattr(node.func, "id", "") == "eval":
            found.append((node.lineno, "`eval` runs arbitrary code. Parse the input instead."))
    return found


def main():
    """Review the pull request and post the result."""
    head = api(f"pulls/{PR}")["head"]["sha"]
    comments = []
    for item in api(f"pulls/{PR}/files?per_page=100"):
        path = item["filename"]
        if not path.endswith(".py") or path.startswith(".github/") or item["status"] == "removed":
            continue
        source = base64.b64decode(api(f"contents/{path}?ref={head}")["content"]).decode()
        for line, message in findings_for(path, source, added_lines(item.get("patch", ""))):
            comments.append({"path": path, "line": line, "side": "RIGHT", "body": f"{MARKER}\n{message}"})
    count = len(comments)
    score = max(1, 4 - count // 2) if count else 5
    summary = f"{count} finding(s)." if count else "No findings."
    api(f"pulls/{PR}/reviews", {"commit_id": head, "event": "COMMENT", "comments": comments,
                                "body": f"{MARKER}\nReview bot: {summary} Score: {score}/5 (commit {head[:7]})."})


if __name__ == "__main__":
    main()
