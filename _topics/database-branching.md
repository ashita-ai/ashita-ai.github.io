---
date: 2026-12-13T05:26:37-08:00
last_modified_at: 2026-12-13T18:00:36-08:00
title: "Database Branching & Data Infrastructure"
order: 1
description: "A database branch is easy to create. When the live data changes, which work can you safely bring back?"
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
      - /blog/the-implicit-operator/
      - /blog/the-data-platform-decisions-that-haunt-you/
      - /blog/introducing-tessera/
      - /blog/contracts-as-infrastructure/
      - /blog/the-metadata-control-plane/
      - /blog/ground-truth-as-foundation/
      - /blog/reversibility-as-default/
guides:
  - slug: postgres
    note: "8 KiB storage pages, MVCC wraparound, WAL recovery, and copy-on-write branch math."
  - slug: queues
    anchor: try-overload
    note: "After The Implicit Operator, count how many retries reach the database when three layers each try again."
  - slug: data
    note: "S3 request pricing, small-file compaction break-evens, Parquet column pruning, and skewed distributed joins."
  - slug: consensus
    note: "Quorums, Raft elections, clock skew, fencing tokens, and the latency cost of agreeing across replicas."
projects:
  - tessera
---

A customer gets a refund while an agent is rehearsing a cleanup. The rehearsal still passes. Should the original instructions run on the new data? Start with the storage mechanics, then follow the same problem into review and deployment.

The Tessera launch essay covers the original warehouse contracts. The [project page](/projects/tessera/) explains what changed in the Go rewrite.
