---
layout: post
title: "The Supervisor Was Supposed to Be Smarter"
seo_title: "The Supervisor Was Supposed to Be Smarter: AI Oversight"
date: 2026-12-03
category: "architecture"
description: "The agent-supervision playbook assumed humans still held the judgment ceiling. Formal AI math proofs and new encryption timelines broke it."
series: "second-place"
tags: [agents, comprehension, review, cryptography]
image:
  path: /assets/images/og/blog-the-supervisor-was-supposed-to-be-smarter.png
  width: 1200
  height: 630
  alt: "The Supervisor Was Supposed to Be Smarter"
related_guides:
  - slug: riemann
    title: "Riemann by the Numbers"
    prompt: "Compute zeta zeros, inspect the 2026 Lean proof checks, and compare proof size with verification time."
  - slug: cryptography
    title: "Cryptography by the Numbers"
    prompt: "Compare elliptic-curve margins, lattice bases, and what shorter cryptanalysis timelines do to TLS."
---

In October I wrote that [my attention had moved upstream](/blog/all-the-attention-in-the-world/). First I read diffs. Then I read summaries. Then I wrote rules. Then I approved designs.

Every post I wrote this year carried the same quiet assumption: the machine had the volume, and the person still had the ceiling. You supervised fast, careless juniors by holding the judgment yourself.

The last two weeks broke that assumption.

## Math fell first, and that is weird

Most of us expected messy, repetitive office work to fall to AI first, and 167-year-old mathematics to hold out last. It went the other way.

On November 20, Levent Alpöge released a 17-million-line Lean proof of the Riemann Hypothesis, produced working with Claude (I traced the details in [Riemann by the Numbers](/by-the-numbers/riemann/)). The next day, the [Lean FRO and Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) certified that both the statement and the proof are correct. Five days later, a [shorter rewrite](https://math.mit.edu/~drew/shortgrh/) brought it down from 15.5 million lines of code to 299,902 in a readable edition and 76,149 in a compact one. Its [README](https://github.com/lsernau/grh-lean) still states the punchline plainly: "No mathematician has read it through, and no paper comes with it."

It was not a one-off. The same week brought AI-assisted preprints claiming the square matrix multiplication exponent is exactly 9/4 and offering two claimed proofs of VP ≠ VNP ([Latent Space](https://latent.space/p/ainews-math-proofs-are-landing-faster-than-we-can-read-them/)). Whether every preprint survives review is almost beside the point. Anywhere a formal checker exists, frontier models are now outrunning human comprehension.

## Then encryption moved onto a software clock

Yesterday, that stopped being an academic curiosity.

The Office of the National Cyber Director, the NSA, and CISA issued a [joint statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) noting that frontier models have "demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics," and that U.S. AI companies have privately disclosed discoveries "that impact the security of some cryptography currently in use." They assess there is no "immediate and widespread threat." They name no algorithm.

The same day, [nine major technology companies](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, and Oracle) backed an accelerated move to NIST post-quantum standards "as soon as possible." [Cloudflare](https://blog.cloudflare.com/project-quantum-leap/) pulled its full post-quantum deadline forward from 2029 to 2027, writing that "AI-accelerated research has given us a second reason, and a reason to move faster."

For a decade, breaking encryption lived on a hardware timeline, waiting for fault-tolerant quantum computers. Now it also sits on a math timeline.

## Now what

We are becoming, or have already become, the second-most-intelligent participant in the systems we build.

Moving human attention upstream does not solve that. You cannot review a proof you cannot follow by reading the architecture doc more carefully. And you cannot inspect a cryptographic vulnerability that nobody will publish.

That leaves a narrower list of things a person still actually owns: accountability (taking the hit when the system fails), blast radius (reversibility, isolation, crypto agility, and executable checks that keep score without requiring you to understand every step), and intent (deciding what should exist at all). That is a very different job from being the smartest engineer in the room.

I am going to start writing shorter, more frequent updates here as this unfolds. The ground is moving too fast for three-thousand-word essays, and the honest truth is that nobody knows where this lands.

## What I am still figuring out

**How to own outcomes you cannot follow.** In July I wrote that [the human signature moves from the diff to the harness](/blog/review-was-never-the-gate/). That works when a harness exists, like Lean or a canary rollout. Yesterday's cryptography warning has no public harness at all, only agencies and labs asking operators to migrate on trust.

**How far upstream "second place" goes.** First models wrote code faster than I could read. Now they are doing math that mathematicians have not read through. I do not know which parts of architecture, security, or product judgment stay human-led a year from now.

**How to spend Tuesday.** This week math fell and the NSA issued an encryption warning. This week I still have to audit TLS settings, run Postgres, and ship software. I do not have a clean rule for splitting my week between today's work and preparing for the floor to move again.

---

In October I thought the hard problem was attention: too much output, not enough hours, so move upstream and hold the rules. That playbook still helps with blast radius. It does not tell you how to operate from second place. Nobody has written that manual yet, so I am going to start taking notes while we find out.
