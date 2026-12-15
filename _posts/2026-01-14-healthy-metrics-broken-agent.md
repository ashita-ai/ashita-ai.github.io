---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I described a successful deployment check that the SEC did not report. Knight sent 97 error emails. I also confused predicting costs with measuring health needs and removed an unverified account of agent spending."
previous_date: 2025-12-23
title: "Healthy Metrics, Broken Agent"
seo_title: "Healthy Metrics, Broken Agent: AI Agent Observability"
date: 2026-01-14
category: "ai-failures"
description: "A loop can finish each request successfully without finishing the job. Measure progress, check the outcome and give someone authority to stop the run."
tags: [agents, production, evals]
image:
  path: /assets/images/og/blog-healthy-metrics-broken-agent.png
  width: 1200
  height: 630
  alt: "Healthy Metrics, Broken Agent"
---

Imagine an agent that asks a second agent for a missing invoice. The second asks the first for the invoice number. The first can’t get the number without the invoice.

Every call can succeed. Latency can look terrific. The invoice is still missing, and you’re paying for every turn.

## The pattern

There are several ways a dashboard can mislead you. Sometimes you’re measuring the wrong thing. Sometimes the warning arrives and nobody acts.

In 2022, Unity [estimated a $110 million impact](https://s205.q4cdn.com/200788659/files/doc_financials/2022/q1/Q1-2022-Prepared-Remarks.pdf#page=2) from problems in its advertising business, including bad training data. Monitoring response time alone would tell you very little about the quality of the ads it served.

[Obermeyer and colleagues](https://pubmed.ncbi.nlm.nih.gov/31649194/) found that at a given risk score, Black patients were sicker than white patients. The algorithm predicted spending. Unequal access to care meant that two people with the same need could have very different costs.

At Knight Capital, a deployment missed one of eight servers. Before the market opened, the system sent 97 error emails. Nobody acted on them in time. [The SEC’s order](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf) describes more than $460 million in losses in about 45 minutes.

Who sees the warning? Who can stop the system?

## The gap

Token usage, latency, cost per query, error rates: these tell you the economics of your system. They do not tell you whether it is working.

A completed request can hide a failed task. I want to see where the user’s request went, how often the agent repeated itself and whether a usable result came back.

A systematic review of [84 AI evaluation papers](https://arxiv.org/abs/2506.02064) found that 83% measured technical performance but only 15% measured both technical and human-centered outcomes. The gap is structural. Operational metrics measure what the system is doing. Outcome metrics measure whether what the system is doing matters. Most teams build the former and never build the latter.

## What catches it

For the invoice loop, I’d count consecutive handoffs with no new evidence. After a few, pause, return the unresolved question to a person and cap the amount the run can spend.

For an ad system, I’d compare revenue per impression with a holdout running the previous version. A drop would give me a reason to inspect the training data.

For the health program, compare clinical need across groups at the same predicted risk. Even a perfectly calibrated spending forecast could steer care away from people who need it.

For a deployment, verify which version landed on every server. An alert also needs an owner who can halt the rollout.

LLM tracing tools (Langfuse, Arize Phoenix, LangSmith, Pydantic Logfire) are maturing, but they solve a different problem. They trace what happened in the model's reasoning. They do not tell you whether the reasoning produced the right business result. That requires connecting model outputs to downstream outcomes, which requires data lineage most organizations do not have.

## What can I afford to observe?

What’s the cheapest check that would change my next action? Counting repeated handoffs might be enough to catch a loop. Checking whether an answer follows from the contract takes more work.

Whether outcome metrics are even possible for some AI applications. Ad targeting can measure revenue per impression. Legal research can measure citation accuracy. But what is the "outcome metric" for a code generation tool? Lines that compile? Lines that survive code review? Lines that are still in the codebase a year later? The metric depends on the time horizon, and the right time horizon is not obvious.

---

Did the invoice turn up? Did the right patients get offered help? Did anyone act on the warning before trading began?

Those are three different things to measure.

The question is not whether your AI is running. The question is whether anyone is measuring what it is doing.
