---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I described a controversial trial design as FDA-approved and superior. FDA guidance discusses tradeoffs. I also clarified the survey’s reporting date."
title: "Your Evals Won't Save You"
seo_title: "Your Evals Won't Save You: Production LLM Evaluation"
date: 2026-01-16
category: "architecture"
description: "Benchmarks collapse on real codebases and custom evals miss edge cases. Build evaluatable systems that enforce structure and learn in production."
tags: [evals, production, architecture]
image:
  path: /assets/images/og/blog-your-evals-wont-save-you.png
  width: 1200
  height: 630
  alt: "Your Evals Won't Save You"
---

[S&P Global’s 2024 and 2025 surveys](https://www.spglobal.com/market-intelligence/en/news-insights/research/2025/10/generative-ai-shows-rapid-growth-but-yields-mixed-results) found that the share of companies abandoning most of their AI initiatives before production rose from 17% to 42%.

That survey can’t tell me whether a better eval suite would have saved any particular project.

## The eval-industrial complex

The industry is over-invested in pre-production evaluation. Evals are demo-able (you can show a chart going up), fundable (VCs understand "we improved accuracy by 15%"), and feel like engineering. They are a proxy for progress when you do not know if the product works yet.

A benchmark can tell me whether a model usually produces valid SQL. I still need to know whether the queries answer the questions people ask and what happens when they don’t.

A score is easy to put in a release review. Tracking a wrong answer all the way to the decision it changed takes cooperation from people outside engineering. That [gap shows up in production metrics too](/blog/healthy-metrics-broken-agent/).

## The journey most teams take

A coding benchmark might ask for a standalone function. Your team needs a change that works across three services. Even a clean benchmark score leaves that gap. [Test contamination](https://arxiv.org/html/2406.04244v1) can make a score harder to interpret.

So the team builds custom evals. Reference-based metrics like ROUGE and BERTScore. But Eugene Yan [found](https://eugeneyan.com/writing/evals/) these do not discriminate well enough to set production thresholds. The similarity distributions of positive and negative instances are too close. Generated outputs often surpass reference quality anyway.

So the team builds an eval framework. Infrastructure, pipelines, dashboards. But Hamel Husain [advises](https://hamel.dev/blog/posts/evals/) starting simpler: "Spend 30 minutes manually reviewing 20-50 LLM outputs." If you are building infrastructure before you have looked at your data, you are optimizing for the wrong thing.

The pattern: teams keep investing in better pre-production measurement. The gap is not measurement. The gap is what happens after you ship.

## What actually matters

**Structured outputs.** OpenAI's [schema enforcement](https://openai.com/index/introducing-structured-outputs-in-the-api/) went from 40% compliance with prompting alone to 100% with strict mode. This is not glamorous, but it is where production systems actually break.

**Synthetic data for bootstrapping.** Synthetic data solves the cold start problem: no production traffic yet, no labeled dataset. You can [generate thousands of test cases](https://www.confident-ai.com/blog/the-definitive-guide-to-synthetic-data-generation-using-llms) in minutes. Once you understand your domain, curated test cases beat synthetic volume.

**Binary labels.** [Both](https://eugeneyan.com/writing/llm-evaluators/) [practitioners](https://hamel.dev/blog/posts/llm-judge/) recommend pass/fail over Likert scales. The difference between a "3" and a "4" is subjective. Pass/fail forces clearer thinking.

**Production feedback loops.** This is where the real gap is. Not better evals. Better learning.

## The system is the eval

Some clinical trials change the odds of assignment to a treatment as outcomes come in. [FDA guidance on adaptive designs](https://www.fda.gov/media/78495/download#page=21) describes response-adaptive randomization and explains why the ethical and statistical arguments for it are controversial.

The part I’d borrow for software is deciding ahead of time which evidence would justify changing course.

For a recommendation system, first test whether the proposed ranking works on held-out data. Then ask whether a controlled rollout changes what people actually watch. Both results matter.

| Pre-production evals | Production learning |
|---------------------|---------------------|
| Static measurement | Dynamic adaptation |
| Known regressions before release | New failures under real use |
| Investment: better evals | Investment: better feedback loops |

I want every costly production failure to leave behind a test I can run before the next release.

## Where the analogy breaks down

For a support agent, a short conversation could mean the user got an answer or gave up. If I reward speed without checking resolution, the feedback loop can make the product worse. Until I can measure the difference I’d stick with offline review.

---

Start with one bad answer from a real user. Can you reproduce it, catch it in a test and tell whether the fix helped the next person who asked?
