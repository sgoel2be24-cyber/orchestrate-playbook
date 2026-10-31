# HackerRank Orchestrate playbook

Written after the October 2026 edition ("Ghost Data Still Exists"): **#33 of 4,090, 82.0/100**.
Goal for the next edition: **top 10**. Rules change between editions, so check everything here against the official
rules first. Official rules always win.

Labels used below:
- **[measured]** came from our run, our numbers, or HackerRank's published analysis.
- **[hypothesis]** is our best explanation, not proven.

---

## 1. The result, and what it teaches

| Signal | Weight | Our score | % | Context |
|---|---:|---:|---:|---|
| Output CSV | 30 | 28.8 | 96% | Tied #38; top score 29.4 |
| Code ZIP | 30 | 24.6 | 82% | Tied #9; top score 25.5 |
| AI interview | 30 | 22.5 | 75% | Neighbours on the board: 24.0–27.3 |
| Chat transcript | 10 | 6.1 | 61% | Most top finishers: 9+ |
| **Total** | 100 | **82.0** | | Winner 88.6, 2nd 88.5, 3rd 87.6 |

**[measured]**
- Output + code was 53.4/60, **4th of 4,090**. The technical build was already top-tier.
- Against the winner (88.6) we were 6.6 behind: 6.0 on interview + transcript (28.6 vs 34.6) and 0.6 on output + code
  (53.4 vs 54.0). With the winner's interview and transcript scores added to ours, we'd have had 88.0, which is 3rd.
- HackerRank's analysis: every May top-10 finisher was in the top quartile on **all four** signals. No single metric
  reproduces the leaderboard.

**The lesson:** the next points are in the transcript and interview, not more pipeline polish. They cost almost
nothing compared with engineering work, so plan them from hour one.

Past results: ~37th of 1,773, ~142nd of ~2K, ~126th of 2K+, then 33rd of 4,090.

---

## 2. How the score works

Weights confirmed in October: code 30, output 30, interview 30, transcript 10. Tie-break: interview → code → output → chat.

| Signal | What it judges |
|---|---|
| Code ZIP | Agent architecture, prompt and tool design, robustness, engineering quality visible in source |
| Output | Accuracy, and safety on adversarial inputs |
| Interview | Technical depth, problem understanding, judgment, communication, honesty about limitations |
| Transcript | Ownership of decisions, precise technical instructions, iteration, verification, safety awareness |

Published findings worth remembering **[measured, HackerRank's analysis]**:
- **Engineering loop:** plan → implement → run → debug → correct → review. Transcripts with 5–6 visible stages averaged
  42.1 on the other evaluations, versus 27.4 for two or fewer.
- **Evaluation:** a repeatable eval pipeline appeared in 98.9% of top-quarter submissions versus 68.6% of the bottom quarter.
- **Architecture, top 50 across four editions:** 46.5% single agent with tools/RAG, 35% model-assisted pipeline,
  14% multi-agent. Pure deterministic pipelines clustered in the bottom quarter. More agents did not win; engineering
  around model uncertainty did.
- **Interview score correlations:** total words 0.615, share of longer answers 0.631, specificity 0.583, very short
  answers −0.568. Answer fully the first time.
- Strong teams gave different models different roles.
- "Let the model describe, let deterministic code decide" (an August winner).

---

## 3. Timeline to follow (24-hour format)

First-hour items below are what we did. Times after that are a suggested plan **[hypothesis]**, adjusted for what we
got wrong.

| When | What |
|---|---|
| Hour 0–1 | Read every official file. Fill in `templates/CLAUDE.md`. Set up `log.txt` logging and test it. Copy the zip command. |
| Hour 1–2 | Profile the **test** data, not only the samples. Model bake-off. Architecture decision, in your own words, in the chat. |
| Hour 2–6 | Parsers/fact layer + one-command eval on samples, first. Get a complete valid `output.csv` early. |
| Hour 6–12 | Linking and hard logic. Health checks and pseudo-gold on the test set. Log every experiment. |
| Hour 12–16 | The agent, verifier, tests, custom cases. |
| Mid-way | Run a **separate read-only research session**: "what are we missing?" Don't leave this to the end. |
| Last 6 hours | Freeze features. Code review, clean-clone run, no-key run, spec check. Rehearse the interview out loud twice. |
| Last 2 hours | Package, verify, upload. Keep usage budget for the 30-minute interview. |

Our actual: start 18:00; first full valid output ~23:00; agent ~01:15; fingerprint shipped ~08:30; submitted ~13:45.

---

## 4. The technical framework that worked

Full code: private repo `hackerrank-orchestrate-deletion-audit`. Key pieces are copied to `reference/`.

1. **Models interpret, code controls.** Decide per sub-task: does it need judgment or precision? Models: images/PDFs,
   intent, ambiguous judgment. Code: parsing, rules, ordering, the output contract.
2. **One real agent, narrow job.** A single tool-calling loop on the task that actually needs judgment. Check first
   where judgment is really needed: we found policy conditions never failed in the data, so a model there only adds
   risk. The agent got read-only tools, one schema-validated submit tool, a call cap and a budget warning.
3. **Deterministic verifier behind the agent.** The model proposes; code checks every cited evidence id. No citation,
   no acceptance. Every failure path falls back to a deterministic answer.
4. **Fact layer.** Parse every evidence format into one typed observation. Exact lookup beats vector RAG when grading is exact.
5. **Every model call:** json_schema output, Pydantic validation, a repair turn, retries with backoff, doubled budget
   on truncation (`finish_reason=length`), disk cache, usage ledger. See `reference/llm.py`.
6. **Cross-model guard for vision.** Keep an extracted record only if two models saw it or another source corroborates it.
   It rejected 7 invented IDs on one screenshot. **[measured]**
7. **Model cascade.** Cheap model on everything, stronger one only for unverified cases. Union of both, at a fraction of the cost.
8. **Output is a contract.** One module owns ordering, serialization and validation. Every run validates itself and
   exits non-zero on a violation.
9. **Never claim success without evidence.** If nothing proves a state, say so in a contract-valid way.
10. **Caching makes reruns free and deterministic.** Temperature 0 alone is not reproducible. A clean-clone run still
    reproduced our output 518/518 **[measured]**.

---

## 5. Tricks that moved the score

| Trick | Effect **[measured]** |
|---|---|
| Profile the test set before trusting samples | Samples: 20 cases missing a link. Test: 342. It changed the plan. |
| **Pseudo-gold:** on unlabelled test cases where a stronger signal shows the answer, hide it and see whether the new rule recovers it | Rejected case_id order (14/30, chance) and timing-only attribution (9 right, 23 wrong). Validated the fingerprint (0 wrong of 158). |
| **Measure the chance rate** of any pattern against wrong candidates | Own runs fit 100%, other runs ~10%. This is what separates a signal from a coincidence. |
| Look at raw data at finer resolution | We compared timestamps only in minutes for most of the contest. Second-level timing exposed a 30-second grid and took samples from 65.6% to 90.6% exact. |
| **Global assignment, not per-case matching** | Requests compete for the same events, so solve them together; one anchor can resolve its neighbours. |
| Use outcome families | Completed actions belong only to COMPLETE requests (114/114); final-result actions only to INCOMPLETE ones (546/546). |
| Separate read-only research session | Found the biggest win of the contest. Reimplemented rules behind switches and proved 0 diff with all switches off. |
| Challenge your "unreachable" labels | case_08 turned out to be reachable after we'd called it impossible. |
| Use the leaderboard as a target | The leader's 0.875 on the samples showed more was possible and triggered the research session. |
| Every rule narrows but never empties | `keep_or_all`: a wrong rule can't remove the right answer. |
| Don't add rules that change 0 test rows just to lift samples | Avoids overfitting and an awkward interview question. |
| Guess only when it pays | Our estimate: a coin-flip guess helps exact-match scoring and is roughly neutral for F1 at 2 candidates, negative at 3+. Always flag guesses. |

**Rule to respect:** no hardcoded labels and no case-number tricks. Patterns must be validated on independent signals.

**How to hunt next time (ask in the research brief):**
- Which events could be tied together at finer resolution?
- What's ignored by our parsers: fields, columns, log keys?
- Does a rare subgroup of cases follow a different template?
- Are "unreachable" cases truly unreachable?
- Do two runs (samples vs test) see the same data? Ours didn't: requests in the other file were silently
  classified differently until we fixed it.

---

## 6. Evaluation setup that worked

- One command: samples + custom cases → status, step precision/recall, field accuracy, exact sequence, failing-row diffs.
- Custom cases hand-written from the rules, one failure mode each. **Mutation-test them:** break a feature and confirm exactly
  one case fails.
- Test-set health checks: citations after the cutoff, unknown ids, fallback counts, intent disagreements, basis mix.
- Independent cross-checks from the data itself: our 10 non-deletion cases matched the 10 accounts the intake log flagged.
- `EXPERIMENTS.md` with before/after numbers for every change. It's also your best interview material.

---

## 7. Transcript: how to get 9+

We scored 6.1. In an earlier edition, prompts written with ChatGPT's help and given to Codex scored 9.2.

**[hypothesis]** Why ours was low: too many short or vague messages ("continue", "try again", "any more improvements?",
"check our code"). The score doesn't reveal which entries counted, so treat this as our best guess.

What the judge looks for: ownership, precise instructions, iteration, verification, safety awareness.

Every message should carry at least one of these:
- **A decision:** "I chose X over Y because Z."
- **A constraint:** model, library, threshold, schema, file path.
- **A check:** "run the eval, show failing rows, revert if precision drops."
- **Pushback:** "are you sure? show me the evidence."
- **A safety thought:** injection, hallucination, ambiguity, out-of-scope inputs.

Use `templates/prompt-patterns.md`. Drafting prompts with another assistant first is fine, as long as they direct real
work and you understand them. See that file for the before/after versions.

Rules:
- Keep `log.txt` format-valid from the first turn. It's append-only: never edit or delete entries.
- Never fabricate or pad the transcript. The agent trace holds the raw session, so an edited log would contradict it.
- Make each milestone show the whole loop: plan → implement → run → debug → correct → review.
- Avoid "continue". Say what to continue, and what you expect to see.

---

## 8. Interview: how to get 27+

We scored 22.5. Our usage limit ran out near the end and the last answers were weak. **[measured]**

**[hypothesis]** Depending on live AI help left us exposed when it stopped. Assume you must be able to answer alone.

- 30-minute voice interview by an AI judge that has already read your code and transcript.
- Topics, usually in this order: overview, retrieval and architecture, safety and failure handling, implementation,
  testing and evaluation, production monitoring, what's different.
- **Answer shape:** direct answer → implementation detail → reasoning or trade-off → evidence → limitation or fallback.
- Say "I chose / measured / rejected", kept separate from "I had the agent implement".
- State limits as gap → current fallback → next step. Honest limits help.
- Go long and specific. Very short answers correlate strongly with low scores.
- Know exact numbers, file names and one case walkthrough cold.
- Expect questions from your log, including awkward ones.
- Expect a question on who found what: be precise about what you steered and what the AI found.
- Know why every constant has its value (they asked about ours: the 30-day and 35-minute windows).

Before you upload:
1. Fill in `templates/INTERVIEW_PREP.md`.
2. Rehearse out loud twice, with a timer, without notes.
3. Do a mock interview with an AI that scores each answer.
4. Check you have usage budget for the full 30 minutes.
5. Take the interview when you're fresh, inside the window.

---

## 9. Final-day checklist

- [ ] Output: exact header, row count, sort order (we used numeric, confirmed by staff), valid JSON, consecutive step numbers.
- [ ] Independent spec check: a fresh script that imports none of your code.
- [ ] Clean run from a fresh unzip with an empty cache; compare with `output.csv`.
- [ ] No-key run: fallback passes the contract.
- [ ] Line-by-line review of the final diff.
- [ ] Every number in README and reports matches the last run.
- [ ] Upstream repo: `git fetch`, confirm the dataset is unchanged.
- [ ] Read help-desk threads for staff answers.
- [ ] `code.zip` built with the official command; nothing forbidden; matches HEAD; `tools/scan_secrets.sh` clean.
- [ ] Check slots: the transcript slot takes `log.txt`, never the trace archive.
- [ ] Trace zip per the official instructions, with secrets and personal data redacted.
- [ ] Upload hours early. Submission is one-shot.

---

## 10. Mistakes and traps (so we don't repeat them)

| Trap | Fix |
|---|---|
| Scratchpad tools vanished after the contest | Keep helpers in `tools/` here |
| Log helper quoted a context summary and a task notification as the "user prompt" | Fixed in `tools/logturn.py`; re-read the new entry anyway |
| Usage limit ran out mid-interview and mid-research | Budget for it; finish research early |
| Keyword cross-check silently used for the other request file, so runs saw different data | Same logic for everything that competes |
| Fallback path untested until the last day (COMPLETE with no steps) | Test the no-key path early |
| "21 unit tests" and other stale numbers in docs | Re-check every number at the end |
| Usage report from a cached run shows 0 fresh calls | Explain the caching, or generate it from a fresh run |
| `echo =====` breaks in zsh; an apostrophe in the folder path breaks inline Python | Use plain folder names |
| Scope creep at the end | Freeze features; only fix what a check proves broken |

---

## 11. Sources

- Official: problem statement, `AGENTS.md`, submission overview, HackerRank's "Behind the Scenes" write-ups, help-desk staff answers.
- Our own: `hackerrank-orchestrate-deletion-audit` (`PIPELINE.md`, `log.txt`, `notes/DECISIONS.md`, `notes/EXPERIMENTS.md`,
  `notes/RESEARCH_preprocessing.md`, evaluation report).
- Final standings: the public leaderboard, plus your own scrape of all 4,090 entries.
