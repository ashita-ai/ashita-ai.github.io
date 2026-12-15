---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I confused the cost of dense attention with the cost of the whole model. The Google examples also did not establish a context-length effect."
previous_date: 2025-12-16
title: "Context Windows Are Not Free"
date: 2026-01-10
category: "ai-failures"
description: "A model can accept an entire document and still miss the fact you need. Test what happens when that fact moves to the middle."
tags: [architecture, economics, production]
image:
  path: /assets/images/og/blog-context-windows-are-not-free.png
  width: 1200
  height: 630
  alt: "Context Windows Are Not Free"
related_guides:
  - slug: ai-compute
    title: "AI Compute & Tokens by the Numbers"
    prompt: "Size the KV cache for long contexts and compare GPU memory bandwidth against compute limits."
  - slug: information
    title: "Information by the Numbers"
    prompt: "Measure entropy and cross-entropy to see how noisy context degrades language model predictions."
---

A model can accept a million tokens in one request. That tells me the request fits.

The pitch is seductive: dump everything in and let the model figure it out. No retrieval pipeline to build. No chunking strategy to tune. Just concatenate your documents and ask your question.

This is expensive, slow, and often wrong.

## The bill adds up fast

At $3 per million input tokens and $15 per million output tokens, 100,000 uncached input tokens plus a 2,000-token reply cost $0.33. At 1,000 requests a day for 30 days that’s $9,900.

Doubling a prompt roughly quadruples the number of token pairs in [dense self-attention](https://arxiv.org/abs/1706.03762) during prompt processing. Other work, including the feed-forward layers, scales linearly with prompt length. At a fixed model size the standard key-value cache also grows linearly.

But money and latency are problems you can throw resources at. The accuracy problem is different.

## The confidence trap

In May 2024, Google’s AI Overviews [suggested adding glue to pizza sauce](https://www.washingtonpost.com/technology/2024/05/24/google-ai-overviews-wrong/). A joke had turned up in an answer to a cooking question.

That example tells me to check the sources. It tells me nothing about how long the prompt was. To test length, I need the same question and the same evidence in prompts of different sizes.

## What fits and what gets used

Researchers have tried to measure [effective context length](https://arxiv.org/abs/2509.21361) by asking how much material a model can handle before it falls below a performance threshold. The answer depends on the task.

The failure pattern is predictable. [Stanford's "Lost in the Middle" paper](https://arxiv.org/abs/2307.03172) showed that models handle information at the beginning and end of context well, but the middle becomes a blind spot. In some tests, GPT-3.5 answered questions more accurately with no context at all than with the answer buried mid-document.

More context made the answers worse.

[Chroma](https://research.trychroma.com/context-rot) even found cases where shuffling the text improved retrieval. I’d test the document order my application actually sends.

A [study across five models](https://arxiv.org/abs/2510.05381) found performance drops ranging from 13.9% to 85% as input length increased, even in experiments where the models could retrieve all the relevant information.

## Real conversations are worse

These benchmarks test single-turn interactions. Real applications involve multi-turn conversations where context accumulates.

[Microsoft and Salesforce researchers](https://arxiv.org/abs/2505.06120) reported a 39% average performance drop when instructions were spread across turns. That setup changes when the model learns the requirements as well as how long the conversation gets.

Sebastian Lund [describes](https://fastpaca.com/blog/failure-case-memory-layout/) how this plays out:

- **Poisoning**: an early error compounds through every subsequent response
- **Distraction**: the answer drifts toward a topic that takes up more space than it deserves
- **Confusion**: contradictory information causes the model to oscillate between answers
- **Clash**: system prompts fight with user-provided context.

The dangerous failure mode is what Lund calls "silent false negatives." The model confidently omits crucial information without signaling uncertainty. An auditing agent loses version numbers during summarization, then asserts a system is secure without realizing it forgot to check the logs. False confidence is worse than honest uncertainty.

## When to actually use long context

Long context is not useless. It wins when a task genuinely requires holding multiple sources in mind simultaneously: analyzing an entire codebase for architectural patterns, synthesizing a legal document, comparing research papers.

[Comparisons of long context and retrieval](https://arxiv.org/abs/2501.01880) give me a starting point. For a synthesis task, I’d try the full documents first and see which connections disappear when I retrieve chunks.

For a lookup, I’d test a short excerpt against the whole document. Put the answer near the beginning, middle and end. Record both the bill and how often the answer cites the right passage.

## Design for loss

The alternative to stuffing everything into context is deciding what matters.

Lund [recommends](https://fastpaca.com/blog/failure-case-memory-layout/) categorizing information by the consequences of losing it. Some context is sacred (version numbers, security constraints) and must never be dropped. Some is critical and cannot be compressed without losing meaning. Some is expendable and can be reconstructed if needed.

Most systems treat all tokens equally, evicting whatever is oldest. This guarantees that something important will eventually be lost. Designing explicit eviction policies based on what information matters is harder but more honest about the tradeoffs.

The question is not how much you can fit. It is what happens when something has to go.

## Will a better model change the answer?

Whether the degradation research has a shelf life. Every study I cited tested models available at the time of publication. Model architectures change. Attention mechanisms improve. The U-shaped curve might flatten as architectures evolve, or it might be fundamental to how transformers process sequential information. If it is fundamental, the long-context marketing will always be misleading. If it is architectural, next year's models might genuinely handle 2 million tokens. I do not know which is true, and the answer determines whether retrieval pipelines are a permanent necessity or a temporary workaround.

---

A longer window buys the option of sending more. I still want to know which facts the model will use.

The pitch is that bigger windows mean fewer engineering decisions. The reality is the opposite. The bigger the window, the more carefully you must decide what goes in it.
