---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction_summary: "I mistook the share of review comments about defects for the share of defects reviewers caught."
correction: "I conflated the share of review comments about defects with a detection rate, and external approvals with peer review. I also removed unsupported claims about the first benchmark and every review of xz."
title: "Review Was Never the Gate"
seo_title: "Review Was Never the Gate: Verification Over Code Review"
date: 2026-07-12
category: "architecture"
description: "An agent wrote the change. Review approved it. The first canary rolled it back. What should I ask a reviewer to sign?"
tags: [review, security, evals, reversibility]
image:
  path: /assets/images/og/blog-review-was-never-the-gate.png
  width: 1200
  height: 630
  alt: "Review Was Never the Gate"
---

An agent wrote a change. Review approved it. The first instances started crashing, and the rollout stopped itself and restored the previous image. I’m leaving the system and the people involved out of this account. What I want to understand is why two checks on the same change gave different answers.

I spent [February prescribing review hours](/blog/the-hollow-codebase/) and [May arguing that doubt deserves a budget](/blog/the-cost-of-doubt/). I still want to pay for that time. The canary changed what I’d ask the reviewer to do with it.

Consider [Andres Freund’s account of finding the xz backdoor](https://www.openwall.com/lists/oss-security/2024/03/29/4). SSH logins used unusual amounts of CPU and Valgrind reported errors. He investigated. A critical part of the build change appeared only in release tarballs. An engineer reading the repository could miss what a person running the release noticed.

My canary knew how to stop a rollout. Freund had to decide that a slowdown was worth investigating. Those are different kinds of protection. A green approval button tells me very little about whether either one is available.

## The room was real

Formal inspection was designed to catch defects. In [Michael Fagan’s 1976 paper](https://www.cs.umd.edu/class/spring2005/cmsc838p/VandV/fagan.pdf), four people played distinct roles. They prepared against checklists of known error types. Sessions were capped at two hours because attention faded. In one application, the team reported catching 82 percent of defects during inspection.

That took roughly ninety person-hours of structured attention per thousand lines in the example. A pull request approved between meetings borrows the name of the activity. How much of the method did we keep?

## What the button actually does

When [Microsoft studied modern reviews](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf), finding defects was the reason people gave most often for reviewing. In the researchers’ classification of actual comments, defect finding came fourth, with 78 comments, or 14 percent.

At [Google](https://sback.it/publications/icse2018seip.pdf), the median reviewed change in a study of nine million changes was 24 lines. The original rationale for the practice there was to make developers write code other developers could understand. I value that every time someone else has to carry the pager.

Fourteen percent is the fraction of comments in a category. The study doesn’t give the fraction of all defects that reviewers caught. A single comment could prevent the most expensive failure of the year.

[DORA’s 2019 report](https://services.google.com/fh/files/misc/state-of-devops-2019.pdf) makes a distinction I blurred in the original version. It found no evidence that heavyweight external change approvals lowered change failure rates. It actually recommended moving approval toward peer review, alongside automated tests. I want the reviewer close enough to the change to know what the canary should be watching.

## The flood broke the alibi

At human production rates, the two functions of review could run on the same ritual: maintaining comprehension and gating defects. Both operated at the speed of one person explaining themselves to another. That is the hidden assumption agents broke. In January 2023, developers merged about 25 million pull requests a month on GitHub. The figure [now tops 90 million](https://github.blog/open-source/maintainers/how-pull-request-limits-are-cutting-down-the-noise/). On June 17 of this year, GitHub shipped something that would have sounded absurd at any earlier point in the platform's history: [rate limits on pull requests](https://github.blog/changelog/2026-06-17-limit-open-pull-requests-for-users-without-write-access/). These are caps on how many PRs a contributor may have open, with agent-authored PRs explicitly counting against the cap. The world's largest code host, rationing contributions. Their explanation is the whole argument in two sentences: "Creating a pull request has never been easier. Reviewing one still takes a human about as long as it ever did."

I [wrote in June](/blog/the-alarm-budget/) that every saturated channel eventually has to choose between admission rules and pretending, and that the honest response to a flooded receiver is back-pressure on the producer. Seven days after that post went up, GitHub shipped producer back-pressure for pull requests. I take no credit and considerable comfort.

A rate limit buys time. How should we spend it?

## Reading faster is still reading

A second model can flag a mistake in a diff. I’d like to know how often it finds the one the author missed. [Research on self-preference](https://arxiv.org/abs/2404.13076) gives me a reason to ask about shared blind spots. It doesn’t settle that question for code review.

One experiment would give the same changes to reviewers from the author’s model family, an unrelated family and a human team. Hide authorship. Mix real faults with clean changes. Have a separate test reproduce each fault. Report both missed faults and needless interruptions. A reviewer who complains on every diff will catch plenty of bugs and exhaust the team by Wednesday.

## Doubt that runs

Here’s the question I wish I’d put on the pull request that crashed the canary.

*What would have to be true for this change to promote itself?*

I would want a reviewer to name the first group that will see the change, the invariant that group has to satisfy, how long we’ll wait for evidence, and who can stop the rollout. If a healthy instance never reports in, does the rollout pause or does silence count as a pass?

Write the answer down. Then break one instance on purpose in a disposable environment. Keep the event that stopped promotion and the evidence that the previous image recovered. A rollback that runs but leaves the service unusable is an especially expensive green checkmark.

A human still has to ask whether that invariant protects the customer. My canary caught a crash loop. It could easily miss a service that stays up and writes the wrong prices. That takes a different test, and someone who knows what a price is supposed to mean.

I’d still pay for the review. I’d ask the reviewer to show me the failure they’re worried about, and show me where we’d see it.
