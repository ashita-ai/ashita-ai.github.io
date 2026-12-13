---
title: "AI Compute, Economics & Engineering Attention"
order: 3
description: "Token unit economics, context window costs, attention residue, and how to build engineering stacks that hold up over time."
sections:
  - title: "Tokens, context windows, and unit economics"
    intro: "Where AI budgets actually go once pilots meet real workloads, and why organizational incentives override architecture diagrams."
    posts:
      - /blog/the-token-tax/
      - /blog/context-windows-are-not-free/
      - /blog/the-cost-of-being-wrong/
      - /blog/the-ai-pilot-graveyard/
      - /blog/the-incentive-problem/
  - title: "Attention residue, comprehension, and building for tomorrow"
    intro: "What happens to engineering judgment when context switching feels cheap, and which technical investments compound over decades."
    posts:
      - /blog/all-the-attention-in-the-world/
      - /blog/the-cost-of-a-context-switch-just-dropped/
      - /blog/the-attention-economy-of-engineering/
      - /blog/the-three-debts/
      - /blog/building-for-tomorrow/
      - /blog/the-fifty-year-stack/
guides:
  - slug: ai-compute
    note: "H100 memory bandwidth walls, KV cache sizing, batching tradeoffs, and test-time compute budgets."
  - slug: data-centers
    note: "Rack density, cooling tradeoffs, PUE accounting quirks, water use, and backup power chains behind inference."
  - slug: information
    note: "Shannon entropy, compression limits, cross-entropy loss, and why identical perplexity can hide very different errors."
  - slug: game-theory
    note: "Incentives, repeated play, congestion games, and why rational local choices degrade shared engineering systems."
---

Cheaper per-token pricing did not eliminate AI bills. It moved the spend into stateless context replay, silent error costs, and pilots that look impressive in isolation before stalling in production. On the human side, parallel coding agents lowered the felt cost of switching tasks while quietly handing the review and comprehension bill back to engineers.

The first section tracks where AI budgets and organizational incentives actually go under real workloads. The second turns to the scarcer constraint across the desk: human attention, comprehension debt, and stack choices meant to outlast the current model cycle.
