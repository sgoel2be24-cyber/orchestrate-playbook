# Prompt patterns for the transcript

The transcript judges ownership, precise instructions, iteration, verification and safety awareness.
Use your own words, and only send prompts for work you actually want done. Never edit past log entries.

## Weak vs strong

| Weak | Strong |
|---|---|
| continue | Continue with the run linker. Done means: each case has one account, 0 contract violations. Show the sample metrics before and after. |
| try again | The last run stopped at the usage limit. Resume from the research report, re-measure the top claim yourself first, and don't ship anything that changes a status without showing me. |
| any more improvements? | List the 5 largest gaps on the test set, sized by the rows they affect. For each: root cause, cheapest fix, risk. I'll pick. |
| check our code | Review the diff since commit X for correctness bugs, unused code and functions over 40 lines. Fix what's proven. Confirm output.csv stays byte-identical. |
| make it better | Sample sequence accuracy is 62.5% and the leader has 87.5%. Group the 12 failing rows by root cause and tell me which groups are fixable from participant data. |
| is everything ok? | Check output.csv against each rule in the spec, using a fresh script that imports none of our code. Report pass or fail per rule. |

## Real October prompts that worked

- "Output first: make model calls concurrent, run all 518 cases, validate output.csv, and add test-set health metrics.
  Then a 30-minute timebox on a disambiguating run signal, then the agent with a run-candidates tool."
- "Lock glm-5p3-flash for vision and intent, with deepseek-v4p1-flash as a second opinion on the 15 screenshots/PDFs."
- "Are you sure, building the deletion run linker is the next step?"
- "Guess one-to-one in the balanced two-request slots, pairing by run order, flag each as a guess in the run report, and
  measure it."

## Templates

**Decision**
> I'm choosing [X] over [Y] because [measured reason]. Record it in DECISIONS.md with what would make us change it.

**Build with limits**
> Implement [thing] in [file]. Constraints: [library, schema, cap]. Don't change [what]. When done, run [command] and show
> me [metric] before and after, plus the failing rows.

**Measure before building**
> Before writing code, measure [hypothesis] on [data]. Report the rate, the chance rate and the rows affected. If it's
> below [threshold], we drop it.

**Pushback**
> That number looks too good. How does it hold on the test set? Validate on cases with independent labels, and show
> me where it fails.

**Regression**
> Precision dropped from [a] to [b]. Find which rows caused it, explain the root cause, and revert unless the fix is
> clear. Add the result to EXPERIMENTS.md.

**Safety**
> Add custom cases for [injection inside evidence / a third-party request / hallucinated IDs]. Expected answers come
> from the rules. If one fails, fix the root cause, not the test.

**Review**
> Review this milestone's diff as a strict reviewer. Rank findings by severity and fix confirmed ones. Then re-run
> everything and confirm which output rows changed.

**Research**
> Start a separate read-only session on [area]. Target: [metric]. Challenge these assumptions: [list]. Rules: no label
> shortcuts, validate on independent cases, report rows changed. Deliver a ranked report.
