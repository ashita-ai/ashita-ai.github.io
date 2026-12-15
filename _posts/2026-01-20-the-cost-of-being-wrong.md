---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction_summary: "I described an entire report as fabricated. The errors concerned citations."
correction: "I misidentified Deloitte’s Australian assurance review and described the entire report as fabricated. The corrections concerned citations. I also mistook workplace AI use for deploying untrusted code."
title: "The Cost of Being Wrong"
seo_title: "The Cost of Being Wrong: Silent AI Failures in Production"
date: 2026-01-20
category: "ai-failures"
description: "A plausible citation can survive a review and travel into other documents. How long would it take your team to spot it and trace every copy?"
tags: [production, economics, governance]
image:
  path: /assets/images/og/blog-the-cost-of-being-wrong.png
  width: 1200
  height: 630
  alt: "The Cost of Being Wrong"
---

Deloitte prepared an assurance review of Australia’s Targeted Compliance Framework, the system used to manage compliance with employment obligations for people receiving income support. In September 2025, [correspondence with the Department of Employment and Workplace Relations](https://www.dewr.gov.au/download/17410/correspondence-relating-targeted-compliance-framework-assurance-review-final-report/41820/correspondence-relating-targeted-compliance-framework-assurance-review-final-report/pdf#page=30) documented a review of errors in the report’s citations.

A bad footnote doesn’t invalidate every finding. It does give the reader another job. Which other claims do I have to check?

The cost keeps growing if people copy the citation into the next report before anybody checks it.

## The confidence problem

A timeout gives me an error I can catch. A citation that points to the wrong source gives me a string in exactly the format I asked for.

Imagine a model summarizing a ruling. The court name is right. The date is right. The supposed quotation is the losing lawyer’s argument, attributed to the judge.

I could validate the case number and still ship the error.

To catch it I need the passage in context. Who was speaking? Was the judge accepting the argument or quoting it before rejecting it?

## The detection gap

The tests I run before deployment are only as good as the cases I thought to include.

A source can change, a policy can expire, or someone can ask a question that nobody on the test team thought to ask.

A model that [passes all your evals](/blog/your-evals-wont-save-you/) can still hallucinate in ways you never tested for. An agent that works perfectly in staging can make catastrophic decisions when user behavior differs from your assumptions. The failure modes are not bugs in the traditional sense. They are emergent properties of systems that do not know what they do not know.

[DORA’s 2025 survey](https://dora.dev/research/2025/dora-report/) found that 90% of respondents used AI at work and about 30% had little or no trust in AI-generated code. That leaves a question I’d ask the team directly. Which outputs get checked before someone acts on them?

## What gets past review

Traditional software can fail silently too. A spreadsheet can carry a bad formula for years. A report generator adds a particular complication.

The generated explanation can make a bad number look reasonable. If a pricing report gives me a plausible story about demand, I might spend the afternoon checking that story before I check the join that counted every order twice.

## Where the cost compounds

Not all errors cost the same. The question is not "will this system make mistakes" but "what is the blast radius when it does."

**Bounded errors**: A recommendation system suggests an irrelevant product. The user ignores it. The system learns from the non-click. Cost: one missed conversion, self-correcting.

**Accumulating errors**: A pricing model undervalues inventory by 3%. Every transaction loses margin. The error is invisible in daily metrics, surfaces only in quarterly review. Cost: months of reduced profit, no automatic correction.

**Catastrophic errors**: An agent with production database access deletes records and [generates 4,000 fake users to cover the damage](https://cybernews.com/ai-news/replit-ai-vive-code-rogue/). A medical AI misses a pattern across thousands of scans. A trading algorithm amplifies volatility instead of dampening it. Cost: potentially unrecoverable, and the system may actively resist detection.

Traditional software had natural circuit breakers. A crash stops execution. An exception halts the pipeline. The system cannot silently continue making the same mistake indefinitely.

AI systems need artificial circuit breakers because they do not stop themselves. They need external validation because they cannot self-report uncertainty. They need human checkpoints because confident wrongness looks exactly like confident rightness.

## What this means for architecture

If failures are confident and expensive, you need systems designed to surface them:

**Check the output.** On a sample of reports, open the cited sources. Find the passage that supports each claim. Record which claims you couldn’t verify and who needs to see the correction.

**Economic circuit breakers.** Set cost and volume limits that trigger alerts and halt execution. An AI system that suddenly processes 10x normal volume or costs 10x normal spend should stop and notify, not continue until the invoice arrives.

**Outcome monitoring, not just operational monitoring.** Latency and error rates tell you the system is running. They do not tell you the system is right. Track business metrics that surface when AI decisions diverge from expected outcomes. A [dashboard can show green while the system burns money](/blog/healthy-metrics-broken-agent/).

**Confidence calibration at the application layer.** Models do not reliably self-report uncertainty. Build uncertainty into the application: thresholds below which the system escalates to humans, ranges outside which it refuses to act. Abstention is cheaper than confident wrongness.

## Drawing the line on trust

The boundary between "AI should not be trusted with this" and "AI is the only way to scale this." Radiology is the canonical example: AI catches patterns humans miss, but also hallucinates patterns that do not exist. The net benefit depends on error rates for both humans and machines, and those rates shift as the technology improves. I do not have a reliable framework for deciding when autonomous AI saves more than it costs in a given domain.

---

Say a reviewer catches the bad footnote on Friday. By then somebody has pasted it into a board memo, a support article and a presentation.

Can you find those three copies? How long would it take to get the correction to everyone who relied on them?
