---
title: "AI Supervision, Evals & Verification"
order: 2
description: "Why LLM judges and green dashboards miss agent failures, and how supervision changes when verifiers outrun human review."
sections:
  - title: "Why evals and LLM judges break in production"
    intro: "What fails when teams rely on benchmark scores, uncalibrated confidence, noisy detectors, and green infrastructure dashboards."
    posts:
      - /blog/your-evals-wont-save-you/
      - /blog/healthy-metrics-broken-agent/
      - /blog/the-detector-that-said-yes/
      - /blog/confidence-is-not-a-signal/
      - /blog/the-alarm-budget/
      - /blog/the-escalation-interface/
  - title: "Supervision, review, and staying awake"
    intro: "Designing supervisors, checkable gates, and accountability when AI systems generate work faster than humans can read it."
    posts:
      - /blog/your-agents-need-a-supervisor/
      - /blog/the-supervisor-was-supposed-to-be-smarter/
      - /blog/review-was-never-the-gate/
      - /blog/the-seeing-problem/
      - /blog/bonded-experts/
      - /blog/catching-up-to-riemann/
guides:
  - slug: randomness
    note: "Base rates, heavy tails, small-sample uncertainty, and why averages mislead when rare failures dominate."
  - slug: queues
    note: "Utilization cliffs, retry storms, fan-out latency, and why review queues collapse well before reaching full capacity."
  - slug: p-vs-np
    note: "Why checking a solution is fundamentally easier than finding one, and where verification asymmetry actually helps."
  - slug: riemann
    note: "Prime waves, zeta zeros, and what a 17-million-line machine-checked proof settles without making it easy to read."
projects:
  - akashi
---

Most production agent failures do not look like crashes. An infinite loop burns through API budget while latency and error-rate dashboards stay green, or a conflict detector tuned for months turns out under blind labeling to say yes to almost everything. Standard eval suites and human code review rarely catch those failure modes because the bottlenecks are base rates, alarm budgets, and what gets checked before output hits production.

The essays below start with why common evaluation and monitoring habits break under real traffic, then follow what happens to supervision when systems outpace human reading speed. The thread running through all of them is simple: replace passive review with checkable invariants, bounded escalation, and clear accountability when nobody can inspect every line.
