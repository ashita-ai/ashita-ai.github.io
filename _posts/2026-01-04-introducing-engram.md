---
sitemap: false
layout: post
previous_date: 2025-12-02
last_modified_at: 2026-12-13
correction: "I generalized benchmark scores to all memory systems. The revised passage explains which stages the study tested and what keeping the original can establish."
title: "Building a Memory System That Does Not Lie to You"
seo_title: "Building a Memory System That Does Not Lie to You: AI Memory"
date: 2026-01-04
category: "data-infrastructure"
description: "An AI memory can turn a tentative plan into an accomplished fact. Engram keeps the original conversation so you can check the summary."
tags: [agents, data, open-source]
image:
  path: /assets/images/og/blog-introducing-engram.png
  width: 1200
  height: 630
  alt: "Building a Memory System That Does Not Lie to You"
related_guides:
  - slug: information
    title: "Information by the Numbers"
    prompt: "Pass a message through noisy hops and test how the data-processing inequality bounds information loss."
---

*December 2026 update. I archived [the Engram repository](https://github.com/ashita-ai/engram). This article describes the original release.*

Suppose I say “I might move in March.” A memory system extracts “Evan is moving in March.” In April, a second summary says I moved. Where would I look for the mistake?

## Three chances to get it wrong

[HaluMem](https://arxiv.org/abs/2511.03506) evaluates extraction, updates and question answering separately. A memory system can make a mistake at the first step, carry it through the second and retrieve the wrong answer perfectly at the third. Its final score alone won’t tell you where to intervene.

## Ground truth preservation

Engram stores the original conversation and links extracted facts and summaries to it. I can check the word “might” and rerun the extraction. The transcript tells me what I said. It can’t establish whether I actually moved.

Saving raw messages also means keeping private details that a summary could omit. I’d set a retention period, restrict access and make sure a deletion reaches derived records before adopting that design.

## Confidence as a first-class concept

Not all memories are equally reliable.

A direct quote from a user is more trustworthy than an LLM's interpretation of that quote. A pattern-matched email address is more trustworthy than an inferred preference. Track this explicitly:

| Source | Confidence | Method |
|--------|------------|--------|
| Verbatim | Highest | Direct storage, immutable |
| Extracted | High | Pattern matching, deterministic |
| Inferred | Variable | LLM-derived |

Applications can then filter by confidence. A high-stakes query uses only verified facts. An exploratory query includes inferences. The system exposes uncertainty rather than hiding it behind a friendly interface that says it remembers everything perfectly.

## Memory as layout, not storage

Sebastian Lund [makes a compelling argument](https://fastpaca.com/blog/failure-case-memory-layout/) that context management is a design problem, not a capacity problem. The question is not how much can you store but what happens when something has to go.

Different types of information have different failure modes. Losing a user's stated preference is annoying. Losing the context that prevents a dangerous recommendation is catastrophic. A flat buffer where everything competes equally cannot express these distinctions.

Engram separates memory into regions with different decay rates and confidence properties: working (volatile, current conversation), episodic (immutable raw interactions), factual (deterministically extracted entities), semantic (LLM-inferred knowledge), procedural (behavioral patterns), and negation (what is explicitly NOT true). Most memory systems only store positive knowledge — they have no way to represent that a user does NOT use MongoDB, so they keep suggesting it. Negation as a first-class memory type solves that.

## Deferred processing

The expensive work happens in the background.

The critical path stores the episode and runs deterministic extraction (pattern matching for emails, dates, and so on) with no LLM calls. This keeps it fast and reliable.

Semantic inference runs as a background job. This has two benefits: it does not slow down the application, and errors can be caught before they propagate. A batch consolidation job compares new inferences against existing knowledge and flags contradictions.

## What comes next

The design is preserved in the archived repository.

The stack includes [Pydantic AI](https://ai.pydantic.dev/) for structured LLM interactions, [Qdrant](https://qdrant.tech/) for vector storage, and either [DBOS](https://www.dbos.dev/) or [Temporal](https://temporal.io/) for durable execution of background jobs.

I built it because I wanted to check a remembered fact against the conversation that produced it. When the system gets a move wrong, I want to see the word “might.”

## How confident should a memory have to be?

The optimal confidence thresholds for filtering queries. Too strict and the system is useless for exploratory questions. Too lenient and it returns inferences it should not trust. I do not have a principled way to set the boundary.

Whether negation memories are sufficient or whether the system needs an explicit "uncertain" state distinct from absence. A user who never mentioned MongoDB is different from a user who said "I don't use MongoDB." The first is silence; the second is a fact. Treating them the same loses information.

---

*This is the first in a series of posts about the tools I am building at Ashita AI.*
