---
sitemap: false
layout: post
follow_up: /blog/the-cost-of-a-context-switch-just-dropped/
follow_up_note: "I could pick up a thread in seconds. Staying with one problem for an hour was getting harder."
last_modified_at: 2026-12-13
correction: "The workload counts measured requests for my attention. They did not measure shipped code or establish how a team reviewed it. I also overstated what reversibility alone can tell us."
title: "All the Attention in the World"
seo_title: "All the Attention in the World: Supervising AI Agents"
date: 2026-10-07
category: "architecture"
description: "At 150 interruptions a day, I had about three minutes for each one. Which decisions can wait until after the agent acts?"
image:
  path: /assets/images/all-the-attention-in-the-world.jpg
  width: 1200
  height: 630
  alt: "A yellow wet-floor sign reading ATTENTION SOL GLISSANT on a polished stone floor"
tags: [attention, agents, reversibility, review]
related_guides:
  - slug: ai-compute
    title: "AI Compute & Tokens by the Numbers"
    prompt: "Size the KV cache and compare compute versus memory bandwidth limits as context grows."
---

For a month I tried to count the things that asked me for a decision. A review, a notification, a question an agent couldn’t answer on its own. The total came to roughly 150 a workday.

That’s three minutes and twelve seconds each if I give them all eight hours. I’d like to keep some time for the job.

It’s a personal estimate. One change can generate half a dozen notifications. A line count tells me little about what reached production, and a count of review comments misses the conversation that stopped a change before anyone opened a pull request.

The title of [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762) has been bothering me. The authors were working on machine translation. Their paper even considers limiting how far each position looks when a sequence gets too long.

What would I be willing to stop looking at?

## Full attention

A prompt asks for permission to rerun a test. Another asks for permission to notify a customer. The gestures are nearly identical. The cost of a mistake is different.

[Anthropic reported](https://www.anthropic.com/engineering/claude-code-auto-mode) that users accepted 93 percent of manual permission prompts in Claude Code. That number leaves two very different possibilities open. People may have looked closely and agreed. They may have learned what I catch myself doing, reaching for the button before I finish reading.

Lisanne Bainbridge described a related problem in [*Ironies of Automation*](https://ckrybus.com/static/papers/Bainbridge_1983_Automatica.pdf) in 1983. A person who rarely has to intervene still needs enough practice to take over when the automatic system fails.

## Before, or after

I’d start with the moment the change escapes.

Take a price correction. The new price goes into a draft table. An automated check compares it with yesterday’s figure. The team previews the revised catalog. At any of those points, I can discard the draft.

Then the first customer checks out.

I can change the price back. I still have an order at the price we offered. A database rollback doesn’t answer what we owe the customer.

If the change is easy to reverse, the effect is bounded and I can tell when it went wrong, I’m comfortable sampling the results afterward. A change that creates an obligation deserves attention before it takes effect. Sometimes both changes live in the same pull request.

## Where my attention went

Over the past year, my attention has moved four times. Each move went upstream.

At first I read what the agent wrote. One agent, one prompt, one diff.

When the agents multiplied, I read summaries instead of output. Then I noticed the same mistakes recurring across dozens of pull requests, so I wrote them down as rules every agent reads before it starts. A rule costs attention once. Catching the same mistake in review costs it every time.

I also changed how the agents talk to me. Action first, five items at most, no recap. The cheapest attention is the attention a well-formed message never asks for.

Now I mostly approve designs. One decision about how a thing should work covers hundreds of actions that follow from it, and most of those actions are reversible.

Writing the rule once saves me from answering the same question fifty times. It also lets me make the same mistake fifty times. That’s a reason to keep sampling the decisions the rule let through.

## Three ways to spend a review

I suspect review should split into three lanes, sorted mostly by reversibility: items that run without a look, items that get a glance, and items that get a full read. I have not tested it. I do not know what share of my 150 daily items belongs in each lane, and I expect my first guess would be wrong.

I do not know how to make irreversibility legible at the moment of action. A force push announces itself. A message to the wrong channel, or a migration that is reversible in theory and not on a Friday, does not.

Here’s the part of Bainbridge’s warning that bothers me. If I read fewer individual changes, I may lose the judgment that lets me write good rules. A random sample of routine approvals now looks like time I should protect.

I’d take those minutes out of the 150 interruptions. I’d rather pick the example while I still have time to be curious about it.
