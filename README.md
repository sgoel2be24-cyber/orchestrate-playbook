# Orchestrate playbook

Everything from HackerRank Orchestrate October 2026 (#33 of 4,090, 82.0/100) that carries over to the next edition.

## Start here on contest day

1. Read [PLAYBOOK.md](PLAYBOOK.md), especially sections 1, 3, 7 and 8.
2. Copy `templates/CLAUDE.md` to the parent of the contest repo, then fill in the blanks from the official rules.
3. Copy `templates/DECISIONS.md`, `templates/EXPERIMENTS.md` and `templates/INTERVIEW_PREP.md` next to it, outside the repo
   so they stay out of `code.zip`.
4. Copy `tools/` next to them and test `logturn.py` on your first turn.
5. Use `templates/prompt-patterns.md` for your messages. The transcript is scored from the first turn.

## What's here

| Path | What it is |
|---|---|
| `PLAYBOOK.md` | Scoring facts, our result, timeline, framework, tricks, transcript and interview guides, checklist, traps |
| `templates/CLAUDE.md` | Build rules for the coding agent, ready to adapt |
| `templates/prompt-patterns.md` | Weak vs strong prompts, using real prompts from October |
| `templates/DECISIONS.md`, `templates/EXPERIMENTS.md` | Logs for decisions and measured changes |
| `templates/INTERVIEW_PREP.md` | Fill-in interview sheet in the judge's order |
| `tools/logturn.py` | Appends a correctly formatted `log.txt` entry, with your prompt copied verbatim from the session file |
| `tools/package.sh` | Builds and checks `code.zip` with the official command |
| `tools/scan_secrets.sh` | Scans a folder or archive for keys and your email before you share it |
| `reference/` | October code worth reusing: LLM client, agent loop, verifier, contract, metrics. Reference copies, not a runnable package. |

The complete October project is in the private repo `hackerrank-orchestrate-deletion-audit`.

Official rules change each edition and always override this playbook.
