---
sitemap: false
last_modified_at: 2026-12-13
correction: "I conflated container dimensions with corner fittings, overstated POSIX and Stripe compatibility, and incorrectly said model snapshots came after the API launch. Compatible AI endpoints already exist."
layout: post
title: "Contracts as Infrastructure"
seo_title: "Contracts as Infrastructure: Data and API Contracts for AI"
date: 2026-04-07
category: "properties-series"
description: "Container sizes changed. So did the ships. What had to stay compatible, and what can API designers learn from the answer?"
series: "the-properties-that-survive"
tags: [architecture, data, governance]
image:
  path: /assets/images/og/blog-contracts-as-infrastructure.png
  width: 1200
  height: 630
  alt: "Contracts as Infrastructure"
---

On April 26, 1956, a converted World War II tanker named the Ideal X sailed from Newark, New Jersey to Houston, Texas carrying 58 aluminum truck bodies on a specially constructed spar deck. Loading loose cargo onto a medium-sized ship cost [$5.83 per ton](https://press.princeton.edu/books/paperback/9780691170817/the-box). Loading the Ideal X cost 15.8 cents per ton. A 97% reduction.

Malcom McLean, the North Carolina trucking magnate behind the Ideal X, understood that the value was not in the container itself. It was in the system: containers, ships, trucks, and cranes all agreeing on the same dimensions and fittings. He [released his patents royalty-free](https://en.wikipedia.org/wiki/Malcom_McLean) to the International Organization for Standardization. He chose industry-wide adoption over proprietary control.

The standards divided the job. [ISO 668](https://www.iso.org/standard/76912.html) covers container dimensions and ratings. [ISO 1161](https://www.iso.org/standard/86404.html) covers the fittings a crane grabs. ISO 668 has gone through several editions since 1968. The achievement was keeping equipment from different manufacturers working together as the standards evolved.

The contract is the thing that survives. The implementations behind it are supposed to change.

## The pattern

The infrastructure that outlasts its era shares a structural property: a stable interface that implementations can change behind.

[USB 1.0](https://en.wikipedia.org/wiki/USB) was released in 1996 by a consortium of seven companies (Compaq, DEC, IBM, Intel, Microsoft, NEC, and Nortel) to replace serial ports, parallel ports, PS/2 connectors, and game ports. The contract was the physical connector, the electrical signaling protocol, and the enumeration handshake. Behind that contract, data rates went from 1.5 Mbps to 80 Gbps: a 53,000x improvement. Power delivery went from 2.5W to 240W. The devices connected went from keyboards to external GPUs. The contract survived.

POSIX gives applications a common set of operating system interfaces. Implementations can have a family resemblance. Apple’s [description of Darwin](https://developer.apple.com/library/archive/documentation/Darwin/Conceptual/KernelProgramming/Architecture/Architecture.html) documents its BSD heritage. A program using the shared interface needn’t know how many lines of kernel code the systems have in common.

[Stripe pins an API version](https://docs.stripe.com/api/versioning) for requests that don’t specify one. [Upgrading](https://docs.stripe.com/upgrades) can involve breaking changes. The useful promise is that the merchant can test the change before switching over.

The AWS S3 API, [launched in 2006](https://en.wikipedia.org/wiki/Amazon_S3), became so stable that competitors chose to implement it rather than fight it. Cloudflare R2, Backblaze B2, MinIO, and [over 40 S3-compatible providers](https://rclone.org/s3/) all speak S3. The contract is more valuable than any individual implementation behind it.

## What breaks

The Mars Climate Orbiter offers the clearest example of a contract violation. The Software Interface Specification said: this value is in newton-seconds. Lockheed Martin's ground software [output pound-force seconds](https://en.wikipedia.org/wiki/Mars_Climate_Orbiter). NASA's trajectory software trusted the contract and did not validate the data. The error accumulated silently over 10 to 14 thruster firings across 9.5 months, shifting the trajectory by 20 m/s. The spacecraft arrived at 57 km altitude instead of 226 km and was destroyed. Cost: [$327.6 million](https://nssdc.gsfc.nasa.gov/nmc/spacecraft/display.action?id=1998-073A). One side of the interface violated the contract. Nobody checked.

Twitter broke its API contract in [February 2023](https://techcrunch.com/2023/02/01/twitter-to-end-free-access-to-its-api/), discontinuing free access with roughly 30 days notice. Thousands of bots went dark, student projects broke, researchers lost data access. Google breaks contracts so routinely that "[Killed by Google](https://killedbygoogle.com/)" tracks 299 discontinued products. TechCrunch's headline when Stadia shut down: "[Stadia died because no one trusts Google](https://techcrunch.com/2022/10/01/stadia-died-because-no-one-trusts-google/)." The contract is the thing that makes infrastructure reliable. Break the contract, lose the ecosystem.

Jon Postel formulated the [robustness principle](https://en.wikipedia.org/wiki/Robustness_principle) for the early Internet: "Be conservative in what you do, be liberal in what you accept from others." It sounds pragmatic. It means: tolerate violations of the interface specification. In 2023, [RFC 9413](https://datatracker.ietf.org/doc/html/rfc9413) formally argued that Postel's principle makes protocols less robust over time. Every bug you tolerate becomes a feature someone depends on. Every deviation you accept becomes part of the de facto contract. The explicit contract erodes, replaced by an implicit contract nobody can fully specify. Contracts work because they are enforced. Postel's Law teaches what happens when they are not.

## Where AI contracts fail

The interface between data producers and AI consumers is a contract: the schema, the value ranges, the semantic meaning of fields, the distribution of values. When any of these change without the consumer knowing, the system breaks.

Unity's ad-targeting algorithm ingested corrupted data from a single client in 2022 and lost an estimated [$110 million in revenue](https://www.datachecks.io/post/unity-technologies-110m-ad-targeting-error). The data contract (expected schema, expected value ranges, expected semantic meaning) was not enforced at the boundary. Apple made App Tracking Transparency mandatory in iOS 14.5, unilaterally changing the de facto data contract between its platform and the advertising ecosystem. Meta reported a [$10 billion revenue impact](https://appleinsider.com/articles/22/02/03/facebook-rebuilding-ad-platform-due-to-app-tracking-transparency-data-laws) for 2022. In each case, the failure was at the contract boundary. Not in the algorithm. Not in the infrastructure. At the interface.

In a chain of model calls, the request can keep working while the response changes enough to break the next step. A tool that expects a date in one particular format needs a test for that format.

OpenAI [launched the alias and the snapshot together](https://openai.com/index/introducing-chatgpt-and-whisper-apis/) in March 2023. Developers could use `gpt-3.5-turbo` to follow a moving target or pin `gpt-3.5-turbo-0301`. Pinning bought a window to test an upgrade. The [deprecation schedule](https://platform.openai.com/docs/deprecations) put a limit on that window.

This is why [data contracts](/blog/the-metadata-control-plane/) are not bureaucracy. They are the thing that separates infrastructure that survives from infrastructure that [constrains you for a decade](/blog/the-data-platform-decisions-that-haunt-you/).

## What survives

The AI infrastructure that survives will define stable interfaces that implementations can change behind. The model behind the contract will be replaced. The embedding architecture will be replaced. The agent framework will be replaced. The contract, if it is well-designed, will not.

The infrastructure that survives will look like schema registries done right: explicit agreements about data interfaces where consumers register dependencies, producers see who depends on them, and breaking changes require acknowledgment before they proceed. Schema registries promised this but never delivered, because they validated structure without coordinating change.

The shipping container did not standardize ships. It standardized the interface between ships, trucks, and cranes. The contract freed everything behind it to evolve independently. AI infrastructure needs the same: stable boundaries that let the components behind them change without breaking everything downstream.

This is the problem [Tessera](/projects/tessera/) exists to solve. When I was running data pipelines at scale, the most expensive failures were always contract violations: someone upstream dropped a column, changed a type, or redefined what a field meant without telling anyone downstream. The pipeline did not crash. It produced wrong numbers, quietly, for days. Tessera makes schema relationships into dependency relationships — consumers register, producers see who depends on them, breaking changes require acknowledgment.

One test of an interface is whether a competitor implements it. S3 passes that test. So does part of the OpenAI API. [vLLM serves compatible endpoints](https://docs.vllm.ai/en/v0.35.0/serving/online_serving/openai_compatible_server/) that let a client send familiar requests to a different model. Now run the same date test against both models. Wire compatibility buys you the chance to try the swap.

## What a stable interface might cost

Whether contracts and innovation are in tension. Stable contracts enable independent evolution behind the interface, but they also constrain what the interface can express. The S3 API is stable, but it cannot express operations that were not imagined in 2006. At some point, the contract itself becomes the bottleneck. Knowing when to evolve a contract versus when to honor it is a judgment call that no framework resolves.

Whether AI systems can even have stable contracts. A traditional API contract specifies inputs and outputs deterministically. An LLM contract is probabilistic: the same input may produce different outputs. Contracts for probabilistic systems may require fundamentally different primitives than contracts for deterministic ones.

---

A shipping company can replace a crane without asking every customer to replace their containers. That’s a useful ambition for a data team about to replace a model.

[Ground truth](/blog/ground-truth-as-foundation/) establishes the foundation. [Provenance](/blog/the-provenance-imperative/) traces the chain. Contracts enforce the boundaries. The AI contracts that matter will outlast every model they were designed for.
