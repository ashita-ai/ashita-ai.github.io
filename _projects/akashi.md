---
date: 2026-03-08T17:49:00-07:00
last_modified_at: 2026-12-13T18:00:36-08:00
title: Akashi
layout: project
logo: /assets/images/akashi.png
github: https://github.com/ashita-ai/akashi
description: "A decision log for AI agents. Look up earlier choices, record their rationale and review possible conflicts."
image:
  path: /assets/images/og/project-akashi.png
  width: 1200
  height: 630
  alt: "Akashi open source project"
---

Multi-agent systems have a coordination problem.

Agents contradict each other. They re-litigate decisions that were already made. They have no shared memory of what was settled and why. The result is drift: two agents, running independently, converging on incompatible conclusions with no record of how either got there. Akashi gives the team a record to consult when that happens.

## What it does

Agents check in before deciding and record their reasoning after. Over time, that builds a tamper-evident, semantically searchable record every agent in the system can learn from.

- **Check before deciding**: query for precedents, known conflicts, and prior reasoning before committing to an approach
- **Trace after deciding**: record what you chose, why, what alternatives you considered, and how confident you are
- **Conflict detection**: review candidate disagreements and distinguish a contradiction from a later decision replacing an earlier one
- **Integrity guarantees**: SHA-256 content hashes and Merkle proofs help detect changes to recorded decisions
- **Assessment loop**: agents mark past decisions correct or incorrect, closing the feedback loop

## The conflict detection pipeline

Akashi can compare decisions using semantic search, explicit parameter bindings and model judgments. An alert asks for investigation. [The original detector](/blog/the-detector-that-said-yes/) shows why I wouldn’t give it veto power.

[Recent changes](https://github.com/ashita-ai/akashi/pull/776) add a check for recent decisions while the search index catches up. The interface distinguishes extracted bindings from declared ones and lets a reviewer reconcile a conflict, explain a false positive or confirm that a later decision superseded an earlier one.

## Three ways to run it

- **Local-lite**: SQLite-backed, starts in under three seconds, no infrastructure required
- **Complete local stack**: Docker Compose with TimescaleDB, Qdrant, and Ollama
- **Self-hosted**: bring your own PostgreSQL and Qdrant

## The architecture

Written in Go with no web framework. Multi-tenant by default, with every query scoped to an org. Bi-temporal storage so you can query decisions as they existed at any point in time. SDKs for Go, Python, and TypeScript. Native MCP server so any agent using Claude, Cursor, or Windsurf can integrate without extra tooling.

## Status

Akashi is in active development. Run it locally with Docker Compose, or connect via the MCP server directly from your editor.
