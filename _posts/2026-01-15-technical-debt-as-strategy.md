---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I reversed which part of Segment’s architecture carried the debt and misnamed LinkedIn’s Operation InVersion. I also removed a causal claim about startup failures."
title: "Technical Debt as Strategy"
seo_title: "Technical Debt as Strategy: Data Quality vs. Code Debt"
date: 2026-01-15
category: "data-infrastructure"
description: "When is a shortcut worth taking? Watch what happens when the next engineer has to change the code or defend a number it produced."
tags: [architecture, data, economics]
image:
  path: /assets/images/og/blog-technical-debt-as-strategy.png
  width: 1200
  height: 630
  alt: "Technical Debt as Strategy"
---

[Segment](https://segment.com/blog/goodbye-microservices/) split the code that delivered events to different destinations into separate services. There was a good reason. An outage at one destination could hold up deliveries to others.

Then a change to a shared library meant updating a growing collection of repositories. The debt had accumulated in the services. Segment brought the destination code together again and kept the queues that isolated failures.

I’m willing to take a shortcut when I know what would make me reverse it. Segment’s first problem was isolating failures. Its next one was the cost of changing the same thing in a hundred places.

## What are you buying?

[Startup Genome’s work on premature scaling](https://startupgenome.com/article/premature-scaling-is-the-1-killer-of-startups) looks at several ways a company can get ahead of itself. The version I worry about is building for a load we may never see.

If the product disappears next month, how much of the work on that new database would I still be glad we did?

## The AI wrinkle

Suppose I’m building a router to trim the bill for a model call. Before I spend a month on it, I want to see the payback period if the provider cuts its price in half.

## The debt that matters

Not all shortcuts are equal.

Some architecture debt is recoverable. If the outputs are correct and you can reproduce them, you have a way to check a rewrite.

[Data quality debt](/blog/the-data-platform-decisions-that-haunt-you/) is different. Bad data produces bad decisions. Bad decisions compound. The distinction matters: incorrect inputs that [poison ML models](https://www.montecarlodata.com/blog-bad-data-quality-examples/) cost hundreds of millions. The code was fine. The data was not.

Debt on *how* you build is acceptable. Debt on *what you produce* is dangerous. Ship messy code that works. Do not ship systems that produce wrong answers.

## What the examples can tell you

A small release can be easier to reverse. A single codebase can be easier to change. Neither tells you how much debt a team should take on.

[Basecamp’s account of working in Rails](https://dev.37signals.com/vanilla-rails-is-plenty/) is useful here. Keeping a familiar architecture can leave more time for product work.

## When to pay it down

Technical debt carries interest. A useful place to look for it is the release process.

In 2011, LinkedIn had eight years of accumulated shortcuts. Deployments had slowed to once every two weeks. Kevin Scott, their new head of engineering, found that ["the more engineers we added to the team, the slower things got."](https://www.linkedin.com/pulse/when-your-tech-debt-comes-due-kevin-scott)

LinkedIn called its response [Operation InVersion](https://www.linkedin.com/pulse/case-study-linkedins-2011-operation-inversion-through-gene-kim-dht2c). The team paused feature work to invest in engineering infrastructure.

A module that hardly ever changes can cost little to maintain. A small workaround on a path you change every week can be expensive. Security and reliability risks can also come due while the code sits untouched.

I’d rather catch that change in cost while a team still has time to act.

## The leading indicators

Watch for these:

**Onboarding decay.** New engineers used to ship in their first week. Now it takes a month. The codebase has become oral tradition.

**Estimation drift.** Everything takes 2x the estimate. Not because engineers are bad at estimating, but because the invisible tax keeps growing.

**Avoidance patterns.** Engineers route around certain modules instead of through them. "Don't touch that" becomes tribal knowledge.

**Workaround accumulation.** You are building scaffolding around the codebase instead of extending it. Each workaround adds interest to the principal.

By the time velocity drops, you are already in crisis. The leading indicators show up months earlier, in how engineers *behave* around the code.

## When the shortcut becomes the strategy

For Segment, splitting services helped with one problem and created another. I want to know what my shortcut buys today and what I’ll measure to tell me when it stops paying.

---

When engineers start routing around a module, ask one of them to walk you through the last change. Find out which step they were trying to avoid.
