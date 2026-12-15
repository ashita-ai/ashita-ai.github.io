---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I understated what schema registries check. The original Tessera names for backward and forward also run opposite to Confluent’s reader conventions."
previous_date: 2025-12-05
title: "Data Contracts for the Age of Agentic Engineering"
date: 2026-01-07
category: "data-infrastructure"
description: "A schema change can pass compatibility checks and still break a report. Tessera connects producers with the people who depend on their data."
tags: [agents, data, architecture, open-source]
image:
  path: /assets/images/og/blog-introducing-tessera.png
  width: 1200
  height: 630
  alt: "Data Contracts for the Age of Agentic Engineering"
---

*December 2026 update. This is the original warehouse design. [Tessera v2](/projects/tessera/) is a Go service for mapping live dependencies and coordinating API contracts.*

I have been thinking about what happens when AI agents write data engineering code.

The short answer: things break faster.

## The coordination gap

Data teams have always struggled with schema changes. Someone upstream drops a column. Three teams downstream depend on it. Nobody knew. Pipelines fail at 3am. Incident review reveals the same root cause: we did not know who was using our data.

An agent can propose several schema changes while the analyst who owns the downstream report is in a meeting.

[Confluent Schema Registry](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html) can reject incompatible changes under a configured policy. But a producer can change the meaning of `revenue` from gross to net without changing its type. Who needs to sign off on that?

## Contracts as dependencies

The insight is that schema relationships are dependency relationships. If your pipeline reads `warehouse.analytics.dim_customers`, you depend on that table's schema the same way you depend on a library version.

Tessera makes these dependencies explicit. Consumers register what they use. Producers see who depends on them. When a breaking change is proposed, affected consumers are notified and must acknowledge before the change can proceed.

| Step | Actor | Action |
|------|-------|--------|
| 1 | Producer | Proposes changing `user_id` from integer to string |
| 2 | Tessera | Identifies 3 dependent teams, notifies them |
| 3 | Consumers | Update pipelines, acknowledge the change |
| 4 | Producer | Ships safely |

No surprises. No 3am pages.

## Breaking change detection

The original Tessera design used these names. I spell out who reads what because the same labels mean different things in different tools.

| Mode | Breaking if... |
|------|----------------|
| backward | Consumers of old schema cannot read new data |
| forward | A reader using the new schema cannot read old data |
| full | Either of those checks fails |
| none | Just notify, do not block |

If a dashboard still expects a column I want to drop, I care whether its old reader can handle my new rows. That’s the first row here. Confluent calls that direction `FORWARD`. Its `BACKWARD` asks whether new readers can read old data. The answer for any particular field depends on the schema format and defaults.

The diffing works across schema formats. JSON Schema, Avro, OpenAPI, GraphQL. Import your existing schemas or define new ones.

## The agent future

This is where it gets interesting.

An agent can generate a dbt model, refactor it and open a pull request before anyone downstream sees the change.

I want the review to include the team that uses `revenue` to close the books. That requires knowing who consumes the field, even when the schema diff is empty.

Automatic checks can flag a dropped column. A change in meaning still needs someone to describe it.

Here is the workflow I wanted an agent to follow, in pseudocode. The [Python SDK](https://pypi.org/project/tessera-sdk/) belongs to this generation of the project.

```python
from tessera_sdk import TesseraClient

client = TesseraClient()

# Check impact before making changes
impact = client.assets.check_impact(
    asset_id=asset.id,
    proposed_schema=new_schema
)

if not impact.safe_to_publish:
    print(f"Breaking changes: {impact.breaking_changes}")
    # Notify affected consumers, wait for acknowledgment
```

An agent that proposes schema changes can check impact first. An orchestration layer can gate deployments on consumer acknowledgment. The coordination happens programmatically, at agent speed.

## What comes next

The original workflow covered publishing contracts, registering consumers, detecting breaking changes and coordinating proposals.

My goal was to have agents register the dependencies they created and check them before deployment.

[Tessera’s current design](/projects/tessera/) takes that coordination problem to API contracts.

## When does a contract pay for itself?

Whether data contracts slow teams down more than they save, especially at small scale. The coordination overhead is real. For a five-person team with three data sources, Tessera might be overhead. For a fifty-person team with fifty sources, the overhead pays for itself. The breakeven point is not clear, and it likely depends on how frequently schemas change and how costly downstream breakage is.

---

*This is part of a series on the tools I am building at Ashita AI. Previously: [Engram](/blog/introducing-engram/), memory that does not lie.*
