# Reference code (October 2026)

Copied unchanged from `hackerrank-orchestrate-deletion-audit`. These are examples to adapt, not a runnable package:
imports expect the original project layout.

| File | Reuse it for |
|---|---|
| `llm.py` | Schema-constrained calls, repair turn, retries, truncation budget, disk cache, usage ledger |
| `contract.py` | Output ordering, serialization, row and step validation |
| `agent/loop.py` | Capped tool loop, budget warning, terminal submit tool |
| `agent/tools.py` | Read-only tool specs with precise descriptions |
| `agent/prompts.py` | System prompt: role, procedure, rules, abstention, untrusted-data handling |
| `agent/verifier.py` | Deterministic gate on model decisions |
| `agent/orchestrate.py` | Model cascade and cross-case conflict resolution |
| `evaluation/metrics.py` | Status, step, field and sequence scoring |
| `evaluation/usage_report.py` | Generated token and cost report |
| `evaluation/custom_cases.py` | Synthetic dataset with hand-written expected answers |
