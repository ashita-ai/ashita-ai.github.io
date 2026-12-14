---
last_modified_at: 2026-12-13
correction: "I overstated what native PostgreSQL logical replication copies and when subscriber triggers fire. I also overlooked existing three-way merge implementations."
layout: post
title: "Branching Came Late to Data"
seo_title: "Branching Came Late to Data: Copy-on-Write Database Branches"
date: 2026-05-14
category: "properties-series"
description: "A writable database branch needs a contract for everything a storage snapshot can miss, from sequence values to triggers that send real email."
series: "the-properties-that-survive"
tags: [branching, data, reversibility]
image:
  path: /assets/images/og/blog-branching-came-late-to-data.png
  width: 1200
  height: 630
  alt: "Branching Came Late to Data"
related_guides:
  - slug: postgres
    title: "Postgres by the Numbers"
    prompt: "Model copy-on-write storage overhead for a database branch alongside Postgres MVCC and WAL behavior."
---

*I’m CTO at [Ardent](https://tryardent.com). This essay explores a design question. For current product capabilities, see Ardent’s documentation.*

On April 3, 2005, Linus Torvalds began writing a new version-control system. The free-use license for BitKeeper, the proprietary tool the Linux kernel had used since 2002, was being withdrawn, and no replacement worked at kernel scale. Four days later, Torvalds had a first working version of [Git](https://en.wikipedia.org/wiki/Git), with its own source tree committed into itself. The design goal he set was that applying a patch should take no more than three seconds, fast enough to absorb the hundreds of operations a kernel maintainer needed each day. Branching, for the same reason, had to be free. A branch in git is a label on a commit. The commit is content-addressed. The tree exists once. Creating a branch costs the bytes of a forty-character hash.

What would it take to give a migration the same cheap second try? Copy-on-write storage solves part of the problem. The harder part is deciding what the copy is allowed to do.

I argued [earlier this month](/blog/why-i-joined-ardent/) that branching is what gives AI agents a substrate to do real work on production data. This post is about the layer underneath that argument: what a branch contractually means, and why the contract is harder than the storage primitive that took thirty years to engineer.

## The asymmetry

A developer can create a Git branch for a ten-minute experiment and delete it before lunch. The new branch starts as [a pointer to a commit](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell).

A team without database branching may have to request a snapshot, restore it to a staging cluster and mask personal data before the first test.

Even moving the bytes takes time. At a sustained 200 MB/s, copying 200 GB takes about seventeen minutes before any indexing or masking. Production can change in the meantime.

## The storage primitives

The first primitive that mattered shipped before git did. In 1993, the [Write Anywhere File Layout](https://en.wikipedia.org/wiki/Write_Anywhere_File_Layout) (WAFL) at NetApp made filesystem snapshots cheap by storing data in a tree of immutable blocks and changing only the root pointer on write. A snapshot was a saved copy of the root pointer. The blocks underneath were shared. Dave Hitz, James Lau, and Michael Malcolm [described the system](https://www.cs.princeton.edu/courses/archive/fall17/cos318/readings/netapp.pdf) at USENIX Winter 1994. NetApp built an entire decade of revenue on selling appliances whose differentiator was that snapshots were free.

WAFL was proprietary and tied to NetApp hardware. The same architecture became broadly available with [ZFS](https://en.wikipedia.org/wiki/ZFS), released as part of OpenSolaris build 27 on November 16, 2005, designed by Jeff Bonwick, Bill Moore, and Matthew Ahrens. ZFS shipped snapshots and writable clones as first-class operations. The clones were copy-on-write at the block layer: the clone shared blocks with the parent until either side wrote, at which point only the changed blocks diverged. A multi-terabyte clone cost the time to update a few pointers.

[Heroku Postgres](https://blog.heroku.com/announcing_follow) offered managed database copies in 2012. By 2017, [Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Clone.html) let a source and a writable clone share storage pages until a write made them diverge. You could start a test without first copying every page of a multi-terabyte database.

[Neon](https://neon.com/branching) also shares storage between a branch and its parent. Both services can make the initial fork cheap for databases they already host. What if the source lives elsewhere?

## The change primitive

A snapshot captures one moment. If the source keeps taking writes, the snapshot ages. One option is to feed changes into a mirror and take each fresh branch from there.

PostgreSQL's [logical decoding](https://www.postgresql.org/docs/release/9.4.0/) shipped in 9.4 on December 18, 2014. For the first time, the WAL could be streamed out of a Postgres instance in a customizable format, row by row, without the receiver having to be another Postgres of the same major version. Logical decoding was the substrate. Built-in publish/subscribe [logical replication](https://www.postgresql.org/docs/release/10.0/) arrived in PostgreSQL 10 on October 5, 2017. Debezium, pgstream, and the change-data-capture ecosystem grew up around logical decoding to give the same capability to teams whose source databases were managed services that did not let them install replication subscriptions.

One possible design combines the two. Stream changes into a parent mirror, measure how far it lags production, then fork a writable child from a known position. The child shares unchanged pages. It still needs compute, storage for its writes and a decision about when to discard it.

## The honesty cost

Cheap branches make the storage problem solvable. They do not make the *contract* problem solvable, and the contract is what determines whether a branch is useful or a footgun.

A database is a heterogeneous collection of tables, indexes, views, triggers, functions, sequences, extensions, grants and jobs. A physical copy and a logical subscriber give you different answers about which of those come along for the ride.

Take a trigger that sends a welcome email. PostgreSQL’s [logical replication worker](https://www.postgresql.org/docs/current/logical-replication-architecture.html) runs with `session_replication_role` set to `replica`. Ordinary triggers stay quiet during apply. A row trigger explicitly enabled for replicas or always enabled can fire. An ordinary application insert on the writable child can fire the default trigger too. Which mail server is it pointing at?

[Native logical replication](https://www.postgresql.org/docs/current/logical-replication-restrictions.html) also leaves schema changes to you. Copying the IDs in a table doesn’t keep its sequence counter current. Before the child takes writes, check the next value against the rows you just copied.

That’s the [parity contract](/blog/contracts-as-infrastructure/) I want to read. How fresh is the copy? Which extensions are available? Can scheduled jobs run? Can the branch reach a payment provider? A row count won’t answer any of those questions.

On Aurora or Neon the provider controls the storage. A team building a mirror elsewhere has to document how each object crosses the boundary. I’d start with a test that inserts one user and verifies both the resulting rows and where the welcome email went.

## What this unlocks

When a branch is genuinely cheap and the contract is genuinely written down, several things change.

Pre-migration verification stops being a project. A migration that an engineer is nervous about gets run against a branch first. If it succeeds against production-shaped data, that is a better signal than success against an empty test fixture. If it fails, it fails against a copy that nobody depends on.

A CI run against a realistic copy can expose an unexpected distribution of values or a constraint violation that seed rows missed. A snapshot alone won’t reproduce the lock contention of a busy afternoon. For that you need concurrent writers.

A coding agent can run a destructive query on a branch and inspect the result. For that to be safe, the agent’s credentials have to stop at the branch and the branch’s external effects have to be contained.

That’s the part of [reversibility](/blog/what-becomes-infrastructure/) I’d expect a platform to document. What exactly disappears when I discard the branch?

## The defaults a branch inherits

**Default safety.** A branch that is by default a full clone of production is the most useful version and the most dangerous version. The most-useful argument is that branches are for testing the change you would otherwise have made against prod, and a branch that strips the data shape of production is not testing the same thing. The most-dangerous argument is that production data inside a non-production environment is a perimeter problem regardless of intent. Anonymization-by-default has its own corner cases: timestamps that are themselves sensitive, foreign keys whose values reveal identity, free-text columns that contain PII without a schema declaring them PII. My answer is that the customer owns the data classification, not the branching layer. Defaults stay production-faithful; masking is a deliberate action the customer takes, not a hidden behavior the platform applies. The perimeter argument is upstream of that. It is not a question a branching primitive should be trying to answer.

**Promote vs. merge.** [Dolt already merges SQL tables](https://docs.dolthub.com/concepts/dolt/git/conflicts) using a common ancestor. [lakeFS](https://docs.lakefs.io/concepts/internals/) branches and merges objects in a data lake. My question is narrower. What should happen if the rows combine cleanly but a number you used to make a decision has changed?

I prefer *promote* for that case. Treat the branch as a plan against current production. Show the operator which assumptions still hold and which need a new decision. Check again at commit, since production can change while the operator reads the plan.

That buys a chance to catch a stale assumption and costs another validation pass. If two branches are ready, promoting the first can invalidate the second. I’d pay that cost for a migration whose safety depends on the current contents of a table.

**Whether the primitive belongs in the provider or in a layer.** Should a team move its database to get native branching? Is a mirror on another service worth the lag, operational cost and second copy of sensitive data? The answer depends on how much of production the test needs.

---

In Git, a branch name tells me where to look in the history. A database branch name leaves me with more questions.

At what point did the mirror stop applying changes? Which jobs are running? If I insert a row now, who gets the email?

I want those answers before I run the migration.
