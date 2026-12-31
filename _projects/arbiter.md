---
date: 2026-01-04T03:49:22-08:00
last_modified_at: 2026-12-13T18:00:36-08:00
title: Arbiter
layout: project
logo: /assets/images/arbiter.jpg
github: https://github.com/ashita-ai/arbiter
description: Archived. A library for evaluating model outputs and estimating the cost of a run.
archived: true
listed: false
sitemap: false
image:
  path: /assets/images/og/project-arbiter.png
  width: 1200
  height: 630
  alt: "Arbiter open source project"
---

*December 2026 update. I archived [the Arbiter repository](https://github.com/ashita-ai/arbiter). This page describes the original release.*

[Evals won't save you](/blog/your-evals-wont-save-you/) if you can't afford to run them. Arbiter estimated the cost of running each evaluator as the tests progressed.

## What it does

Arbiter provides comprehensive evaluation capabilities for large language model outputs:

- **Semantic similarity scoring** between outputs and references
- **Custom criteria evaluation** for domain-specific assessment
- **Pairwise comparison mode** for A/B testing different model responses
- **Built-in evaluators** for factuality, groundedness, and relevance
- **Batch processing** with progress tracking and concurrency control

## Cost transparency

The estimate used model prices and recorded usage. Discounts, billing rules and price changes can make the invoice differ.

## The architecture

Built on PydanticAI with provider-agnostic support across OpenAI, Anthropic, Google, Groq, Mistral, and Cohere. Pure library, with no platform signup or external servers. Results can persist to PostgreSQL or Redis.
