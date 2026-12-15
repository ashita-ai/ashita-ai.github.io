---
date: 2026-01-04T03:49:22-08:00
last_modified_at: 2026-12-13T09:55:08-08:00
title: Tessera
layout: project
logo: /assets/images/tessera.png
github: https://github.com/ashita-ai/tessera
description: Service topology mapping and protocol-native contract coordination in a single static Go binary, with OTLP auto-discovery and an embedded MCP server.
image:
  path: /assets/images/og/project-tessera.png
  width: 1200
  height: 630
  alt: "Tessera open source project"
---

Breaking changes across services fail silently when nobody knows who is actually calling what.

A service team tightens a request field, renumbers a Protobuf wire tag, or drops a response property. Three downstream teams depend on it, and one of them is not even listed in a spreadsheet. Without live topology and explicit coordination, the break lands in production at 3am. Tessera maps your live service graph and coordinates breaking changes before they ship.

## What it does

Tessera v2 ships as a single static Go binary (`CGO_ENABLED=0`, ~24 MB) with zero runtime dependencies, an embedded React + D3 topology UI, and SQLite or PostgreSQL storage:

- **Three-layer auto-discovery**: ingests live OpenTelemetry traces over OTLP/gRPC (`:4317`) and OTLP/HTTP (`/v1/traces`), scans Git repositories and local directories (`tessera.yaml`, Docker Compose, Kubernetes manifests, OpenAPI, `.proto`, `.graphql`, `CODEOWNERS`), and reconciles published contracts against live traffic
- **Drift and shadow API detection**: surfaces undocumented `shadow_operation` traffic, zero-traffic `zombie_operation` endpoints, `undeclared_consumer` callers, `stale_dependency` edges, and live `slo_breach` alerts
- **Protocol-native contract engines**: diffs **OpenAPI 3.0/3.1** (contravariant request tightening vs. covariant response regressions), **gRPC/Protobuf** via `protocompile` (wire tag reuse/renumbering and binary incompatibilities, no `protoc` required), **GraphQL SDL** via `gqlparser/v2`, and **operational SLO guarantees** without lossy JSON Schema flattening
- **Consumer-aware atomic ChangeSets**: groups all modified interfaces for a PR into one atomic ChangeSet, filters out false-positive blocks using consumer `used_fields`, tracks per-consumer acknowledgments (`approved`, `migrating`, `blocked`), auto-publishes atomically once blocking consumers sign off, and sends HMAC-SHA256 webhooks and Slack Block Kit notifications

## CLI and MCP for AI agents

Tessera includes a standalone CLI (`serve`, `diff`, `check`, `publish`, `map`, `mcp`) for offline diffs and CI/PR blast-radius gates, plus an embedded **MCP server** over both `stdio` and HTTP (`POST /mcp`).

AI coding agents (Claude Code, Cursor, Antigravity) can query live topology (`tessera_service_map`), trace direct and transitive downstream impact (`tessera_blast_radius`), dry-run proposed OpenAPI, `.proto`, or GraphQL edits before touching code (`tessera_check_contract`), inspect live drift (`tessera_drift_report`), and check open breaking-change proposals (`tessera_pending_changesets`).

## Status

Tessera v2 is open source under the Apache 2.0 license. Try it locally in 60 seconds with an in-memory SQLite database and seeded microservice topology (`tessera serve --db sqlite://:memory: --seed-demo`), deploy via Docker with PostgreSQL, or browse the [full documentation](https://ashita-ai.github.io/tessera).
