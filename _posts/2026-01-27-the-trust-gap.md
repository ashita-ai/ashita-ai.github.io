---
layout: post
last_modified_at: 2026-12-13
correction_summary: "I inferred what developers shipped from a survey about usage and trust."
correction: "The percentages I quoted added up to 103%. I also inferred deployment behavior that the survey did not measure."
title: "The Trust Gap"
seo_title: "The Trust Gap: Why Developers Distrust AI-Generated Code"
date: 2026-01-27
category: "economics"
description: "How many developers deploy code they distrust? A survey about usage and confidence leaves out the one decision that matters."
tags: [agents, economics, comprehension]
image:
  path: /assets/images/og/blog-the-trust-gap.png
  width: 1200
  height: 630
  alt: "The Trust Gap"
---

A developer asks an assistant to write a database migration, reads the result and throws it away. Another asks the same question, runs a rehearsal and ships the migration with one change. A third clicks merge without opening the diff.

All three used AI at work.

[DORA’s 2025 research](https://dora.dev/research/2025/dora-report/) reported AI use among 90% of respondents. About 30% had little or no trust in AI-generated code. I read those numbers and pictured engineers shipping code they didn’t believe in. I’d like to know how often that actually happens.

## What a survey can tell me

Imagine a hundred people answered both questions. Ninety use AI. Thirty report low trust. Even if every nonuser reports low trust, twenty users do too. At the other extreme all thirty could be users.

That little exercise assumes a shared denominator and exact percentages. Even then there’s no way to tell how many of the twenty to thirty deployed a single line of generated code. Some could be using the tool exclusively to explain unfamiliar libraries.

The interesting question is what the engineer did with the answer.

## Give the reviewer a reason to change their mind

Take a migration that adds a unique constraint on email addresses. It passes on an empty database. The reviewer asks what happens to the two accounts finance merged last quarter.

A query for duplicates is cheap. If it finds a collision, the team gets a concrete decision to make. Is it safe to merge the records? Should one account keep a different address? Does the constraint belong on a different key?

I want to know whether that query ran and who had the authority to act on the result. I’d have trouble learning either from a confidence score.

## The sample I’d collect

Start with a week of proposed changes, including the ones that never merged. Ask reviewers to write down one thing they were unsure of before they started. Afterward, record the check they ran, what they learned and whether the result changed the patch or stopped it.

Then read the cases where the reviewer had a specific concern and the change shipped before anyone checked it. Was the evidence too expensive to get? Was the rollout reversible? Was the deadline immovable?

Each answer points to a different investment. One team needs a production-sized rehearsal. Another needs a working rollback. A third needs someone who can say we’re waiting until Monday.
