---
layout: post
title: "The Implicit Operator"
seo_title: "The Implicit Operator: Designing APIs for AI Agents"
date: 2026-05-07
category: "architecture"
description: "The request timed out. A human would check whether the order went through before trying again. Where does that judgment live in an API?"
tags: [agents, architecture, reversibility]
image:
  path: /assets/images/og/blog-the-implicit-operator.png
  width: 1200
  height: 630
  alt: "The Implicit Operator"
related_guides:
  - slug: consensus
    title: "Consensus by the Numbers"
    prompt: "Test fencing tokens and replicated state to see how systems survive retries and partial failures."
  - slug: queues
    title: "Queues by the Numbers"
    prompt: "Simulate retry storms across layers and test how hedged requests change tail latency."
---

On February 22, 2017, Brandur Leach published a [Stripe engineering post](https://stripe.com/blog/idempotency) explaining the company's `Idempotency-Key` header. He opened with the wire: "Networks are unreliable. We've all experienced trouble connecting to Wi-Fi, or had a phone call drop on us abruptly." The header itself had been live since at least [September 2015](https://docs.stripe.com/changelog/2015-09-03/reuse-idempotency-tokens-alter-error), tightening over time as Stripe caught more of the ways clients misused it.

The framing was about networks. The thing the network actually broke was older. Before the header, the implicit answer to "did the request succeed when the connection died?" was: the operator on the client side will figure it out. Read the response. Check the database. Don't double-charge the customer. The header existed because the operator had been doing that work, and the API was admitting that the contract had been carrying a person it couldn't see.

The unstated participant in most APIs is a competent, attentive human. The wire does what the wire documents. The operator does the rest.

## The pattern

Most public APIs are designed around things they don't say. The 504 is for a human to investigate. The 409 is for a human to resolve. The "operation succeeded but didn't return an ID" is for someone to grep the logs. The pricing page is for someone to read before submitting the query. The `--force` flag is for fingers to type with deliberation. The contract was always shorter than the practice it described, and whoever sat at the keyboard filled the gap.

This worked when keyboards had people behind them, and when the volume was low enough that the operator could stay in the loop. When a senior engineer misreads a 409, one customer suffers and the engineer learns. When the same misread runs in a quarterly deploy script, the radius is small. When it runs at machine speed against a public API, the radius is the company.

## What the operator was doing

The list is short, and most of it has been hiding in plain sight.

**Knowing whether a retry is safe.** Network ambiguity has existed since the first packet was lost. The pre-2015 answer was: the operator notices, reads the response, decides whether to call again. This is what the [`Idempotency-Key`](https://stripe.com/blog/idempotency) put into the wire — first at Stripe in 2015, now at PayPal, Square, GitHub, AWS, and most production payment APIs. Eleven years of diffusion to standardize one header for one verb.

**Previewing the change before applying it.** When [HashiCorp announced Terraform](https://www.hashicorp.com/en/blog/terraform-announcement) on July 28, 2014, the central feature was the section titled *Safely Iterating with Execution Plans*, more than the configuration language itself: "Execution plans show you what changes Terraform plans on making to your infrastructure." The plan was the operator's eyeball before commit, made into a separate verb. Without it, an `apply` was a person reading the configuration file and trusting their reading. With it, the trust moved into the wire.

**Reading the error.** Before [RFC 7807, *Problem Details for HTTP APIs*](https://datatracker.ietf.org/doc/html/rfc7807) (March 2016) and gRPC's [`google.rpc.Status`](https://grpc.io/docs/guides/status-codes/) error model, "what went wrong" was a string for a human to read. If the human couldn't, they paged someone who could. RFC 7807 made the error a machine-readable document with a `type`, a `title`, and a `detail`. gRPC made it a `code`, a `message`, and a `details` array of typed structured payloads. The shift was small in code and large in meaning: the recipient was no longer assumed to be a person.

**Knowing what something costs before doing it.** [BigQuery's `dryRun`](https://cloud.google.com/bigquery/docs/running-queries#dry-run) returns the bytes a query would scan without executing it, and the run itself is free. The operator's intuition ("this query touches a year of data, it'll cost something") became a preflight call the API answers directly. Most APIs still do not have this. The implicit operator is still expected to know.

**Confirming an irreversible operation.** GNU coreutils added `--preserve-root` to `rm` in [version 6.0](https://lists.gnu.org/archive/html/info-gnu/2006-08/msg00006.html) (August 2006), and within two years it had become [the default](https://www.gnu.org/software/coreutils/manual/html_node/Treating-_002f-specially.html): `rm` now refuses to operate on `/` unless explicitly told otherwise. The behavior change was small. The reasoning was structural. Trusting that no one would ever type `rm -rf /` had failed often enough that the program now had to ask. AWS S3 MFA Delete, GitHub's typed-repo-name confirmation dialog, every dialog asking you to retype the resource name to proceed — same pattern. The operator's deliberation became a token in the protocol.

Each of these was somebody noticing that the operator could no longer carry the weight, and putting the missing weight into the wire.

## Where the operator was already failing

The "competent, attentive operator" was a useful fiction. The historical record is worse than the fiction allowed.

On August 1, 2012, [Knight Capital](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf) deployed new code to seven of eight servers handling its Retail Liquidity Program. The deploy reused a flag previously used by a dormant function called Power Peg. On the eighth server, the old Power Peg code was still installed. Production traffic hit it. Within forty-five minutes, while attempting to fill 212 small retail orders, Knight's routing system sent more than 4 million executions into the market across 154 stocks for more than 397 million shares. The firm ended the morning with a $3.5 billion long position, a $3.15 billion short position, and a loss the SEC's order documented at over $460 million. The implicit operator (the deploy engineer supposed to notice the eighth server had not been updated, the runbook supposed to verify it, the monitoring supposed to flag the volume) failed at every layer. The contract said: deploy. It did not say: verify the deploy reached every server, or refuse to honor a flag whose previous owner was supposed to be dead.

Post-mortems usually label incidents like that a process failure or a deploy failure. They are also evidence that the implicit operator was unreliable long before agents showed up, even when volume was small and the engineers were senior.

## Why the diffusion is slow

None of these primitives are dramatic. Each one looks like an extra parameter, an extra header, or an extra verb. You pay the DX cost upfront while designing the API, and the benefit shows up only in incidents that don't happen at 3 a.m.

That counterfactual economics is why diffusion takes a decade per primitive. APIs without an idempotency story are easy to use until they aren't. APIs without a plan/apply split are fast to integrate until somebody wants to know what an `apply` is about to do. APIs that return strings instead of structured errors look human-friendly until a caller has to parse them. Version control, automated testing, and rollback mechanisms all paid the same upfront cost and waited the same decade for adoption.

## API layer versus substrate

The APIs that last (S3, Stripe, POSIX) progressively pull into the wire whatever proved too expensive to leave to the operator. The other half of the answer sits in the substrate below the API: transactional databases that can roll back a write, ephemeral environments that can be discarded, snapshot filesystems that turn destruction into a checkout.

I am still not sure how much of the API layer's job the substrate ends up eating. If every meaningful action runs in a discardable environment with a transactional record, in-band API primitives matter less; the leverage moves to making the blast radius cheap rather than making every call safe in advance. Either way, the operator is whatever residual practice has not yet been written down, and making distributed systems durable is the slow work of shrinking that residual one header or rollback primitive at a time.
