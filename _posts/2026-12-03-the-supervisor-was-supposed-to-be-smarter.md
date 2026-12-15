---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I grouped unchecked preprints with a machine-verified proof. The two support different claims, and neither establishes a general ranking of human and machine ability."
title: "The Supervisor Was Supposed to Be Smarter"
seo_title: "The Supervisor Was Supposed to Be Smarter: AI Oversight"
date: 2026-12-03
category: "architecture"
description: "I can check a formal proof I can’t follow. A private research claim gives me a different problem. How do I decide what to trust?"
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

Even approving the design carried an assumption. If the agent did something I couldn’t explain, I could sit down with it for an afternoon and catch up.

The last two weeks broke that assumption.

## What the proof checker could see

I don’t have a spare afternoon large enough for this one.

On November 20, Levent Alpöge released a Lean proof of the Riemann Hypothesis produced with Claude. The next day the [Lean FRO and Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) certified the statement and proof. [Andrew Sutherland counted](https://math.mit.edu/~drew/shortgrh/) 17,374,215 lines in the original archive, including 15,531,759 lines of code. The later compact rewrite had 76,149 lines of code. Its [README](https://github.com/lsernau/grh-lean) says no mathematician had read the whole thing. I traced what the checkers established in [Riemann by the Numbers](/by-the-numbers/riemann/).

I’d put an unchecked preprint in a different category, no matter how impressive the claim. Here the useful evidence was that independent readers could inspect the statement and run a checker against the proof. I could ask exactly which theorem had passed.

## Then encryption moved onto a software clock

On December 2 a group of security agencies asked operators to prepare for a change whose underlying evidence I couldn’t inspect.

The Office of the National Cyber Director, the NSA, and CISA issued a [joint statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) noting that frontier models have "demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics," and that U.S. AI companies have privately disclosed discoveries "that impact the security of some cryptography currently in use." They assess there is no "immediate and widespread threat." They name no algorithm.

The same day, [nine major technology companies](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, and Oracle) backed an accelerated move to NIST post-quantum standards "as soon as possible." [Cloudflare](https://blog.cloudflare.com/project-quantum-leap/) pulled its full post-quantum deadline forward from 2029 to 2027, writing that "AI-accelerated research has given us a second reason, and a reason to move faster."

## Two kinds of uncertainty

With the proof, I can follow the verification procedure even while I’m lost in the mathematics. With a private disclosure, I have to decide what to do before I can see the underlying evidence.

Those situations ask different things of a supervisor. In the first I’d want someone to inspect the statement we asked the checker to verify. In the second I’d want a list of dependencies, the cost of moving each one and the evidence that would cause us to change course.

I can already be the slowest participant in a system I’m responsible for supervising. That says something about my role in this particular task. I can’t rank human and machine intelligence from it.

In July I wrote that [the reviewer should help design the check](/blog/review-was-never-the-gate/). I’d add one more line to the review now. Which part of this claim can I independently verify, and who am I trusting for the rest?
