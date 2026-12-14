---
layout: post
last_modified_at: 2026-12-13
correction: "I treated a cache-read discount as savings on the entire request and claimed caching required a rewrite. This example separates writes, reads, fresh input and output."
title: "Paying the Token Tax"
seo_title: "Paying the Token Tax: Why LLM Inference Costs Explode"
date: 2026-02-03
category: "economics"
description: "Ten requests share the same long prompt. A cache hit costs a tenth of the usual input price. How much of the bill actually disappears?"
tags: [economics, production, architecture]
image:
  path: /assets/images/og/blog-the-token-tax.png
  width: 1200
  height: 630
  alt: "Paying the Token Tax"
related_guides:
  - slug: ai-compute
    title: "AI Compute & Tokens by the Numbers"
    prompt: "Compare H100 token throughput, batching efficiency, and test-time compute against inference cost."
  - slug: data-centers
    title: "Data Centers by the Numbers"
    prompt: "Model facility power, rack density, and cooling tradeoffs behind modern AI compute bills."
---

Put a timestamp on the first line of a long prompt. Change it on every call. Now try to reuse the instructions that follow it.

A prefix cache has a very literal idea of what the same prompt means.

[Anthropic’s prompt caching documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) describes how the service reuses an eligible, matching prefix. Put the stable material first. Put the request-specific details after it. Enable caching and check the usage fields. A stateless client can do all of that.

## Ten requests

Suppose each request includes 10,000 tokens of shared instructions, 1,000 tokens of new input and a 500-token answer. Use the published Claude Haiku 4.5 rates for this example. Assume a five-minute cache write, then nine hits before expiry.

| Item | Tokens | Dollars per million | Cost |
|---|---:|---:|---:|
| First prefix write | 10,000 | 1.25 | $0.0125 |
| Nine prefix reads | 90,000 | 0.10 | $0.0090 |
| New input | 10,000 | 1.00 | $0.0100 |
| Generated answers | 5,000 | 5.00 | $0.0250 |
| **Total** | | | **$0.0565** |

Without caching, the input costs $0.11 and the output costs $0.025. That’s $0.135. We saved **58.1%** of the bill. The 90% discount applied only to the tokens read from the cache.

Now put enough time between requests for every entry to expire. Ten prefix writes cost $0.125. Add the same fresh input and output. The bill is $0.16, about 18.5% higher than sending everything uncached.

## Where the timestamp goes

I’d try this with a fixed set of requests. First run them with the variable fields at the front. Then move those fields to the end, provided the model still gets the instructions in the order it needs. Use a breakpoint after the shared prefix. Hold the model and tool definitions constant.

Look at `cache_creation_input_tokens` and `cache_read_input_tokens` alongside ordinary input and output. If every request creates a new entry, check the prefix, minimum length and timing before redesigning the application. If the cache works but the bill barely moves, check how much of the spend comes from generating the answers.

One more check matters. Did the shorter bill buy the same result? A support agent that saves eight cents across ten interactions and sends one extra customer to a human may have made the expensive part of the system busier.
