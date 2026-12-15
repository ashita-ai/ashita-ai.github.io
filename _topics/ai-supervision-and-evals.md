---
date: 2026-12-13T05:26:37-08:00
last_modified_at: 2026-12-13T18:00:36-08:00
title: "AI Supervision, Evals & Verification"
order: 2
description: "A green dashboard can hide a broken detector. Work through the numbers, then decide where a human review helps."
sections:
  - title: "Why evals and LLM judges break in production"
    intro: "What fails when teams rely on benchmark scores, uncalibrated confidence, noisy detectors, and green infrastructure dashboards."
    posts:
      - /blog/the-detector-that-said-yes/
      - /blog/your-evals-wont-save-you/
      - /blog/healthy-metrics-broken-agent/
      - /blog/confidence-is-not-a-signal/
      - /blog/the-alarm-budget/
      - /blog/the-escalation-interface/
  - title: "Supervision, review, and staying awake"
    intro: "Designing supervisors, checkable gates, and accountability when AI systems generate work faster than humans can read it."
    posts:
      - /blog/your-agents-need-a-supervisor/
      - /blog/the-supervisor-was-supposed-to-be-smarter/
      - /blog/the-cost-of-doubt/
      - /blog/review-was-never-the-gate/
      - /blog/the-seeing-problem/
      - /blog/what-we-called-pattern-matching/
      - /blog/post-ai-encryption/
      - /blog/bonded-experts/
      - /blog/catching-up-to-riemann/
guides:
  - slug: randomness
    note: "Base rates, heavy tails, small-sample uncertainty, and why averages mislead when rare failures dominate."
  - slug: queues
    note: "Utilization cliffs, retry storms, fan-out latency, and why review queues collapse well before reaching full capacity."
  - slug: p-vs-np
    note: "Explore examples of efficient verification and the open question of efficient search."
  - slug: cryptography
    note: "Estimate the extra network traffic from changing certificate and signature sizes."
  - slug: riemann
    note: "Prime waves, zeta zeros, and what a 17-million-line machine-checked proof settles without making it easy to read."
projects:
  - akashi
---

I had a detector that passed every example I gave it. Later, I learned what it would take to measure its mistakes. These essays follow the gap between a passing test and a useful decision.
