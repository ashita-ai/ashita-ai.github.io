---
date: 2026-01-08T18:58:11-08:00
last_modified_at: 2026-12-13T18:00:36-08:00
title: Conduit
layout: project
logo: /assets/images/conduit.jpg
github: https://github.com/ashita-ai/conduit
description: Archived. A router that learned which model to use from feedback on earlier requests.
archived: true
listed: false
sitemap: false
image:
  path: /assets/images/og/project-conduit.png
  width: 1200
  height: 630
  alt: "Conduit open source project"
---

*December 2026 update. I archived [the Conduit repository](https://github.com/ashita-ai/conduit). This page describes the original release.*

Conduit learns which LLM works best for each type of query.

A simple "what time is it in Tokyo" does not need a frontier model. Neither does "summarize this paragraph." But the cognitive overhead of deciding per-query adds up fast, so most teams default to the expensive option. [Context windows are not free](/blog/context-windows-are-not-free/), and neither is routing everything to GPT-4.

## What it does

Conduit includes 11 routing algorithms, from simple baselines to Bayesian bandits:

- **Adaptive routing** that learns from feedback
- **Multi-objective optimization** balancing quality, cost, and latency
- **Multiple strategies** including Thompson Sampling, UCB, epsilon-greedy, and more
- **Provider agnostic** across OpenAI, Anthropic, Google, and more

## How it works

In the Thompson sampling strategy, the router samples a possible reward for each model and selects the highest draw. Feedback updates the estimates. How quickly they improve depends on the traffic and the quality of the feedback.

## Preliminary results

The [launch essay](/blog/introducing-conduit/) compares two workloads. Random routing beat the selected fixed model on both. I withdrew the cost comparisons after finding a pricing mismatch in the benchmark. Without a reliable price table and results for every fixed model, I can’t say how much a customer would save.
