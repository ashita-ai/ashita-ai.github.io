---
layout: post
last_modified_at: 2026-12-13
correction: "I said Wendy’s spent a year in one store. It reported four by December 2023. I removed that timeline and separated intervention rates from order accuracy."
title: "When AI Actually Works"
seo_title: "When AI Actually Works: Production Rollout Patterns"
date: 2026-02-02
category: "architecture"
description: "An order can reach the kitchen without help and still be wrong. How to test a model on real traffic and give the crew a way back."
tags: [production, architecture, evals]
image:
  path: /assets/images/og/blog-when-ai-actually-works.png
  width: 1200
  height: 630
  alt: "When AI Actually Works"
---

A drive-through customer asks for a burger without onions. The ordering system sends a burger with onions to the kitchen. Nobody intervenes.

Did the system handle the order on its own? Yes. Did the customer get what they wanted?

[Wendy’s described its pilot metric](https://www.wendys.com/blog/drive-thru-innovation-wendys-freshai) as the share of orders handled without staff intervention. It reported 86% and four company restaurants in December 2023. My onion example is hypothetical. It’s the smallest example I can think of where the measure and the outcome come apart.

In [The AI Pilot Graveyard](/blog/the-ai-pilot-graveyard/) I asked which decision the pilot should change. This is the engineering half. What do you have to instrument before you can make it?

## Let the model take the order twice

Imagine keeping the person on the headset and sending the same audio to a candidate model, subject to the store’s privacy rules. Only the person can send an order to the kitchen. Compare the two tickets.

Start with the boring differences. Does the order of the line items matter? Is a combo equivalent to the same items bought separately? Which ticket includes a correction the customer made at the window? Save the original sequence of events or you’re going to spend a long afternoon debugging perfectly reasonable changes of mind.

[Uber describes a production version of shadow testing](https://www.uber.com/blog/raising-the-bar-on-ml-model-deployment-safety/) for online models. The point of a shadow is that a candidate can get a decision wrong without owning the consequence. It also has a blind spot. It can’t tell me whether the customer will interrupt a synthetic voice or whether a crew member will catch a mistake in time.

## Hand over one shift

A small live trial can answer the question the recording missed. I’d keep three counts with different denominators.

| Question | Measure |
| --- | --- |
| How much help did the model need? | Crew takeovers per attempted automated order |
| What escaped the handoff? | Incorrect tickets among independently checked completed orders |
| Where did the work go? | Crew minutes across the whole shift, including remakes and support |

Sample some apparently uneventful orders. If the only labels come from the people who hit the takeover button, you can make the error count go down by moving that button.

## A way back that the crew has tried

Imagine turning off the model during the lunch rush. Who gets the half-finished ticket? Does the headset come back immediately? Can the person see which items the customer already confirmed? Is anything already on its way to the kitchen?

I’d rehearse that transition with an order in flight before I measured a single percentage point of improvement. Moving traffic to the previous version is easy compared with recovering the state of a conversation.

[McDonald’s and IBM](https://newsroom.ibm.com/Joint-Statement-from-McDonalds-and-IBM) ran a different system. [The end of that test](https://www.cnbc.com/2024/06/17/mcdonalds-to-end-ibm-ai-drive-thru-test.html) tells me very little about how fast Wendy’s should have expanded. A log of the last thirty seconds before a crew member took over would tell me quite a bit.
