"""Append one per-turn entry to log.txt, copying the user's prompt verbatim from the Claude Code session file.

Check the entry format against this edition's AGENTS.md before relying on it. The log is append-only.

    python3 -I logturn.py --repo /path/to/repo --tool "Claude Code" --model EXACT_MODEL_ID \
        --title "Short title" --summary "2-5 sentences" --action "file edited" --action "command run" [--dry-run]

--project-dir is the folder the session was started in, if it differs from --repo. --index -2 logs the prompt before last.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys
from datetime import datetime

SKIP_PREFIXES = ("This session is being continued from a previous conversation", "<task-notification>")


def newest_session(project_dir: str) -> str:
    encoded = re.sub(r"[^A-Za-z0-9]", "-", os.path.abspath(project_dir))
    files = glob.glob(os.path.expanduser(f"~/.claude/projects/{encoded}/*.jsonl"))
    if not files:
        sys.exit(f"no session files for {project_dir}; pass --jsonl")
    return max(files, key=os.path.getmtime)


def user_prompts(path: str) -> list[tuple[str, str]]:
    out = []
    for line in open(path, encoding="utf-8"):
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        if d.get("type") != "user" or d.get("isMeta") or d.get("isCompactSummary"):
            continue
        c = d.get("message", {}).get("content")
        if isinstance(c, list):
            parts = [x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text"]
            if not parts:
                continue
            c = "\n".join(parts)
        if not isinstance(c, str):
            continue
        text = re.sub(r"<system-reminder>.*?</system-reminder>", "", c, flags=re.S)
        text = re.sub(r'<pasted_content id="[^"]*">', "[pasted content]", text)
        text = re.sub(r'</pasted_content id="[^"]*">', "[end pasted content]", text).strip()
        if not text or text.startswith(SKIP_PREFIXES):
            continue
        ts = datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00")).astimezone()
        out.append((ts.isoformat(timespec="seconds"), text))
    return out


def git_branch(repo: str) -> str:
    done = subprocess.run(["git", "-C", repo, "branch", "--show-current"], capture_output=True, text=True)
    return done.stdout.strip() or "unknown"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--tool", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--summary", required=True)
    ap.add_argument("--action", action="append", default=[])
    ap.add_argument("--index", type=int, default=-1)
    ap.add_argument("--project-dir")
    ap.add_argument("--jsonl")
    ap.add_argument("--parent-agent", default="none")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    ts, prompt = user_prompts(a.jsonl or newest_session(a.project_dir or a.repo))[a.index]
    entry = (f"\n## [{ts}] {a.title[:80]}\n\n"
             f"User Prompt (verbatim, secrets redacted):\n{prompt}\n\n"
             f"Agent Response Summary:\n{a.summary}\n\n"
             "Actions:\n" + "".join(f"* {x}\n" for x in a.action) + "\n"
             f"Context:\ntool={a.tool}\nmodel={a.model}\nbranch={git_branch(a.repo)}\nrepo_root={a.repo}\n"
             f"worktree=main\nparent_agent={a.parent_agent}\n")
    if a.dry_run:
        sys.stdout.write(entry)
        return
    with open(os.path.join(a.repo, "log.txt"), "a", encoding="utf-8", newline="\n") as f:
        f.write(entry)
    print(f"appended entry for prompt at {ts} ({len(prompt)} chars); re-read it to confirm")


if __name__ == "__main__":
    main()
