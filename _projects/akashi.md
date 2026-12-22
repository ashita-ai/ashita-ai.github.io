---
date: 2026-03-08T17:49:00-07:00
last_modified_at: 2026-12-22T14:50:00-08:00
title: Akashi
layout: project
logo: /assets/images/akashi.png
github: https://github.com/ashita-ai/akashi
description: "A decision log for AI agents. Look up earlier choices, record their rationale and review possible conflicts."
image:
  path: /assets/images/og/project-akashi.png
  width: 1200
  height: 630
  alt: "Akashi project"
---

Multi-agent systems have a coordination problem.

Agents contradict each other. They re-litigate decisions that were already made. They have no shared memory of what was settled and why. The result is drift: two agents, running independently, converging on incompatible conclusions with no record of how either got there. Akashi gives the team a record to consult when that happens.

## What it does

Agents check in before deciding and record their reasoning after. Over time, that builds a tamper-evident, searchable record every agent in the system can learn from.

- **Check before deciding**: query by topic, declared setting, ticket ID, or file path for precedents, open conflicts, and prior review rulings before committing to an approach
- **Trace after deciding**: record what you chose, why, what alternatives were rejected, supporting evidence, structured settings (`bindings`), and citations (`precedent_ref`) to earlier choices that influenced the decision
- **Conflict detection and review**: catch contradictory declared settings and semantic disagreements, pick a winner, replace both sides with a synthesis decision, or dismiss false alarms with reversible review batches
- **Integrity guarantees**: SHA-256 content hashes and Merkle proofs help detect tampering with recorded decisions
- **Assessment loop**: record whether past decisions proved correct, partially correct, or incorrect, feeding direct outcome feedback back into search ranking and citation advice

## The conflict detection pipeline

Akashi compares decisions using explicit declared settings (`bindings`), prose-inferred settings, bounded numeric range and scope checks, and (when running with services) semantic vector search, a DeBERTa NLI pre-filter, and optional LLM validation. An alert asks for investigation, and `scoring_warning` flags incomplete scoring rather than treating an empty queue as proof of agreement. [The original detector](/blog/the-detector-that-said-yes/) shows why I wouldn’t give it veto power.

Reviewers can inspect candidate pairs with cascade previews, reconcile both sides with a new decision, dismiss false positives, or undo a review batch if circumstances change. See the [conflict detection guide](https://github.com/ashita-ai/akashi/blob/main/docs/conflicts.md) and [detector internals](https://github.com/ashita-ai/akashi/blob/main/docs/conflict-detection.md) for how the pipeline is evaluated.

## Two ways to run it

Both setups expose the same nine MCP tools (`akashi_check`, `akashi_trace`, `akashi_assess`, `akashi_pending_assessments`, `akashi_query`, `akashi_conflicts`, `akashi_resolve`, `akashi_reconcile`, and `akashi_stats`):

- **Self-contained (`akashi-local`)**: single Go binary backed by SQLite (`~/.akashi/local.db`) speaking MCP over stdio. Configure with `akashi-local init` and verify with `akashi-local doctor`. Supports full-text search and declared-setting conflict checks with no Docker, database server, or API keys.
- **With services (`akashi`)**: shared HTTP API, Streamable HTTP MCP endpoint (`/mcp`), and React audit dashboard backed by PostgreSQL 18+ (pgvector and TimescaleDB). Runs with PostgreSQL alone for text search and declared-setting checks, or with optional Qdrant, Ollama/OpenAI embeddings, and the DeBERTa NLI sidecar via `docker-compose.complete.yml` for semantic search and similarity-based conflict validation.

## The architecture

Written in Go with no web framework. Multi-tenant by default, with every query scoped to an org. Bi-temporal storage (`valid_from`/`valid_to` plus `transaction_time`) supports point-in-time queries and full revision chains. Includes native SDKs for Go, Python, and TypeScript, companion adapters for LangChain, CrewAI, and the Vercel AI SDK, and IDE hooks for Claude Code and Cursor.

## Status

Akashi is source-available under the [MIT + NO CLAUDE License (MITNC-1.0)](https://github.com/ashita-ai/akashi/blob/main/LICENSE). Try the [interactive browser demos](https://akashi.ai/), browse the [full documentation](https://akashi.ai/docs/), or connect `akashi-local` directly from your editor.
