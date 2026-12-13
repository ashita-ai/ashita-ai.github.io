---
title: "Database Branching & Data Infrastructure"
order: 1
description: "Copy-on-write database branching, promotion triage, data contracts, and the structural properties that survive production."
sections:
  - title: "Why branching came late to data"
    intro: "Copy-on-write storage made database forks cheap, but promoting work back to production is still a harder problem than merging source files."
    posts:
      - /blog/branching-came-late-to-data/
      - /blog/the-week-long-transaction/
      - /blog/the-false-conflict/
      - /blog/promote-the-work-not-the-bytes/
  - title: "Contracts, provenance, and durability"
    intro: "The architectural choices that determine whether a data platform stays operable three years after launch."
    posts:
      - /blog/the-data-platform-decisions-that-haunt-you/
      - /blog/introducing-tessera/
      - /blog/contracts-as-infrastructure/
      - /blog/the-metadata-control-plane/
      - /blog/ground-truth-as-foundation/
      - /blog/reversibility-as-default/
guides:
  - slug: postgres
    note: "8 KiB storage pages, MVCC wraparound, WAL recovery, and copy-on-write branch math."
  - slug: data
    note: "S3 request pricing, small-file compaction break-evens, Parquet column pruning, and skewed distributed joins."
  - slug: consensus
    note: "Quorums, Raft elections, clock skew, fencing tokens, and the latency cost of agreeing across replicas."
projects:
  - tessera
---

Code has had cheap branches since 2005, while databases spent two decades stuck on stale staging environments and synthetic seed files that lied about production. Copy-on-write storage finally removed the cost of creating a branch, which exposed the harder half of the problem: deciding what should actually come back when a branch has lived for weeks while production kept moving.

These essays trace that problem from storage mechanics up through team workflows. Start with the four pieces on database branching and promotion semantics, then move to the platform properties that hold up over time: explicit contracts, provenance, metadata control planes, and reversibility as a default rather than an afterthought.
