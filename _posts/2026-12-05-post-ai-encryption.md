---
layout: post
title: "Post-AI Encryption"
date: 2026-12-05
category: "architecture"
description: "For a decade, post-quantum cryptography ran on a quantum-hardware schedule. This week's government and industry statements moved it onto a math schedule. Here is what is actually confirmed, why authentication moved up the queue, and what an engineering team can do this week."
series: "second-place"
tags: [cryptography, security, architecture, production]
---

For ten years, "post-quantum cryptography" was a hardware schedule. You checked in on qubit counts, read about error correction, and figured the real migration belonged to the 2030s.

This week, Cloudflare CEO Matthew Prince offered a better name for what is happening now ([quoted by Simon Willison](https://simonwillison.net/2026/Dec/3/matthew-prince/)): "post-AI." His summary of the week was blunt. "Yes, we were briefed on something. Yes, it's a big deal. No, we can't give you all the details yet."

When the details are behind a briefing door, rumors fill the space fast. It helps to separate what is on the record from what is not, and then focus on the moves that pay off either way.

## What is confirmed, and what is noise

On December 2, the Office of the National Cyber Director, the NSA, and CISA issued a [joint statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) saying U.S. AI companies privately disclosed discoveries that "impact the security of some cryptography currently in use." Their current assessment, made in consultation with those companies, is that recent advances "do not present an immediate and widespread threat to that cryptography." They named no algorithm.

The same day, [nine major technology companies](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, and Oracle) backed the government's call to move to NIST post-quantum cryptography standards "as soon as possible."

That is the confirmed record. Newsletter claims naming specific broken elliptic curves, or conflating the government alert with separately published theoretical papers on lattice cryptography, outran the primary statements. Treat unverified specifics as noise.

## Why authentication just moved up the queue

The sharpest operational shift this week came from [Cloudflare](https://blog.cloudflare.com/project-quantum-leap/), which pulled its full post-quantum deadline forward from 2029 to 2027.

Until now, post-quantum migration had a clean two-step order. Key exchange (encrypting traffic in transit) came first, because an attacker can record ciphertext today and decrypt it years later. Authentication (TLS certificates, signed tokens, SSH keys) could wait, because breaking an authentication algorithm in the future does not forge a login that already happened yesterday.

Cloudflare explained why that sequence broke: "AI-accelerated research changed that, and replacing all systems across the Internet could take years." Key exchange already has a cheap hedge in hybrid handshakes. [Tailscale v1.106](https://tailscale.com/blog/pqc-key-exchange), shipped the day after the advisory, adds an ephemeral ML-KEM-768 step alongside standard WireGuard, so recorded traffic stays safe as long as either classical WireGuard or ML-KEM-768 holds.

Authentication has no equally cheap drop-in. As [Vercel noted in its response](https://vercel.com/blog/vercels-response-to-the-nsa-guidance-on-post-quantum-cryptography), no publicly trusted post-quantum TLS certificates exist yet (broader availability is expected in 2027), and post-quantum signatures like ML-DSA are significantly larger than classical ones. That is why infrastructure vendors are moving on certificates, OIDC tokens, and SSH now rather than waiting.

## What actually changes this week

If you run a startup stack, this is not a reason to rip out working authentication on Monday morning. It is a reason to do three boring things well.

**Inventory before you change anything.** [Sourcegraph's November 30 guide](https://sourcegraph.com/blog/find-and-migrate-rsa-across-your-codebase) states the baseline clearly: "RSA is not broken," and "uses RSA" is not a migration plan. Search your repositories for static `TLS_RSA_WITH_*` cipher suites (which lack forward secrecy), explicit `ssl_ciphers` lists, `ssh-rsa` overrides, and application key generation. Then check what your live load balancers, proxies, and databases actually negotiate.

**Take the free hybrid key-exchange wins.** Outgoing TLS depends on both your runtime and the service you call. Vercel flagged that Node.js 22 and 24 already support post-quantum TLS for outgoing connections, while Node.js 20 and older need an upgrade. If you run Tailscale, upgrading nodes to v1.106 turns on hybrid ML-KEM-768 automatically with fallback to older clients.

**Separate symmetric from asymmetric tokens.** Internal JWTs signed with shared symmetric keys are not affected by this guidance, as Vercel pointed out, and do not need to change. Spend your time on asymmetrically signed tokens (OIDC, service-to-service auth), SSH keys, and certificates, where the real goal is crypto agility: being able to rotate algorithms cleanly when standards and certificate authorities land.

## What I am still figuring out

**How to size the work without seeing the threat.** As I wrote [earlier this week](/blog/the-supervisor-was-supposed-to-be-smarter/), this alert comes with no public proof or benchmark an operator can inspect. Taking cheap, safe-either-way upgrades is easy. Deciding how much product roadmap to trade for harder authentication work is not.

**How much of a startup's real exposure sits inside vendors.** Hyperscalers and edge networks can build internal post-quantum certificate authorities and roll out custom token formats. Most startups inherit their cryptography from managed databases, cloud load balancers, identity providers, and language standard libraries. Auditing our own repos only covers the piece we wrote.

**Whether this is one migration or a permanent habit.** Moving from RSA and elliptic curves to NIST's post-quantum standards is the clear move today. If AI models keep speeding up mathematical research, cryptography may stop being a set-it-and-forget-it layer and become something we rotate on a regular schedule.

---

For a decade, post-quantum cryptography felt like a calendar item tied to refrigerators full of qubits. Calling it "post-AI" fixes the mental model. You do not need to panic on Monday morning. You do need to know where your keys live, take the hybrid upgrades that are already free, and stop assuming the math underneath your stack will sit still for another ten years.
