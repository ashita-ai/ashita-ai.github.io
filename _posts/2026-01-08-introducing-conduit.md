---
sitemap: false
layout: post
previous_date: 2025-12-09
last_modified_at: 2026-12-13
correction: "I overstated the evidence for adaptive routing and quoted costs from a mislabeled price table. I removed the dollar comparisons and unsupported traffic thresholds and added the random baseline."
title: "Route Smarter, Not Harder"
seo_title: "Route Smarter, Not Harder: Bandit LLM Model Routing"
date: 2026-01-08
category: "architecture"
description: "Sending every query to a frontier LLM wastes budget on simple tasks. Conduit uses contextual bandits to balance model quality, cost, and latency."
tags: [architecture, economics, open-source]
image:
  path: /assets/images/og/blog-introducing-conduit.png
  width: 1200
  height: 630
  alt: "Route Smarter, Not Harder"
---

*December 2026 update. I archived [the Conduit repository](https://github.com/ashita-ai/conduit). This article describes the original release.*

I have a confession: I route most of my queries to Claude Sonnet. Not because every query needs it, but because I do not want to think about which model to use.

This is expensive laziness. A simple "what time is it in Tokyo" does not need a frontier model. Neither does "summarize this paragraph" or "fix this typo." But the cognitive overhead of deciding per-query adds up fast, so I default to the expensive option.

Conduit is my attempt to stop doing that.

## The routing problem

If you use multiple LLM providers, you face three choices:

1. **Overspend** — Route everything to expensive models. Quality guaranteed, budget destroyed.
2. **Underspend** — Route everything to cheap models. Budget preserved, quality inconsistent.
3. **Manual rules** — Write if/else logic based on query patterns. Brittle, breaks when models change.

None of these are good. The first wastes money. The second wastes time debugging bad outputs. The third wastes engineering effort on routing logic that needs constant maintenance.

## Learning to route

Conduit takes a different approach: it learns which model works best for each type of query.

Conduit includes 11 routing algorithms, from simple baselines to contextual bandits. [Dueling Bandit](https://www.cs.cornell.edu/people/tj/publications/yue_joachims_09a.pdf) uses pairwise comparisons. It scored highest on one of my two tests.

```python
from conduit import Router, Query

router = Router()

# Conduit picks the model
decision = await router.route(
    Query(text="What is the capital of France?")
)

# After you get results, tell Conduit how it went
await router.feedback(
    decision_id=decision.id,
    quality=0.95  # 0-1 scale
)
```

A scored request gives a learning router feedback. How much traffic it takes to learn a useful pattern depends on the mix of requests and how often the feedback distinguishes the models.

## What it optimizes

Conduit balances three objectives:

| Objective | Default Weight | What it measures |
|-----------|----------------|------------------|
| Quality | 70% | Did the response meet expectations? |
| Cost | 20% | How much did the API call cost? |
| Latency | 10% | How long did it take? |

The weights are configurable per-query. A user-facing chat might prioritize latency. A batch analysis job might prioritize cost. A critical decision might prioritize quality at any price.

## Benchmark results

*These preliminary scores come from the [archived benchmark results](https://github.com/ashita-ai/conduit-benchmark/blob/main/BENCHMARK_RESULTS.md). I haven’t reproduced the runs. The benchmark price table lists GPT-4 Turbo at $1.25 per million input tokens and $10 per million output tokens. [OpenAI lists $10 and $30](https://developers.openai.com/api/docs/models/gpt-4-turbo). I wouldn’t use these runs to estimate a bill.*

I tested all 11 algorithms on two datasets:

- **MMLU** (Massive Multitask Language Understanding): 1000 multiple-choice questions across 57 subjects from STEM to humanities. Tests breadth of knowledge.
- **GSM8K** (Grade School Math 8K): 1319 math word problems requiring multi-step reasoning. Tests logical problem-solving.

For each query, algorithms route to one of the available models, then receive feedback on whether the answer was correct. Quality is the percentage of correct answers.

**MMLU (1000 queries)** — 6 models: GPT-4o-mini, GPT-4o, GPT-4-turbo, Claude Sonnet 4.5, Claude Opus 4.5, Gemini 2.5 Pro

| Algorithm | Quality |
|-----------|---------|
| Dueling Bandit | 93.2% |
| Hybrid UCB1+LinUCB | 91.1% |
| Thompson Sampling | 90.3% |
| Random | 86.9% |
| Static model (GPT-4-turbo) | 82.0% |

**GSM8K (1319 queries)** — 8 models: Claude Haiku/Sonnet/Opus 4.5, Gemini 2.5 Flash/Pro, GPT-5 Mini/Nano/5

| Algorithm | Quality |
|-----------|---------|
| Hybrid UCB1+LinUCB | 95.3% |
| Dueling Bandit | 95.1% |
| Thompson Sampling | 92.9% |
| Random | 90.2% |
| Static model (Gemini 2.5 Pro) | 87.0% |

Random routing beat the fixed model on both tests. That’s a problem for the comparison. The top learning router beat random by 6.3 percentage points on MMLU and 5.1 on GSM8K. To find out what I’d actually save, I’d rerun every candidate on its own, check the prices against the invoices and compare quality at a common budget.

## When to use it

I’d start with a sample of real requests that vary in difficulty and have a reliable way to score the answers. If one model wins on both cost and quality across the sample, I’d save myself the work of operating a router.

Conduit is also intentionally narrow. No streaming yet (batch only). No multi-tenancy. No web UI. No built-in auth. No fine-tuning. If you need enterprise features like SSO, SOC2 compliance, or a dashboard, look at [Portkey](https://portkey.ai/) or [Martian](https://withmartian.com/). Conduit is for people who want a simple library they control.

The [archived repository](https://github.com/ashita-ai/conduit) preserves the implementation.

## The first thousand requests

The cold start problem. Conduit needs traffic to learn, but it routes poorly before it has learned. The exploration phase, where it deliberately tries suboptimal models to gather data, costs real money on real queries. I do not have a good answer for how long the exploration phase lasts or how much it costs relative to steady-state savings.

Model providers also update pricing and capabilities without notice. Whether bandit algorithms can adapt fast enough to track provider-side changes is an open question.

---

*This is part of a series on the tools I am building at Ashita AI. See also: [Engram](/blog/introducing-engram/), memory that does not lie. [Tessera](/blog/introducing-tessera/), data contracts for agentic engineering. For the cost problem Conduit addresses, see [The Token Tax](/blog/the-token-tax/).*
