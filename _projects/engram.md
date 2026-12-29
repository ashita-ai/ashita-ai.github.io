---
date: 2026-01-04T03:49:22-08:00
last_modified_at: 2026-12-13T18:00:36-08:00
title: Engram
layout: project
logo: /assets/images/engram.jpg
github: https://github.com/ashita-ai/engram
description: Archived. A memory store for AI agents that keeps source material alongside summaries.
archived: true
listed: false
sitemap: false
image:
  path: /assets/images/og/project-engram.png
  width: 1200
  height: 630
  alt: "Engram open source project"
---

*December 2026 update. I archived [the Engram repository](https://github.com/ashita-ai/engram). This page describes the original release.*

A summary can turn “I might move in March” into “I moved in March.” Engram kept the original conversation so you could check where a claim came from. The [launch essay](/blog/introducing-engram/) describes the tradeoff.

## What it does

Engram is a memory system for AI applications that preserves ground truth and tracks confidence:

- **Store first, derive later**: Raw conversations stored verbatim. LLM extraction happens in background where errors can be caught.
- **Track confidence**: Every fact carries provenance: `verbatim` (highest), `extracted` (high), `inferred` (variable).
- **Verify on retrieval**: Applications filter by confidence. High-stakes queries use only trusted facts.
- **Enable recovery**: Derived facts trace to sources. Errors can be corrected by re-deriving.

## Memory types

Six memory types, each with different confidence and decay characteristics:

- **Working**: Current conversation context, volatile and in-memory
- **Episodic**: Immutable ground truth, verbatim storage
- **Factual**: Pattern-extracted facts (emails, dates, names)
- **Semantic**: LLM-inferred knowledge with variable confidence
- **Procedural**: Behavioral patterns and preferences
- **Negation**: What is explicitly NOT true

## The philosophy

Ground truth is sacred. Every derived memory points back to source episodes. If extraction makes a mistake, re-derive from the original. Forgetting is a feature: memories decay over time, keeping the store relevant.
