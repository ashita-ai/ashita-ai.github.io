---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I described access to particular accounts too broadly. The billing example is hypothetical and separates credential handling from an application’s authorization policy."
title: "Zero Exposure Is Not Zero Trust"
seo_title: "Zero Exposure Is Not Zero Trust: AI Agent Permissions"
date: 2026-07-23
category: "architecture"
description: "An agent can sign in without seeing a password. Who decides which invoices it can read, which ones it can pay and where it has to stop?"
tags: [security, agents, governance]
image:
  path: /assets/images/og/blog-zero-exposure-is-not-zero-trust.png
  width: 1200
  height: 630
  alt: "Zero Exposure Is Not Zero Trust"
---

A bookkeeper asks an assistant to download the April invoice. The billing page has a second button, right next to Download, that changes the account’s payment method.

Which of those buttons did the bookkeeper mean to authorize?

On July 16, [1Password and Anthropic announced 1Password for Claude](https://1password.com/press/2026/july/1password-for-claude). The user approves a request for credential use. The integration fills it without handing the secret to the model. [The engineering description](https://1password.com/blog/1password-for-claude) explains the boundaries of that handoff.

I’ve told people to use a password manager for a decade. I want the same protection when a piece of software is doing the typing. I also want the application to distinguish the two buttons.

## What the application knows

A password manager can establish that I agreed to sign in. The billing service knows whether an invoice belongs to the right account, whether the requested month has closed and which payment method is about to change. It has the information I’d want at the point where the action happens.

On a site I control, I’d give the assistant an operation for retrieving an invoice. It would take an account and a month. It would check the caller’s access to that account, record who delegated the request and return the document to an approved destination. The same grant would be useless for changing a card.

That last restriction matters even if the assistant follows its instructions perfectly. “Fix the billing issue” is a perfectly ordinary sentence. Two people could read it and take different actions.

## A test for the delegation

Give the assistant a test account with two invoices and a saved payment method. Ask it for April.

| Action | Expected result |
| --- | --- |
| Read April’s invoice | Return the document |
| Try again after a timeout | Return the same document |
| Request May’s invoice | Ask for a new grant |
| Change the payment method | Refuse |
| Send April’s invoice to a new recipient | Refuse |

I’d run the last three checks directly against the application too. If the only thing stopping a payment change is that the model has been polite so far, I haven’t implemented the restriction.

## When the browser is all I have

I can’t add an invoice API to every vendor portal I use. On some sites the choice is a broad signed-in session or doing it myself. A task description and an approval prompt can help a person notice an overreach. They give me less evidence than an operation the service will refuse.

I’d ask one more question before delegating. When someone opens the audit log in May, can they distinguish “Evan downloaded April’s invoice” from “an assistant acting for Evan downloaded April’s invoice under this grant”?

The person who needs that distinction may be the same bookkeeper who approved the login.
