---
last_modified_at: 2026-12-13
layout: post
follow_up: /blog/review-was-never-the-gate/
follow_up_note: "A canary caught a failure that review missed. I changed what I wanted that review time to buy."
title: "The Cost of Doubt"
seo_title: "The Cost of Doubt: Human Code Review in the AI Era"
date: 2026-05-12
category: "architecture"
description: "Since 1665, quality has required spending human review time as a doubt budget. AI agents generate code faster than teams can inspect it."
tags: [review, comprehension, economics]
image:
  path: /assets/images/og/blog-the-cost-of-doubt.png
  width: 1200
  height: 630
  alt: "The Cost of Doubt"
---

When Henry Oldenburg launched *Philosophical Transactions of the Royal Society* in 1665, volume was small enough that the Society's own Council could vet manuscripts internally. By the 1830s volume had outgrown what insiders could absorb, so the Society formalized external peer review with named referees.

Software review followed the same compression curve, just faster. Michael Fagan's 1976 IBM inspections were heavyweight (multiple roles, hours per session) and affordable only while output was modest. By the 2000s review meant mailing-list patches; by the 2010s it meant pull requests; by the 2020s it often meant a quick glance and a green checkmark. Reviewers stayed expensive while code volume grew.

Now generation is no longer limited by human typing speed. Faros AI's telemetry from over 10,000 developers showed teams with high AI adoption merging 98% more pull requests while PR review times rose 91%. The reviewer pool is the same size, and reading speed has not changed.

## The calibration tax

You can add an AI review bot at low marginal cost, but a bot whose findings a reviewer cannot trust is a tax rather than relief. Even when AI review tools are good, reading their findings, marking false positives, escalating missed bugs, and maintaining the configuration that keeps the signal useful is still human work, and it scales with the volume of code generated.

A reviewer's incentives have always been weak: code reviewers are paid mostly in seniority signaling and architectural influence, while producers are rewarded for shipping. A reviewer who is buried in diffs rubber-stamps; a reviewer whose last three comments were ignored stops looking closely on the fourth.

## Where the cost goes

Three things follow.

First, [reviewer attention has to be allocated, not assumed](/blog/the-attention-economy-of-engineering/). If a senior engineer spends Thursday testing a rollback path or challenging the assumptions behind a migration, that time has to come out of Thursday's other commitments.

Second, bot review only works if someone pays for continuous calibration. Shipping an uncalibrated bot is the cheap half of the system, and it produces a noise floor that trains reviewers to ignore real bugs too. Keeping the feedback loop tuned is the expensive half.

Third, architectural and cultural judgment (does this change actually fit the system we are building?) still cannot be delegated to a bot reading a narrow diff.

[Mimir](https://github.com/Mimir-Review/mimir), an open-source bot reviewer [Dan Getz](https://www.linkedin.com/in/dangetzjr/) is designing, takes that calibration loop seriously. Findings persist to the database before they are posted, so an API failure does not erase them. Every lifecycle transition becomes an append-only event row, with confidence adjustments and suppressions carrying their reasons in the same log. The semantic index reports `IsApproximate()`, and that signal propagates to confidence ceilings, to prompt annotations the model itself reads, and to coverage disclosure on the summary comment. Reactions on inline comments become labeled events that feed the system's evaluation of itself. The design is largely his; we have been thinking through it together.

The open question is whether teams will actually fund the expensive half of review before an incident forces them to. Most institutions only discover that doubt was load-bearing after they stop paying for it.
