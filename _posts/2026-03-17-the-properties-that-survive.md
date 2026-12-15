---
sitemap: false
last_modified_at: 2026-12-13
correction: "The relational model dates to 1970 and SEQUEL to 1974. Atomicity is a transaction guarantee, and it cannot establish whether the input was true."
layout: post
title: "The Properties That Survive"
seo_title: "The Properties That Survive: Durable AI Infrastructure"
date: 2026-03-17
category: "properties-series"
description: "A database can commit a transaction perfectly and still record the wrong answer. Four questions for teams rebuilding AI infrastructure."
series: "the-properties-that-survive"
tags: [architecture, data, reversibility]
image:
  path: /assets/images/og/blog-the-properties-that-survive.png
  width: 1200
  height: 630
  alt: "The Properties That Survive"
---

In August 1988, the United States government published [FIPS 146](https://en.wikipedia.org/wiki/Government_Open_Systems_Interconnection_Profile), mandating that all federal agencies purchase networking equipment compliant with OSI protocols. Several allied governments issued comparable mandates. The International Organization for Standardization had spent over a decade designing a comprehensive seven-layer networking model that was more rigorous, more formally specified, and more theoretically complete than anything TCP/IP offered.

TCP/IP, the protocol that DARPA researchers had built over the preceding decade, the one already running the actual internet, had none of these advantages. It was messy, underspecified, and built by people who [prioritized working code](https://dl.acm.org/doi/10.1145/52324.52336) over comprehensive standards.

TCP/IP [won anyway](https://www.rfc-editor.org/rfc/rfc1122). What looked like the wrong protocol on paper met a decisive criterion. People could already use it to talk to one another.

OSI was better specified. TCP/IP was better at surviving.

## The AI infrastructure bubble

Hundreds of billions of dollars are flowing into AI infrastructure right now: GPU clusters, model training pipelines, vector databases, agent frameworks. Most of it is optimized for the current paradigm: transformer architectures, embedding-based retrieval, prompt engineering patterns.

The paradigm always shifts. And most of what gets built for a specific paradigm dies with it.

Even a successful tool can lose the job you picked it for. A team can move a batch pipeline from MapReduce to Spark and still need to answer a familiar question. Did a job that failed halfway through leave the destination table safe to read?

Gartner [predicts](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027) over 40% of agentic AI projects will be scrapped by 2027. These are the companies building GOSIP.

The question is what to build instead.

## What survives

DNS, SQL, Unix, HTTP and TCP/IP all predate the current wave of AI. Each still does useful work in systems that would have been hard to imagine when it appeared.

[Last week’s booking example](/blog/building-for-tomorrow/) gives us a way to ask why. What do we still have to guarantee when we replace a piece of the system?

## The four properties

**Ground truth.** Consider a refund recorded against the wrong booking. Every table can agree on the amount. The entry still belongs to somebody else.

A transactional engine such as Postgres can [commit the debit and credit together](https://www.postgresql.org/docs/current/tutorial-transactions.html) or roll both back. That’s atomicity. SQL gives us a language to express the updates. Neither guarantee can tell us which booking the customer meant. For that we need a link to the original request.

The AI systems that will survive the next paradigm shift are the ones where the data means what it says, regardless of which model is reading it.

**Provenance.** When a model hallucinates, which training data contributed? When an agent makes a bad decision, what was the reasoning chain? The companies deploying AI without [audit trails and lineage tracking](/blog/the-metadata-control-plane/) are building SOAP: stateful, opaque, and untraceable.

The survivors make it possible to trace how you got here. HTTP's stateless model means every request carries its own context. TCP/IP's layered architecture lets you trace a packet from application to wire. DNS's hierarchical delegation traces authority from root to leaf. The casualties buried provenance in stateful sessions, opaque middleware, and batch job chains where tracing a failure meant reconstructing invisible state across a distributed cluster.

AI infrastructure that cannot trace a decision back to its source will not survive regulation, will not survive debugging, and will not survive the next architecture.

**Contracts.** An LLM endpoint can keep accepting the same request while a model update changes how it handles an ambiguous refund. A test that checks the HTTP status will happily pass.

The survivors define stable interfaces that implementations can change behind. SQL is a contract: you declare what you want, not how to get it. The query optimizer can improve across decades without changing your application. POSIX is a contract: applications write to the standard, not to the kernel. The S3 API became so stable that competitors implement it (Cloudflare R2, Backblaze B2, MinIO) because the [contract is more valuable](https://www.architecting.it/blog/object-storage-standardising-on-the-s3-api/) than any implementation behind it. CORBA's contracts broke between revisions. Hadoop's Java API coupled applications to a specific framework version. Without stable contracts, every upgrade is a migration.

The AI infrastructure that survives will have contracts that mean the same thing regardless of which model sits behind them.

**Reversibility.** The companies shipping AI without a path back are betting that their first deployment will be their best. It will not be. The deployments that work build rollback first: shadow deployment, automatic pullback, circuit breakers.

The survivors can evolve without destroying what came before. HTTP/3 replaced TCP with QUIC while maintaining backward compatibility through [protocol negotiation](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Evolution_of_HTTP). DNS added [extension mechanisms](https://en.wikipedia.org/wiki/Extension_Mechanisms_for_DNS) that older resolvers simply ignore. Flash had no fallback. When Steve Jobs published ["Thoughts on Flash"](https://en.wikipedia.org/wiki/Thoughts_on_Flash) in 2010, Flash could not degrade gracefully: you either had the plugin or you got nothing. HTML5 rendered everywhere. The survivors gave you a path back. The casualties burned the bridge.

A rollback plan earns its keep on the first bad release.

## Pattern versus property

The distinction matters at every layer. GPT-4 is a pattern. It will be replaced, probably soon. RAG pipelines are patterns. Prompt engineering is a pattern. The data quality infrastructure that feeds those systems, the audit trails that trace their decisions, the contracts that define what the data means, the rollback mechanisms that recover from failures — those are properties. This is the distinction from [Building for Tomorrow](/blog/building-for-tomorrow/): patterns are implementation choices that should change as technology evolves; properties are the load-bearing decisions everything else depends on. The agentic AI projects being scrapped are mostly projects that invested in patterns while ignoring properties. The companies that separate the two now will swap models, architectures, and paradigms without starting over. The companies that do not will be starting over every time the model changes.

## What would the fifth property be?

Whether four properties are enough. Ground truth, provenance, contracts, reversibility feel right as a taxonomy. But they are extracted from historical analysis, not derived from first principles. Composability (Unix's philosophy of small tools connected by pipes) is hard to classify under any of the four. Simplicity might be a fifth property or it might be a prerequisite for the other four.

Whether the Lindy Effect is descriptive or prescriptive. Nassim Taleb [argues](https://en.wikipedia.org/wiki/Lindy_effect) that the longer a non-perishable thing has survived, the longer it will survive. SQL’s predecessor [SEQUEL appeared in 1974](https://research.ibm.com/publications/sequel-a-struciured-english-query-language), fifty-two years ago. TCP/IP has over forty. The Lindy Effect tells you what to bet on. It does not tell you what to build. Something has to be new before it can be old.

Which parts of today’s AI systems will still be running in 2060? My bet is that we’ll still need a way to trace a refund back to the customer who requested it.

---

The OSI model was technically superior, formally specified, and backed by government mandates across seven countries. TCP/IP was messy, pragmatic, and built by researchers who shipped working code before they finished the specification.

OSI implemented a pattern: a comprehensive model designed for a particular vision of how networking should work. TCP/IP embodied properties: layered abstraction, explicit contracts at each boundary, backward compatibility across every version.

The pattern lost. The properties survived. The same bet is being placed right now, at much larger scale, across AI infrastructure. Most of it is pattern.
