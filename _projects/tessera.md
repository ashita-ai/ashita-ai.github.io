---
date: 2026-01-04T03:49:22-08:00
last_modified_at: 2026-12-18T18:55:00-08:00
title: Tessera
layout: project
logo: /assets/images/tessera.png
github: https://github.com/ashita-ai/tessera
description: Trace service calls across code, API contracts, and live traffic from one static Go binary, with local Git reviews, an embedded UI, and MCP for coding agents.
image:
  path: /assets/images/og/project-tessera.png
  width: 1200
  height: 630
  alt: "Tessera open source project"
---

Breaking changes across services fail silently when nobody knows who is actually calling what.

A service team renames a JSON response key, tightens an OpenAPI constraint, renumbers a Protobuf wire tag, or drops a handler while leaving the spec untouched. Without a map of callers and contracts, the regression lands in production at 3am. Tessera traces calls from code to contracts and coordinates breaking changes before they ship.

## Two ways to use it

Tessera ships as a single static Go binary (`CGO_ENABLED=0`) with an embedded React + D3 UI, native protocol engines, an MCP server, and an optional OpenTelemetry receiver:

- **Local / offline mode (zero setup)**: Run `tessera explore .`, `tessera preflight`, `tessera review`, `tessera repair`, `tessera watch`, or connect an AI agent via `tessera mcp --local .`. Trace any source line to its HTTP/gRPC/GraphQL handler, contract, and callers, or gate pull requests in CI with the zero-server `ashita-ai/tessera@v2` GitHub Action.
- **Shared registry mode (`tessera serve`)**: Persist service topology and contracts in SQLite or PostgreSQL, ingest live OpenTelemetry traces (`:4317` gRPC and `/v1/traces` HTTP), surface shadow APIs and SLO breaches, coordinate cross-repo breaking changes via consumer-aware atomic ChangeSets, and enforce signed Ed25519 pre-deploy gates (`tessera release gate`).

## Protocol-native engines

Rather than flattening specs into lossy JSON Schema, Tessera compares each protocol natively:

- **OpenAPI 3.0 / 3.1 & Swagger 2.0**: contravariant request tightening vs. covariant response regressions, `$ref` resolution, and `used_fields` consumer filtering
- **gRPC / Protobuf** (`bufbuild/protocompile`, no `protoc` required): wire tag renumbering/reuse, incompatible binary encodings (`int64` vs `sint64`/`fixed64`), streaming flips, and `oneof`/cardinality changes
- **GraphQL SDL** (`vektah/gqlparser/v2`): AST diffing with directional input/output nullability checks
- **Operational SLO guarantees**: latency, availability, error rate, rate limit, auth scheme, and idempotency regressions

## MCP for AI coding agents

Tessera includes **17 read-only MCP tools**: 8 local stdio tools (`tessera_preflight`, `tessera_impact`, `tessera_context`, `tessera_plan`, `tessera_review`, `tessera_repair`, `tessera_history`, `tessera_watch`) and 9 shared-registry tools over `POST /mcp` (`tessera_service_map`, `tessera_inspect_service`, `tessera_preview_operation`, `tessera_blast_radius`, `tessera_check_contract`, `tessera_drift_report`, `tessera_pending_changesets`, `tessera_get_changeset`, `tessera_release`).

## Try it

Tessera is open source under the Apache 2.0 license. Try the [interactive offline browser demos](https://ashita-ai.github.io/tessera/walkthroughs/), run `tessera demo` locally for a sample team approval flow, run `tessera explore .` on your own repo, or browse the [full documentation](https://ashita-ai.github.io/tessera).
