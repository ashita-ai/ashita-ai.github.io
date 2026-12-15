---
layout: post
last_modified_at: 2026-12-14
correction: "I generalized a finding from a sample of startup postmortems to all startups. I removed the statistic."
title: "The Attention Economy of Engineering"
seo_title: "The Attention Economy of Engineering: AI and Product Focus"
date: 2026-02-12
category: "economics"
description: "At a startup we built for Netflix scale. At Netflix, a few hundred rows helped executives make production decisions. Where was the engineering time worth spending?"
tags: [attention, economics, architecture]
image:
  path: /assets/images/og/blog-the-attention-economy-of-engineering.png
  width: 1200
  height: 630
  alt: "The Attention Economy of Engineering"
---

The first startup I worked for built an intelligent scraper. The technology was genuinely impressive, and we engineered for Netflix-scale when we were a tiny fraction of it. We invested engineering attention in the scraper and the data infrastructure to support it, instead of the front-end product and user experience. The startup was acquired for less than a million dollars.

Years later, at Netflix, I worked on production status tracking for the studio. Hundreds of rows, maybe a dozen updates per day. The interesting part was who needed those updates. Executives used them in decisions about productions and budgets.

One of these showed up in the boardroom. The other showed up in an acqui-hire.

## Building for ourselves

Suppose we made the scraper twice as fast. What could a customer do with the results that they couldn’t do yesterday?

There is a name for this pattern in engineering: [resume-driven development](https://dev.to/hotfixhero/the-resume-driven-development-epidemic-building-for-your-next-job-not-the-business-4e1). Kubernetes for five users, microservices maintained by two developers, machine learning where an if-statement would work. That is usually a principal-agent problem rather than a character flaw: engineers rationally optimize for their next job when the current one rewards portable buzzwords over boring reliability.

Carnegie Mellon's Software Engineering Institute [found the same recurring pattern](https://insights.sei.cmu.edu/blog/reducing-project-failures-by-aligning-acquisition-strategy-and-software-architecture-with-stakeholder-needs-second-in-a-series/) in failing software programs: misaligned incentives, not missing technical skill. Interesting problems attract attention naturally because they turn into conference talks and promotions. The Netflix pipeline was never going to get anyone a speaking slot. It just needed to be right.

## Making important work worth doing

If you want engineers to spend attention on important problems instead of merely interesting ones, the reward structure has to match.

At startups, that means real equity and ownership of outcomes rather than tickets, so winning for the company actually beats optimizing a resume. At larger companies, it means connecting boring plumbing to the decisions it enables: the Netflix pipeline stuck with me because I could see studio executives greenlighting and canceling shows from the data we provided. And it means promoting people whose work showed up in real decisions, not only the ones who shipped the flashiest infrastructure migration.

## The counterargument

Sometimes the technically interesting problem *is* the important one. Scale can be a real constraint, and that first startup genuinely needed a good scraper because the technology was the product. The failure mode is spending attention on hard problems that do not matter yet, for an audience that is not using the product.

The line between legitimate investment and cargo culting is blurry, and I do not have a reliable test for separating them in advance. The closest I have is asking whether the engineer can explain the decision without referencing what other companies do.

The scraper was the harder engineering problem. The studio data had a concrete question attached to it: who was going to make a different decision once the next row arrived?
