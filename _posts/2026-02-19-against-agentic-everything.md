---
sitemap: false
layout: post
last_modified_at: 2026-12-13
correction: "I misstated when the Air Canada exchange happened, mixed versions of a benchmark study and generalized fraud allegations to an industry. I’ve distinguished allegations from findings."
title: "Against Agentic Everything"
seo_title: "Against Agentic Everything: Where Autonomous Agents Fail"
date: 2026-02-19
category: "ai-failures"
description: "Compounding error rates, prompt injection, and messy data show why broad autonomous agents fail in production while narrow supervised loops hold."
tags: [agents, production, architecture]
image:
  path: /assets/images/og/blog-against-agentic-everything.png
  width: 1200
  height: 630
  alt: "Against Agentic Everything"
---

*December 2026 update. I was too confident about the decade forecast for work with reliable checks. I revisited those cases in [What We Called Pattern Matching](/blog/what-we-called-pattern-matching/) and [Bonded Experts](/blog/bonded-experts/).*

In November 2022, Air Canada’s chatbot told Jake Moffatt he could apply for a bereavement fare after booking. The policy ruled that out. In February 2024, [a tribunal held the airline responsible](https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html) for the misleading answer.

The decision doesn’t establish how the chatbot worked. It does give me a question for anyone selling autonomous customer service. Who owns the answer when it contradicts the policy?

[Andrej Karpathy](https://www.dwarkesh.com/p/andrej-karpathy) estimated that working through the problems with agents could take about a decade.

I’d start closer to home. How often does the whole job succeed, what can the agent touch, and how much work is someone doing behind the scenes?

## The math

[The MAST researchers](https://arxiv.org/abs/2503.13657) analyzed more than 1,600 task traces across seven multi-agent frameworks. Their taxonomy includes failures of coordination and verification.

Suppose every step must succeed, errors are independent and there’s no recovery. Five steps at 80% reliability each give 0.8⁵, or 32.8% end-to-end success. Even 99% per step gives about 81.8% over twenty steps.

Those are illustrative assumptions. In a real workflow I’d measure completed jobs, retries and recoveries. A check halfway through can change the odds considerably.

## The security problem

Simon Willison [identified](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) "the lethal trifecta" for AI agents: access to private data, exposure to untrusted content, and the ability to communicate externally. Combine all three and an attacker can trick your agent into exfiltrating your data.

I’d start by asking why the component that reads an incoming message also needs permission to send private data outside the company.

## The data problem

The disconnect is between what agents promise and what data infrastructure supports. Joe Reis [observed](https://joereis.substack.com/p/ai-agents-and-the-pesky-problem-of) that very few people raise their hands when he asks audiences if they would put an LLM on top of their existing data.

Before you deploy an agent, you need to know what your data means. [Data contracts](/blog/the-data-platform-decisions-that-haunt-you/) are not optional infrastructure. They are the prerequisite for anything autonomous. Most corporate datasets are what Reis calls "utter hellscapes": poorly named columns, janky data models, timestamps without timezones because "everyone knows it's Eastern."

The data readiness problem has not been solved. It has been papered over with demos.

## Who actually did the work?

The [SEC settled charges with Presto Automation](https://www.sec.gov/enforcement-litigation/administrative-proceedings/33-11352-s) over misleading claims about the technology behind its drive-thru product and the role of human workers.

In a separate case, [federal prosecutors alleged](https://www.justice.gov/usao-sdny/pr/tech-ceo-charged-artificial-intelligence-investment-fraud-scheme) that Nate’s former CEO misled investors about automation while contractors completed purchases.

Neither case tells me how widespread deception is. They do give me a question for a vendor demo. Out of the last thousand orders, how many did someone have to finish by hand?

## What works

I’d look for work with a narrow scope and an observable result.

JPMorgan's COiN system does one thing: it reads commercial loan agreements and extracts key data points. [Bloomberg's 2017 reporting](https://www.bloomberg.com/news/articles/2017-02-28/jpmorgan-marshals-an-army-of-developers-to-automate-high-finance) put the output at 12,000 contracts processed in seconds and 360,000 hours of annual legal work automated. The narrowness was not a limitation. It was the design. The system never tried to negotiate contracts, advise on terms, or do anything beyond extraction. That constraint is what made it work.

Klarna deployed an AI assistant for customer service in early 2024. Within a month it handled [2.3 million conversations](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/), two-thirds of all customer chats, with resolution times dropping from 11 minutes to under 2. Then they pushed further. They cut staff by 40% and let AI handle increasingly complex queries. Quality dropped. Complaints rose. By 2025, CEO Sebastian Siemiatkowski [acknowledged they had gone too far](https://fortune.com/2025/05/09/klarna-ai-humans-return-on-investment/) and began rehiring human agents.

A conversation count tells me about volume. I’d also want to know how many customers had to come back, how often they reached a person and whether the problem got resolved.

The line I’d draw is between actions I can verify and undo, and actions where I’d want approval first.

## A bet on the timeline

The decade timeline feels right but the path is unclear. Current agents fail on multi-step tasks, but the failure modes are not improving predictably. Some capabilities are advancing (coding, research). Others are stuck (reliable tool use, long-horizon planning).

The question I cannot answer: is this a capabilities problem that more compute will solve, or an architectural problem that requires a different approach? Karpathy thinks capabilities. Yann LeCun [thinks architecture](https://techcrunch.com/2025/01/23/metas-yann-lecun-predicts-a-new-ai-architectures-paradigm-within-5-years-and-decade-of-robotics/), predicting the current LLM paradigm has a shelf life of three to five years. If LeCun is right, the current wave of agent investments is building on the wrong foundation.

A [pilot](/blog/the-ai-pilot-graveyard/) can test that boundary before anyone commits to a broad rollout.

---

The problem is not AI. The problem is "agentic everything": the assumption that autonomy is progress, that removing humans is the objective, that governance can come later.

The governance cannot come later. The companies shipping agents without controls are building the next incident. The companies building data contracts, audit logs, and kill switches first are building something that might actually work.

I’d plan conservatively for work where the team can’t yet tell a good answer from a plausible one.
