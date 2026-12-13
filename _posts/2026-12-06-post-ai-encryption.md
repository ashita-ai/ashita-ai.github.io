---
layout: post
title: "Post-AI Encryption"
seo_title: "Post-AI Encryption: Post-Quantum Cryptography on a Math Clock"
date: 2026-12-06
category: "architecture"
description: "Post-quantum cryptography just moved from a hardware clock to a math clock. Chrome's P-256 cutoff and the NSA advisory show which keys to rotate first."
series: "second-place"
tags: [cryptography, security, architecture, production]
image:
  path: /assets/images/og/blog-post-ai-encryption.png
  width: 1200
  height: 630
  alt: "Post-AI Encryption"
related_guides:
  - slug: cryptography
    title: "Cryptography by the Numbers"
    prompt: "Compare P-256, RSA-3072, and ML-KEM key sizes, handshake overhead, and post-quantum TLS certs."
---

For ten years, "post-quantum cryptography" was a hardware schedule. You checked in on qubit counts, read about error correction, and figured the real migration belonged to the 2030s.

This week, Cloudflare CEO Matthew Prince offered a catchier name for what is happening now ([quoted by Simon Willison](https://simonwillison.net/2026/Dec/3/matthew-prince/)): "post-AI." His summary of the week was blunt. "Yes, we were briefed on something. Yes, it's a big deal. No, we can't give you all the details yet."

The phrase fixes the mental model for the schedule, and it is sloppy as cryptography. "Post-quantum" names a concrete threat model: algorithms built to resist quantum computers. There is no mathematical category called "post-AI." NIST's post-quantum standards are not immune to AI-assisted math research either. What changed this week is not the hardness assumption. It is the clock.

When the details stay behind a briefing door, rumors and skepticism fill the gap equally fast. It helps to separate what is on the official record, what concrete operational signals already point to, and what moves pay off either way.

## What is confirmed, what is inferred, and what is noise

On December 2, the Office of the National Cyber Director, the NSA, and CISA issued a [joint statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) saying U.S. AI companies privately disclosed discoveries that "impact the security of some cryptography currently in use." Their current assessment, made in consultation with those companies, is that recent advances "do not present an immediate and widespread threat to that cryptography." That statement named no algorithm.

The same day, [nine major technology companies](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, and Oracle) backed the government's call to move to NIST post-quantum cryptography standards "as soon as possible."

Two more concrete signals landed right beside those press releases.

First, the NSA's accompanying advisory, *Immediate Actions to Push Toward Post-Quantum* ([archived PDF](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)), told operators to inventory algorithms outside CNSA 1.0 and 2.0, explicitly calling out "DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography," while treating RSA-3072 and P-384 (and legacy RSA-2048 where required) as acceptable interim base sizes for roots.

Second, on December 3, the [Chrome Security Team announced](https://blog.google/security/keeping-https-connections-safe-in-chrome/) that starting March 15, 2027, Chrome will stop trusting Certification Authority (CA) keys using ECDSA P-256 (`secp256r1`), displaying a full-page error for chains anchored to one. Chrome also strongly encouraged site operators to move server keys off P-256 and adopt hybrid `X25519MLKEM768` key agreement.

Reading the NSA advisory's exclusions directly, cryptography engineer [Filippo Valsorda](https://words.filippo.io/nsa-advisory/) noted the clearest operational inference: 256-bit elliptic curves (P-256 and Curve25519/Ed25519) look like the likely target of a classical weakening, while RSA-3072 and P-384 remain interim stopgaps on the way to ML-KEM and ML-DSA. That is still an inference, not a published proof. Cryptanalytic breaks are self-verifying when released, and until a paper appears, nobody outside the briefing room knows whether the advance shaves a margin or cuts much deeper.

What *is* clearly noise is conflating those undisclosed briefings with Anthropic's separate November 30 papers on structured module lattices. The independent [Cryptography Incident Review Group (CIRG)](https://cirg.org/statements/1/) reviewed those lattice findings and concluded that, applied to NIST's ML-KEM and ML-DSA standards, the new quantum algorithm is "galactic" in computational scale and poses no practical threat to deployed systems.

## Why authentication just moved up the queue

The sharpest infrastructure shift came from [Cloudflare](https://blog.cloudflare.com/project-quantum-leap/), which pulled its full post-quantum deadline forward from 2029 to 2027.

Until now, post-quantum migration had a clean two-step order. Key exchange (encrypting traffic in transit) came first, because an attacker can record ciphertext today and decrypt it years later. Authentication (TLS certificates, signed tokens, SSH keys) could wait, because breaking an authentication algorithm in the future does not forge a login that already happened yesterday.

Cloudflare explained why that sequence broke: "AI-accelerated research changed that, and replacing all systems across the Internet could take years." Key exchange already has a cheap hedge in hybrid handshakes. [Tailscale v1.106](https://tailscale.com/blog/pqc-key-exchange), shipped the day after the advisory, adds an ephemeral ML-KEM-768 step alongside standard WireGuard, so recorded traffic stays safe as long as either classical WireGuard or ML-KEM-768 holds.

Authentication has no equally cheap drop-in. As [Vercel noted in its response](https://vercel.com/blog/vercels-response-to-the-nsa-guidance-on-post-quantum-cryptography), no publicly trusted post-quantum TLS certificates exist yet (broader availability is expected in 2027, via mechanisms like Merkle Tree Certificates), and post-quantum signatures like ML-DSA are significantly larger than classical ones. Add Chrome's March 15, 2027 P-256 CA cutoff, and certificate chains are no longer a 2030 roadmap item.

## What actually changes this week

If you run a startup stack, this is not a reason to rip out working authentication or ship custom cryptography on Monday morning. Rushed migrations introduce implementation bugs faster than theoretical math breaks production. It is a reason to do three boring things well.

**Inventory curves and chains, not just legacy RSA.** [Sourcegraph's November 30 guide](https://sourcegraph.com/blog/find-and-migrate-rsa-across-your-codebase) states the baseline clearly: "RSA is not broken," and "uses RSA" is not a migration plan. Search your repositories for static `TLS_RSA_WITH_*` cipher suites (which lack forward secrecy), explicit `ssl_ciphers` lists, `ssh-rsa` overrides, and application key generation. Then go one step further than an RSA audit: check whether any of your TLS certificate chains rely on an ECDSA P-256 CA ahead of Chrome's March 15, 2027 deadline, inventory P-256 and Ed25519 keys across private PKI and SSH, and check what your live load balancers, proxies, and databases actually negotiate. Where ML-DSA is not yet supported, P-384 or RSA-3072 is the interim bridge the NSA and Chrome both point to.

**Take the free hybrid key-exchange wins.** Outgoing TLS depends on both your runtime and the service you call. Vercel flagged that current patched releases of Node.js 22 and 24 support `X25519MLKEM768` for outgoing connections (earlier 22 and 24 releases needed patch updates, and Node.js 20 and older need an upgrade). If you run Tailscale, upgrading nodes to v1.106 turns on hybrid ML-KEM-768 automatically with fallback to older clients.

**Separate symmetric from asymmetric auth, and favor clean rotation over "crypto agility."** Internal JWTs signed with shared symmetric keys are not affected by this guidance, as Vercel pointed out, and do not need emergency changes. That is not a reason to move asymmetric tokens back to shared secrets, which widen blast radius whenever a verifier leaks. Spend your time on asymmetrically signed tokens (OIDC, service-to-service auth), SSH keys, and certificates. Resist building generic, dynamically negotiable algorithm-swapping layers, which have a long history of causing downgrade bugs. The better goal is boring, automated, short-lived credential rotation so a clean versioned cutover is routine when standards and certificate authorities land.

## What I am still figuring out

**How to size the work without seeing the proof.** As I wrote [earlier this week](/blog/the-supervisor-was-supposed-to-be-smarter/), this alert comes with no public proof or benchmark an operator can inspect. Taking cheap, safe-either-way upgrades is easy. Balancing the convergence of agencies, browser vendors, and trusted cryptographers against the healthy skepticism owed to closed briefings is harder, especially when authentication work competes with product roadmap.

**How much of a startup's real exposure sits inside vendors.** Hyperscalers and edge networks can build internal post-quantum certificate authorities and roll out custom token formats. Most startups inherit their cryptography from managed databases, cloud load balancers, identity providers, and language standard libraries. Auditing our own repos only covers the piece we wrote.

**Whether NIST's new standards stay ahead of the same math.** Moving from classical curves and RSA to ML-KEM and ML-DSA is the clear move today. Anthropic's lattice papers were also a quiet reminder that AI-assisted math is pointing at post-quantum constructions too. If models keep speeding up mathematical research, cryptography may stop being a set-it-and-forget-it layer and become something we rotate on a regular schedule.

---

For a decade, post-quantum cryptography felt like a calendar item tied to refrigerators full of qubits. Calling it "post-AI" is loose as cryptography, and useful as a reminder that the schedule is now math, not just hardware. You do not need to panic on Monday morning. Check your certificate chains for P-256 before March 2027, take the hybrid key-exchange upgrades that are already free, make key rotation routine, and stop assuming the math underneath your stack will sit still for another ten years.
