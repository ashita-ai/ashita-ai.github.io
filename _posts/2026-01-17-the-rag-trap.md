---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "The chatbot exchange happened in November 2022. February 2024 was the tribunal decision. I also assumed a retrieval architecture the decision never established."
title: "Why RAG Fails at Seven Points"
date: 2026-01-17
category: "ai-failures"
description: "A wrong answer can start with a missing document, a split table or an overlooked passage. Trace the evidence from source to answer."
tags: [data, production, architecture]
image:
  path: /assets/images/og/blog-the-rag-trap.png
  width: 1200
  height: 630
  alt: "Why RAG Fails at Seven Points"
related_guides:
  - slug: information
    title: "Information by the Numbers"
    prompt: "Trace information loss across noisy processing hops and see how distribution mismatch drives cross-entropy up."
---

In November 2022, Jake Moffatt went to Air Canada’s website to book a flight after his grandmother died. The chatbot told him he could pay full fare and apply for a bereavement discount within 90 days.

He booked the flight. He applied for the discount. Air Canada refused. Their bereavement policy did not allow retroactive applications.

In February 2024, [British Columbia’s Civil Resolution Tribunal](https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html) held Air Canada responsible for negligent misrepresentation. The chatbot had even linked to a page that gave the correct policy.

I don’t know how Air Canada built that bot. The ruling gives us the conflicting answers. It doesn’t tell us whether the bot retrieved anything. If my retrieval system gave that answer, what evidence would I need to locate the error?

## The misdiagnosis

When RAG fails, teams debug the wrong layer. They tweak prompts, swap embedding models, adjust temperature. The LLM gets blamed.

[Barnett and colleagues](https://arxiv.org/abs/2401.05856) identified seven failure points in retrieval-augmented generation. The answer might be missing from the collection, absent from the top results or cut when assembling the prompt. Even with the right passage, the model can miss the answer, format it incorrectly, give the wrong level of detail or leave out available information.

As IBM's Dinesh Nirmal [put it](https://www.ibm.com/think/insights/rag-problems-five-ways-to-fix): "Pure RAG is not really giving the optimal results that were expected." The challenges are ingestion, retrieval optimization, metadata management, and data quality. If your [vector store is bloated with junk](https://www.cloudfactory.com/blog/rag-is-breaking), your retrieval will reflect that.

## The paradox

Here is what makes RAG counterintuitive: adding retrieval context can make hallucination worse.

Google researchers [found](https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/) that RAG increases model confidence while reducing its ability to abstain. When context is insufficient, the model should say "I don't know." Instead, it hallucinates more confidently. In their evaluation, Gemma's incorrect answer rate jumped from 10.2% with no context to 66.1% when given insufficient context.

I’d include questions the collection can’t answer. Does the model ask for the missing policy, or does it fill in a plausible deadline?

## What breaks

RAG systems fail at specific, predictable points.

Start with chunking. Split a table between the column headers and the row you need. Now retrieve just the row. Does “90 days” refer to a refund, a cancellation or an appeal?

Even with good chunks, semantic mismatch degrades results. Top-K similarity search returns chunks that are thematically similar but semantically irrelevant. The embedding captures topic proximity, not answer relevance. You retrieve paragraphs that share keywords but do not actually answer the question.

Even if the excerpt makes it into the prompt, [position can affect accuracy](https://arxiv.org/abs/2307.03172). Move the same clause from the beginning to the middle and [test the answer again](/blog/context-windows-are-not-free/).

## What works

Hybrid search (combining BM25 keyword retrieval with dense vector embeddings) [outperforms either approach alone](https://superlinked.com/vectorhub/articles/optimizing-rag-with-hybrid-search-reranking). IBM research found three-way retrieval (BM25 + dense vectors + sparse vectors) is optimal. Pure vector search misses exact keyword matches. Pure keyword search misses semantic relationships. Combining them catches both.

Reranking is the highest-leverage fix most teams skip. Standard embedding models compress each document into a single vector before you know the query: summarizing a book into one sentence. Cross-encoder rerankers evaluate the query and document together at query time, [reading the relevant pages with the question in mind](https://www.pinecone.io/learn/series/rag/rerankers/). The two-stage approach (fast embeddings to retrieve the top 100, then cross-encoder to pick the best 5-10) gets speed and precision.

But the unglamorous answer is data curation. [Simple RAG baselines often match complex pipelines](https://arxiv.org/abs/2506.03989) when the underlying data is clean. Teams over-engineer retrieval while ignoring data quality: multiple document versions, missing metadata, uncurated PDFs, outdated content mixed with current. The retrieval layer cannot fix what the data layer broke.

## The real question

Stanford researchers [tested](https://dho.stanford.edu/wp-content/uploads/Legal_RAG_Hallucinations.pdf) RAG-powered legal research tools from LexisNexis and Thomson Reuters, products built specifically to ground responses in real case law. They [hallucinated 17-33% of the time](https://law.stanford.edu/publications/hallucination-free-assessing-the-reliability-of-leading-ai-legal-research-tools/). These are not toy demos. These are products from the two largest legal research companies, with access to their own proprietary document collections. RAG did not eliminate hallucination. It redistributed it.

Gartner [predicts](https://www.gartner.com/en/newsroom/press-releases/2025-02-26-lack-of-ai-ready-data-puts-ai-projects-at-risk) that organizations will abandon 60% of AI projects unsupported by AI-ready data through 2026. RAG is not a solution. It is a tradeoff: you exchange the cost of fine-tuning or long context for the cost of maintaining a retrieval pipeline. That pipeline has all the problems of any data pipeline: schema drift, ownership gaps, quality degradation over time. Most RAG failures are not retrieval failures. They are data failures wearing a retrieval costume.

## Would better data fix this?

Whether the failure rate is a RAG problem or a data quality problem. If most failures trace back to ingestion rather than retrieval, the entire framing of "RAG improvement" is misdirected. The research points this way, but the industry keeps investing in better retrieval rather than better data curation. I do not know if this is because retrieval is easier to improve or because teams genuinely believe retrieval is the bottleneck.

The Stanford legal tools are particularly telling. These vendors have the data. They control the corpus. They still hallucinate 17-33% of the time. If RAG fails even when the data is good and the vendor controls the pipeline, the problem may be deeper than data quality alone.

---

The interesting thing about the bereavement fare is that the right policy was on the airline’s website. I want to know whether the exact sentence that rules out retroactive claims made it into the answer.

Before you add another embedding model, another reranker, another retrieval strategy: is the correct, current answer even in your documents? And if it is, does your system know how to find it?
