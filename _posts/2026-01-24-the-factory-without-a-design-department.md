---
layout: post
last_modified_at: 2026-12-13
correction_summary: "I reversed the finding in Cursor’s experiment. Separating planning from execution improved coordination."
correction: "I reversed what worked in Cursor’s experiments. Clear planning and execution roles improved coordination. I also overlooked existing specification tools and removed an unsupported adoption estimate."
title: "The Factory Without a Design Department"
seo_title: "The Factory Without a Design Department: AI Agent Specs"
date: 2026-01-24
category: "architecture"
description: "Cursor improved coordination by dividing up the work. Before you add another agent, can anyone tell it what counts as finished?"
tags: [agents, architecture, comprehension]
image:
  path: /assets/images/og/blog-the-factory-without-a-design-department.png
  width: 1200
  height: 630
  alt: "The Factory Without a Design Department"
---

<img src="/assets/images/the_blueprint.jpg" alt="The Blueprint Spec-Press vs the Orchestration Engine" style="width: 120%; max-width: none; margin-left: -10%; height: auto; margin-bottom: 2rem;">

[Cursor tried](https://cursor.com/blog/scaling-agents) giving coding agents equal responsibility for a shared task list. With file locks, twenty agents did about as much work as two or three. Optimistic concurrency helped with locks but left agents reluctant to take on hard tasks.

Cursor gave planners the job of finding work and workers the job of doing it. A judge decided whether another cycle was needed. That structure let hundreds of workers run concurrently.

Compare that with [Geoffrey Huntley’s Ralph technique](https://ghuntley.com/ralph/). A shell loop hands work to an agent one iteration at a time. I can’t compare throughput across those projects. I can ask the same question about both. Who decides what the next job is?

## The missing department

Watch what happens when a team breaks “support refunds” into a dozen tickets. One agent builds the endpoint. Another updates the ledger. A third adds a button.

Which ticket decides whether a retry issues a second refund?

A planner can assign all twelve tickets without anyone making that decision.

[Huntley's pattern](https://github.com/ghuntley/how-to-ralph-wiggum) makes this explicit. His workflow has three phases: requirements (`specs/*.md`), planning (`IMPLEMENTATION_PLAN.md`), and building (the loop). The blueprints are where the work happens. "LLMs are mirrors of operator skill," [he writes](https://ghuntley.com/ralph/). The results come from investing in specifications, not from sophisticated orchestration.

## The blueprint printing press

[Scott Logic observed](https://blog.scottlogic.com/2025/12/15/the-specification-renaissance-skills-and-mindset-for-spec-driven-development.html) that AI coding assistants have exposed an uncomfortable truth: "many people struggle to articulate what they actually want to build." We spent decades optimizing for implementation speed while specification skills atrophied. Now implementation is cheap, and specification is the constraint.

There are already tools for this.

[Kiro](https://kiro.dev/blog/from-chat-to-specs-deep-dive/) walks from requirements through design to tasks. [GitHub Spec Kit](https://github.com/github/spec-kit) includes a clarification step for underspecified requirements.

Here’s how I’d judge them. Before the first ticket gets assigned, does anyone have to answer the refund question?

The [Agentic Handbook](https://www.nibzard.com/agentic-handbook) documents why agents fail: scope creep, ambiguity, missing deterministic checks. These are blueprint failures, not factory failures. The handbook's solution is better human discipline. But discipline does not scale. Tooling does.

## Why this is hard to build

Blueprints are harder than factories because specs require understanding intent, not just code. The codebase contains what was built. It does not contain why, or what was considered and rejected, or what "good" means in this context.

There is also an infinite regress problem. To build a blueprint-writing agent, you need a blueprint for the blueprint-writer. Turtles all the way down.

But maybe it bottoms out. The AI does not write the blueprint. It interrogates until the human has drawn a good one.

**The Socratic design department:**

1. Human provides raw intent: "I want users to track usage metrics"
2. AI decomposes: "What counts as a metric? What's the retention policy? Who can see what?"
3. AI applies the scope test: "Can you describe this in one sentence without 'and'?"
4. AI challenges edge cases: "What happens when the service is down? What's explicitly out of scope?"
5. AI validates: "Here's what I understood. Here are the ambiguities I still see."

This is not the AI drawing blueprints. It is the AI refusing to let vague blueprints reach the factory floor.

## The constraint moved upstream

Steve Yegge's [Gas Town](https://maggieappleton.com/gastown) orchestrates dozens of agents simultaneously. His observation: when the factory runs fast, humans must invest substantially more effort in architectural decisions, feature prioritization, and specification clarity. The constraint moved upstream. The tooling did not follow.

Anthropic's [official guidance](https://www.anthropic.com/research/building-effective-agents) is to find "the simplest solution possible, and only increase complexity when needed." For most applications, a single agent is enough. The bottleneck is not the factory. The bottleneck is [knowing what to build](/blog/the-data-platform-decisions-that-haunt-you/).

Each additional agent multiplies the opportunities for blueprint errors to propagate. If your specifications are ambiguous, one agent might misinterpret them. Twenty agents will misinterpret them in twenty different ways.

This is the same dynamic that [kills AI pilots](/blog/the-ai-pilot-graveyard/). The factory works. The design department does not keep pace.

## A design department of one

What I’d like to test is how often a clarification step catches a decision the team would otherwise defer until code review.

Count the ambiguous requirements it found, which answers changed the implementation and how many questions the team ignored. A longer spec by itself tells me very little.

Huntley’s loop also depends on how well the operator writes the tasks and checks results. I’d want to see how it works with a team new to the codebase.

---

Cursor added planners and workers, then dropped an integrator that had become a bottleneck. One role helped assign responsibility. Another made people wait.

Before I add a worker, I’d take the last three changes we had to redo and ask which decision was missing when the work went out.

If nobody knows what a retry should do, start there.
