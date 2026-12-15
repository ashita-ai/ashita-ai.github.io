---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I removed unsupported estimates of operations and inference costs. The 91% result concerned 128 model–dataset pairs in one study. The technical debt paper appeared in 2014."
title: "Build for Agents, Not Ops"
seo_title: "Build for Agents, Not Ops: Cutting AI Operations Costs"
date: 2026-01-29
category: "building-with-agents"
description: "Which on-call tasks can an agent reproduce and verify? Start with one recurring incident, time the work and count the handoffs."
tags: [agents, economics, production]
image:
  path: /assets/images/og/blog-build-for-agents-not-ops.png
  width: 1200
  height: 630
  alt: "Build for Agents, Not Ops"
---

The model ships on Friday. On Monday a dashboard says accuracy dropped. Who can tell whether the model drifted, the input changed or the dashboard is wrong?

That investigation needs time in somebody’s budget.

Some of it is repeatable. Pull the previous version, replay a sample of requests and compare the results. Some of it takes judgment. Is the change bad enough to roll back?

I want to know how much of that first part an agent can do reliably.

## Where the time goes

[Vela and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC9270447/) tested four models on 32 datasets. They observed degradation over time in 91% of those 128 combinations. The number I need for my own service is how much accuracy changes on fresh data.

The conventional response is to staff up: hire ML engineers, build monitoring dashboards, create retraining pipelines, run incident response.

Consider a team of 250 engineers spending 30% of their time on recurring operational work. At an assumed annual cost of $125,000 per engineer, that’s $9.375 million of engineering time. It would be a mistake to book that entire amount as potential savings.

How much of that time goes to gathering information? How much goes to deciding what to do with it?

In 2014, Sculley and colleagues called machine learning [“the high interest credit card of technical debt”](https://research.google/pubs/machine-learning-the-high-interest-credit-card-of-technical-debt/). The bill includes the work of keeping the system useful as the data changes.

## The new model

For the Monday incident, give an agent read access to the failed run and a reproducible test environment. Ask it for a small set of requests whose answers changed between versions.

Can the on-call engineer reproduce those differences from the evidence the agent collected?

The potential saving is the time it took to collect the evidence, less the time spent checking it.

I’d measure both before I changed the staffing plan.

## The split

The same tool can save time on one job and add work on another.

In [METR’s early 2025 experiment](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), experienced open-source developers took 19% longer on average when AI tools were allowed. That result was about [specific development work](/blog/the-build-is-not-the-hard-part/). I’d run the comparison again on my team’s incidents.

Start with a recurring task where an engineer can verify the answer cheaply.

## The real question

The question is not "how much should I budget for ops?" The question is "can agents maintain this system?"

The requirements help the engineer on call too.

**Structured outputs over ambiguity.** Agents work best when the shape of the data is predictable. Schemas, typed APIs, consistent formats. The more your system relies on implicit conventions or unstructured blobs, the harder it is for agents to reason about. [The decisions you make about data infrastructure](/blog/the-data-platform-decisions-that-haunt-you/) in year one determine whether agents can maintain your system in year three.

**Explicit error states over silent failures.** Agents cannot infer what went wrong from vibes. They need clear signals. Systems that fail loudly are systems agents can fix.

**Reproducible environments.** Put the configuration and test commands in the runbook. Check that someone outside the team can reproduce a failure without asking the person who fixed it last time.

**Observable pipelines over black boxes.** [Healthy metrics on a broken agent](/blog/healthy-metrics-broken-agent/) fools humans. It also fools agents. The monitoring has to be real.

**Mechanical tasks over judgment calls.** Design your systems so the operational work is as structured and repeatable as possible. The judgment-heavy work stays with humans. The mechanical work migrates to agents.

## What to actually do

Keep a named owner on call. Give the agent one bounded part of the investigation and compare resolution time, review time and mistakes against the existing runbook.

Can the agent reproduce the bug? Can the next engineer reproduce the agent’s result?

Log the versions it compared, the inputs it used and the checks it ran. Keep the evidence attached to the incident.

Separate the mechanical from the judgment-heavy. Agents are not general-purpose replacements for senior engineers. They are force multipliers for structured work. Design your operations so the mechanical parts are clearly delineated and agent-friendly.

Accept that the tax exists today. Budget for human ops while building for agent ops. The companies that pretend the transition is complete end up with systems that neither humans nor agents can maintain.

## Which part takes the time?

If the delay is waiting for somebody who knows whether those changed answers matter, an instant replay won’t solve the problem. I’d measure the wait separately from the time spent on the replay.

---

The next Monday incident is the test. Who got paged? How quickly did they get evidence they could trust?
