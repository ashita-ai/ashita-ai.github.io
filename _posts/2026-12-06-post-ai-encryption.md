---
layout: post
last_modified_at: 2026-12-31
correction_date: 2026-12-13
correction: "Chrome clarified on December 11 that locally trusted private PKIs fall outside its March 2027 change. I separated that policy from server key recommendations."
title: "Post-AI Encryption"
seo_title: "Post-AI Encryption: Post-Quantum Migration Timeline"
date: 2026-12-06
category: "architecture"
description: "Chrome clarified which P-256 certificate chains its March 2027 change affects. What can operators do while the underlying research remains private?"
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

The phrase fixes the mental model for the schedule, and it is sloppy as cryptography. "Post-quantum" names a concrete threat model: algorithms built to resist quantum computers. There is no mathematical category called "post-AI." NIST's post-quantum standards are not immune to AI-assisted math research either. What moved this week is the migration clock, not the underlying hardness assumption.

When the details stay behind a briefing door, rumors and skepticism fill the gap equally fast. It helps to separate what is on the official record, what concrete operational signals already point to, and what moves pay off either way.

## What is confirmed, what is inferred, and what is noise

On December 2, the Office of the National Cyber Director, the NSA, and CISA issued a [joint statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) saying U.S. AI companies privately disclosed discoveries that "impact the security of some cryptography currently in use." Their current assessment, made in consultation with those companies, is that recent advances "do not present an immediate and widespread threat to that cryptography." That statement named no algorithm.

The same day, [nine major technology companies](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, and Oracle) backed the government's call to move to NIST post-quantum cryptography standards "as soon as possible."

Two more concrete signals landed right beside those press releases.

First, the NSA's accompanying advisory, *Immediate Actions to Push Toward Post-Quantum* ([archived PDF](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)), told operators to inventory algorithms outside CNSA 1.0 and 2.0, explicitly calling out "DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography," while treating RSA-3072 and P-384 (and legacy RSA-2048 where required) as acceptable interim base sizes for roots.

Second, the [Chrome Security Team’s December 3 announcement, clarified December 11](https://blog.google/security/keeping-https-connections-safe-in-chrome/), says Chrome intends to stop trusting P-256 CA keys on March 15, 2027 in chains leading to a root in the Chrome Root Store. This includes affected intermediate CAs. Locally trusted private PKIs are outside this change. Moving the server’s own P-256 key is a separate recommendation.

Reading the NSA advisory's exclusions directly, cryptography engineer [Filippo Valsorda](https://words.filippo.io/nsa-advisory/) noted the clearest operational inference: 256-bit elliptic curves (P-256 and Curve25519/Ed25519) look like the likely target of a classical weakening, while RSA-3072 and P-384 remain interim stopgaps on the way to ML-KEM and ML-DSA. That is still an inference, not a published proof. Cryptanalytic breaks are self-verifying when released, and until a paper appears, nobody outside the briefing room knows whether the advance shaves a margin or cuts much deeper.

What *is* clearly noise is conflating those undisclosed briefings with Anthropic's separate November 30 papers on structured module lattices. The independent [Cryptography Incident Review Group (CIRG)](https://cirg.org/statements/1/) reviewed those lattice findings and concluded that, applied to NIST's ML-KEM and ML-DSA standards, the new quantum algorithm is "galactic" in computational scale and poses no practical threat to deployed systems.

## Why authentication just moved up the queue

The sharpest infrastructure shift came from [Cloudflare](https://blog.cloudflare.com/project-quantum-leap/), which pulled its full post-quantum deadline forward from 2029 to 2027.

Until now, post-quantum migration had a clean two-step order. Key exchange (encrypting traffic in transit) came first, because an attacker can record ciphertext today and decrypt it years later. Authentication (TLS certificates, signed tokens, SSH keys) could wait, because breaking an authentication algorithm in the future does not forge a login that already happened yesterday.

Cloudflare explained why that sequence broke: "AI-accelerated research changed that, and replacing all systems across the Internet could take years." Key exchange already has a cheap hedge in hybrid handshakes. [Tailscale v1.106](https://tailscale.com/blog/pqc-key-exchange), shipped the day after the advisory, adds an ephemeral ML-KEM-768 step alongside standard WireGuard, so recorded traffic stays safe as long as either classical WireGuard or ML-KEM-768 holds.

Authentication has no equally cheap drop-in. As [Vercel noted in its response](https://vercel.com/blog/vercels-response-to-the-nsa-guidance-on-post-quantum-cryptography), no publicly trusted post-quantum TLS certificates exist yet (broader availability is expected in 2027, via mechanisms like Merkle Tree Certificates), and post-quantum signatures like ML-DSA are significantly larger than classical ones. Add Chrome's March 15, 2027 P-256 CA cutoff, and certificate chains are no longer a 2030 roadmap item.

## What actually changes this week

If you run a startup stack, this is not a reason to rip out working authentication or ship custom cryptography on Monday morning. Rushed migrations introduce implementation bugs faster than theoretical math breaks production. It is a reason to do three boring things well.

**Check the certificates that actually serve traffic.** For the Chrome deadline, identify affected CA keys in public chains and ask the CA or hosting provider about replacement. Document the server key separately. Private PKI, SSH and token signing deserve their own review on their own schedules.

**Take the free hybrid key-exchange wins.** Outgoing TLS depends on both your runtime and the service you call. Vercel flagged that current patched releases of Node.js 22 and 24 support `X25519MLKEM768` for outgoing connections (earlier 22 and 24 releases needed patch updates, and Node.js 20 and older need an upgrade). If you run Tailscale, upgrading nodes to v1.106 turns on hybrid ML-KEM-768 automatically with fallback to older clients.

**Separate symmetric from asymmetric auth, and favor clean rotation over "crypto agility."** Internal JWTs signed with shared symmetric keys are not affected by this guidance, as Vercel pointed out, and do not need emergency changes. That is not a reason to move asymmetric tokens back to shared secrets, which widen blast radius whenever a verifier leaks. Spend your time on asymmetrically signed tokens (OIDC, service-to-service auth), SSH keys, and certificates. Resist building generic, dynamically negotiable algorithm-swapping layers, which have a long history of causing downgrade bugs. The better goal is boring, automated, short-lived credential rotation so a clean versioned cutover is routine when standards and certificate authorities land.

## Decisions before disclosure

**How to size the work without seeing the proof.** This alert comes with no public proof or benchmark an operator can inspect. Taking cheap, safe-either-way upgrades is easy. Balancing the convergence of agencies, browser vendors, and trusted cryptographers against the healthy skepticism owed to closed briefings is harder, especially when authentication work competes with product roadmap.

**How much of a startup's real exposure sits inside vendors.** Hyperscalers and edge networks can build internal post-quantum certificate authorities and roll out custom token formats. Most startups inherit their cryptography from managed databases, cloud load balancers, identity providers, and language standard libraries. Auditing our own repos only covers the piece we wrote.

**Whether NIST's new standards stay ahead of the same math.** Moving from classical curves and RSA to ML-KEM and ML-DSA is the clear move today. Anthropic's lattice papers were also a quiet reminder that AI-assisted math is pointing at post-quantum constructions too. If models keep speeding up mathematical research, cryptography may stop being a set-it-and-forget-it layer and become something we rotate on a regular schedule.

---

I can act on a published browser policy while waiting for the math. The date on my calendar belongs to a particular trust store. The questions about the underlying algorithms remain open.

## Update (December 30, 2026)

Two things became explicit on the public record after this post went up.

First, [Anthropic and OpenAI confirmed](https://www.anthropic.com/news/joint-statement-cryptography) that researchers at both labs independently found mathematical weaknesses in deployed public-key cryptography while testing unreleased models, and pulled their own post-quantum migrations forward into the first half of 2027.

Second, ODNI, ONCD, NSA, CISA, and NIST issued a [follow-up joint statement](https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography) putting the algorithm list directly into private-sector guidance and splitting it into two tiers. **DSA, deprecated Diffie-Hellman groups (IKE groups 22, 23, and 24), and elliptic curve pairing-based cryptography** are labeled "the most vulnerable" and flagged for immediate mitigation or compensating controls. **Prime-field elliptic curves other than P-384 or P-521** (explicitly naming `ECDH P-256`, `ECDSA P-256`, and `Ed25519`) are slated for accelerated transition.

The underlying assessment has not changed, and no public proof or paper has been released. The operational priorities in this post still hold, with one sharper edge: if you run pairing-based cryptography, DSA, or legacy Diffie-Hellman groups, those move ahead of `P-256` and `Ed25519` in the queue.

### Practical SSH and GitHub steps today

For most engineers, the fastest `Ed25519` exposure to clean up is SSH and GitHub. OpenSSH does not ship post-quantum user keys yet, so the interim move off `Ed25519` (and `P-256`) is `P-384` or `RSA-4096`, paired with hybrid post-quantum key exchange and 256-bit symmetric ciphers:

```bash
ssh-keygen -t ecdsa -b 384 -f ~/.ssh/id_ecdsa_p384
# or: ssh-keygen -t rsa -b 4096 -f ~/.ssh/id_rsa_4096
```

Watch out for a macOS trap: `/etc/ssh/crypto/apple.conf` prepends `KexAlgorithms ^ecdh-sha2-nistp256` and `Ciphers ^aes128-gcm@openssh.com,aes256-gcm@openssh.com`. Even on OpenSSH 10+, that silently prefers `P-256` on every host you do not explicitly override and negotiates 128-bit `aes128-gcm` instead of CNSA 2.0's 256-bit symmetric target. Override both `Host github.com` (strict PQ KEX plus GitHub's 3072-bit RSA host key, since its other host keys are `Ed25519` and `P-256`) and `Host *` (PQ-first with a `P-384`/`P-521` fallback for older servers, plus 256-bit ciphers) in `~/.ssh/config`:

```text
Host github.com
  IdentityFile ~/.ssh/id_ecdsa_p384
  KexAlgorithms mlkem768x25519-sha256,sntrup761x25519-sha512
  HostKeyAlgorithms rsa-sha2-512,rsa-sha2-256

Host *
  KexAlgorithms mlkem768x25519-sha256,sntrup761x25519-sha512,ecdh-sha2-nistp384,ecdh-sha2-nistp521,curve25519-sha256
  Ciphers aes256-gcm@openssh.com,chacha20-poly1305@openssh.com
```

Check `ssh -V` and `ssh -Q kex` before pasting: `mlkem768x25519-sha256` and bare `sntrup761x25519-sha512` require OpenSSH 9.9+ (on OpenSSH 9.0 to 9.8, use `sntrup761x25519-sha512@openssh.com` instead). Confirm both the negotiated KEX and cipher with `ssh -vv git@github.com`.

Finish the cleanup around the key itself: protect the private key with a passphrase (via `ssh-keygen -p` plus `UseKeychain yes` / `AddKeysToAgent yes` on macOS, or an SSH agent/password manager after verifying it supports `ecdsa-sha2-nistp384`), wire up Git commit signing (`gpg.format = ssh`, `user.signingkey`, `commit.gpgsign = true`, and `allowed_signers`) to the new key, rotate cloud instance keys (such as EC2 key pairs) and deploy/CI keys, and then retire the old `id_ed25519` keys once everything has cut over.

For the rest of the December 30 list, audit in tier order: remove any remaining `DSA` keys (`ssh-dss`), disable legacy IPsec/VPN Diffie-Hellman groups (IKE groups 22, 23, and 24), inventory any pairing-based cryptography (such as `BLS12-381` or `BN254` schemes), and then schedule `P-256` TLS certificates, OIDC/JWT signing keys (`ES256`), and remaining `Ed25519` keys.
