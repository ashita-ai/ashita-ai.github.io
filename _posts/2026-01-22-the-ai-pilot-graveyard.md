---
layout: post
last_modified_at: 2026-12-13
correction: "I described two different ordering systems as the same technology and credited rollout speed for the outcome. Wendy’s own account describes a pilot with Google Cloud. I removed the causal claim and the unsupported comparison of pilot success rates."
title: "The AI Pilot Graveyard"
seo_title: "The AI Pilot Graveyard: Why Enterprise AI Pilots Fail"
date: 2026-01-22
category: "ai-failures"
description: "A pilot can work for six months without changing a decision. Before the demo, name the person who can stop the rollout and the evidence they need."
tags: [production, economics, data]
image:
  path: /assets/images/og/blog-the-ai-pilot-graveyard.png
  width: 1200
  height: 630
  alt: "The AI Pilot Graveyard"
---

A pilot I’d kill can have a working model, happy users and an impressive demo. Ask the person running it what would have to happen on Friday for them to turn it off on Monday.

If they can’t tell you, ask what would make them expand it. Sometimes they can’t tell you that either.

## A drive-through order is a surprisingly bad benchmark

[Wendy’s reported in December 2023](https://www.wendys.com/blog/drive-thru-innovation-wendys-freshai) that its FreshAI pilot with Google Cloud had reached four company restaurants around Columbus. The number I care about is 86%. That was the share of orders the system handled without a crew member stepping in.

I can imagine two restaurants getting exactly that number. At one, someone wearing a headset corrects a drink size before the customer pulls forward. At the other, the crew finds out at the window and remakes the order while the line backs up. One statistic, two very different shifts.

[McDonald’s worked with IBM](https://newsroom.ibm.com/Joint-Statement-from-McDonalds-and-IBM) on automated ordering and [ended that test in 2024](https://www.cnbc.com/2024/06/17/mcdonalds-to-end-ibm-ai-drive-thru-test.html). Different systems, menus, stores and definitions of success. I can’t isolate rollout speed from those differences. Ending a test can be the right result.

## Give the pilot a decision

Suppose your data team wants an agent to investigate late pipelines. It can read the scheduler, logs and warehouse history. Every morning it posts a plausible explanation of yesterday’s failures. The engineering manager likes the summaries.

Two months later, who is doing something differently?

Here’s the pilot I’d run. Pick one recurring failure that an on-call engineer can recognize. Have the agent propose the next action before the engineer records theirs. Keep the proposals hidden for the first round. Otherwise it gets awfully hard to tell whether the two agreed because the agent was useful or because the person read its answer first.

Then try it on one rotation. Count time to the first useful action, including time spent checking bad suggestions. Track how often an engineer had to undo the suggested action and how often the agent went quiet on a case it should have recognized. Keep the existing runbook available throughout.

Agree up front on three endings.

- **Expand** if the team saves time, the dangerous misses stay within the agreed limit and someone agrees to own the next rotation.
- **Stop** if an unsafe suggestion reaches a person who can act on it without the required checks. Name the person with authority to turn it off.
- **Extend once** if too few relevant incidents occurred to learn anything. Write down how many more cases would settle it and when you’ll look again.

The exact thresholds belong to the team that carries the pager. Get them in writing while everyone is still willing to imagine the pilot failing.

## The quietest failure

An internal tool can be in production for years without changing a decision. The report arrives. Somebody opens it. The same engineer starts the same investigation from scratch.

When I look at a pilot now, I want to see one shift where the work went differently. If nobody can show me one, I’d start there before asking for a better model.
