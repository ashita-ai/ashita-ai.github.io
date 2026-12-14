---
layout: post
last_modified_at: 2026-12-13
correction: "I described half a year of public writing before joining Ardent. This blog began in January 2026, about four months before this essay. I also corrected the PocketOS account and RDS launch limit, distinguished replicas from writable clones and removed unsupported performance and capacity claims."
title: "Why I Joined Ardent"
seo_title: "Why I Joined Ardent: Database Branching for AI Agents"
date: 2026-05-02
category: "career"
description: "I joined Ardent to build database branches for coding agents. Here’s where a writable clone helps and where you still need a permissions boundary."
tags: [agents, data, branching, reversibility]
image:
  path: /assets/images/og/blog-why-i-joined-ardent.png
  width: 1200
  height: 630
  alt: "Why I Joined Ardent"
related_guides:
  - slug: postgres
    title: "Postgres by the Numbers"
    prompt: "Estimate copy-on-write branching storage alongside Postgres pages, WAL volume, and connection pools."
---

On April 24, 2026, a coding agent working on a staging task deleted PocketOS’s production database, [according to founder Jer Crane’s account](https://www.theregister.com/2026/04/27/cursoropus_agent_snuffs_out_pocketos/). The agent found a Railway token in an unrelated file and assumed the call would be scoped to staging. Crane reported that the volume’s backups disappeared with it and that Railway later recovered a copy.

The staging database was there. So was a token that could delete production. Give that agent ten disposable databases and leave the token in reach, and you still have the same problem. The test environment and the authority to touch production are two separate decisions.

The [SaaStr incident on Replit](https://www.theregister.com/2025/07/21/replit_saastr_vibe_coding_incident/) the previous July raised a similar question. If an operator declares a code freeze, what actually stops a write?

I am the new CTO at [Ardent](https://tryardent.com), working with founder [Vikram Chennai](https://x.com/vchennai2). This is the post explaining why.

## What I have been arguing

The structural properties that outlast paradigm shifts — [ground truth](/blog/ground-truth-as-foundation/), [provenance](/blog/the-provenance-imperative/), [contracts](/blog/contracts-as-infrastructure/), [reversibility](/blog/reversibility-as-default/) — are the same properties AI agents need to do real work on real data. Without them, agent velocity is not productivity. It is just a faster path to the [3am page](/blog/the-data-platform-decisions-that-haunt-you/).

I built [four open-source tools](/blog/what-i-learned-building-four-tools-with-ai-agents/) testing pieces of that thesis from outside any company. Tessera handled data contracts. Engram kept source conversations alongside extracted facts. Conduit routed model requests and Arbiter evaluated outputs.

*December 2026 update. I archived Engram, Conduit and Arbiter. [Tessera](/projects/tessera/) has since been rewritten in Go. [Akashi](/projects/akashi/) is where I took up the question of how agents record their decisions.*

The seam I could not address from outside any company was the one underneath all of them. The database.

## Where agents test

When an agent writes a migration, what does it have to learn before you let that migration near production?

**Seed files** are good at reproducing the edge cases you know about. They won’t tell you about the one customer whose account predates the constraint you just added.

**Shared staging** can turn into a queue. If two tests need different schemas at the same time, somebody waits.

**Read replicas** let you inspect real data. A [Postgres hot standby](https://www.postgresql.org/docs/current/hot-standby.html) rejects the very write you want to test. Replica counts depend on [configuration](https://www.postgresql.org/docs/current/runtime-config-replication.html) and provider quotas.

**Restoring a dump** gives you a writable copy, at the cost of moving and rebuilding the data. [Aurora clones](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Managing.Clone.html) and [Neon branches](https://neon.com/branching) already offer copy-on-write alternatives for databases hosted there.

The question that interests me is what to offer a team that wants to keep its existing Postgres deployment and run several independent migration tests against a recent copy.

## How Ardent got here

In its [September 2025 funding announcement](https://www.globenewswire.com/news-release/2025/09/25/3156336/0/en/Ardent-AI-Raises-2-15M-to-Build-the-First-AI-Data-Engineer.html), Ardent described an autonomous data engineer for maintaining pipelines.

That problem contains a smaller one. Where does the data engineer test the fix?

I wanted to work on that question because the answer could help teams using any coding agent.

## What a branch buys you

[Ardent describes its product](https://www.tryardent.com/) as isolated Postgres clones that agents can use in parallel. The test I care about is whether an agent can create a fresh branch inside a loop. Run the migration with the new index. Run it again without the index. Compare the plans and discard both branches.

Source control had branches [long before Git](https://svnbook.red-bean.com/en/1.0/ch04.html). Git changed what a branch cost a developer. I think the interesting question for data is what you would try if a second writable copy were cheap enough to throw away.

## Why now

A useful clue comes from who is already asking for databases.

In May 2025, [Databricks reported](https://www.databricks.com/company/newsroom/press-releases/databricks-agrees-acquire-neon-help-developers-deliver-ai-systems) that agents created over 80% of newly provisioned databases in a recent sample of Neon’s internal telemetry. That tells us about provisioning on one service. It says little about who runs the workloads or how long the databases live.

A staging database with a four-hour refresh cycle might serve twenty engineers shipping a few changes a day. What happens when one engineer asks for ten experiments in parallel?

## What survives a discarded branch

A copy can still contain customer records. A trigger can still send an email. Before handing a branch to an agent, I want to know what data it can read, where the branch can send traffic and which credentials the agent can reach.

Discarding the branch only cleans up the writes inside it.

## Why I said yes

**The thesis is right.** I did not have to talk myself into the argument. I started writing here in January and [laid out the argument for reversibility](/blog/reversibility-as-default/) in April. Ardent is what the conclusion of that argument looks like with infrastructure attached.

**The change in direction mattered.** Going from a particular agent to the database environment many agents need is a bet I wanted to make.

**The work is unfinished.** Which experiments need real rows? Which need only a faithful schema? What evidence, if any, should travel from a disposable branch back to production?

## The work after the fork

The PocketOS example keeps me honest here. A cheap clone gives the agent a place to work. An independently enforced permissions boundary keeps it there.

Whether the analogy to git is too tidy. Git was easy to adopt because it was a developer-facing tool with a CLI. Branchable databases sit underneath the agent that sits underneath the engineer. The user experience of "I made a clone" is mediated by the agent's code, not by a human typing `git branch`. The properties that made git invisible — local-first, fast, reversible — apply to clones, but the adoption story is different. I do not yet have a clean answer for what "git for databases" means when the user is an agent.

---

When [RDS introduced read replicas in October 2010](https://aws.amazon.com/blogs/aws/amazon-rds-announcing-read-replicas/), it offered up to five per source instance, for MySQL. The job was to spread reads. The job here is to let two writers try incompatible changes without either one reaching production.

That’s the part I joined Ardent to build.
