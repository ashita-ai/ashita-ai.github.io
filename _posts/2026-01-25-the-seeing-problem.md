---
layout: post
last_modified_at: 2026-12-13
correction: "I wrongly credited Carnegie Mellon. The study is by Yujie Zhang, and Jason Gorman used the term earlier. The 69% figure came from Aikido’s survey. The breach cost I previously quoted concerned shadow AI, a different population. I removed the cost and corrected the study attribution."
title: "Comprehension Debt"
seo_title: "Comprehension Debt: The Hidden Cost of AI-Generated Code"
date: 2026-01-25
category: "ai-failures"
description: "A signup test passed for the first user. The second exposed a hardcoded UUID. What would you have to understand to write the missing test?"
tags: [agents, comprehension, review]
image:
  path: /assets/images/og/blog-the-seeing-problem.png
  width: 1200
  height: 630
  alt: "Comprehension Debt"
---

[One account of an AI-assisted codebase translation](https://allinconsulting.substack.com/p/how-ai-generated-code-caused-a-10000) describes a hardcoded UUID in the signup path. The first account worked. The next signup ran into the database uniqueness constraint. The author reports five days of trouble and at least $10,000 in lost revenue. I can’t verify the bill. The failure is easy to reproduce.

The smallest test I’d add creates two users.

```python
def test_two_signups_get_distinct_ids(client):
    first = client.signup("one@example.org")
    second = client.signup("two@example.org")
    assert first.id != second.id
```

That’s illustrative code. The important line is the second call. A test that creates one account and checks that its ID looks like a UUID can pass forever.

## Who knows what must stay true?

[Jason Gorman used the term *comprehension debt* in September 2025](https://codemanship.wordpress.com/2025/09/30/comprehension-debt-the-ticking-time-bomb-of-llm-generated-code/). [Yujie Zhang](https://arxiv.org/abs/2512.08942) later described a three-person indie game team facing that problem. I recognize it. You can change a line of code in a minute and still need an afternoon to work out what promise the line was keeping.

You can incur that debt in clean code. You can also understand an ugly workaround perfectly well. The distinction matters when you decide what to fix first.

[Aikido’s survey of 450 security and development professionals](https://www.aikido.dev/reports/2026-state-of-ai-in-security-development) reports that 69% of organizations found vulnerabilities introduced by AI-generated code. That tells me people are finding defects. It doesn’t tell me whether a lack of understanding caused them. I’d rather look at a change where I can follow the failure all the way through.

## Make the mistake on purpose

Take the signup test and change the ID generator to return a constant. If the test still passes, look at the fixture. Does every call get its own empty database? Is the mock handing back different IDs regardless of what the application wrote? Does signup return the ID it generated or the ID it actually persisted?

That exercise is a small instance of [mutation testing](https://engineering.fb.com/2025/09/30/security/llms-are-the-key-to-mutation-testing-and-better-compliance/). I find it particularly useful when the same agent wrote both the change and its tests. I get to supply an independent theory of how it might be wrong.

Then make the example harder. The client times out after the first signup and sends the same request again. Should the second call get a different ID?

Now I need to know what counts as the same request. Two people creating accounts and one person retrying a signup have different requirements. I can write a test for either one. I can’t choose between them by looking at the UUID library.

A signup failure alert would have shortened the outage. A uniqueness constraint kept the database from accepting duplicate IDs. The person who can tell me when two calls should create one account is the person I want in the review.
