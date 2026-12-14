---
layout: post
last_modified_at: 2026-12-13
correction: "I conflated privacy enforcement with EU AI Act obligations and gave a single high-risk deadline. The updated timeline separates the two main categories."
title: "I Read ISO 42001 So You Don't Have To"
date: 2026-02-11
category: "regulation"
description: "ISO 42001 splits business risk from societal impact while allowing narrow scope. Its real value is forcing clear lineage, failure modes, and owners."
tags: [governance, production]
image:
  path: /assets/images/og/blog-i-read-iso-42001-so-you-dont-have-to.png
  width: 1200
  height: 630
  alt: "I Read ISO 42001 So You Don't Have To"
---

In November 2024, AWS [became](https://aws.amazon.com/blogs/machine-learning/aws-achieves-iso-iec-420012023-artificial-intelligence-management-system-accredited-certification/) the first major cloud provider to certify against ISO/IEC 42001, a 53-page standard for AI management systems published eleven months earlier. Google Cloud [followed](https://cloud.google.com/blog/products/identity-security/google-clouds-commitment-to-responsible-ai-is-now-iso-iec-certified) in December. Anthropic [in January 2025](https://www.anthropic.com/news/anthropic-achieves-iso-42001-certification-for-responsible-ai). Microsoft [in March](https://techcommunity.microsoft.com/blog/microsoft365copilotblog/microsoft-365-copilot-achieves-isoiec-420012023-certification/4397144).

By late 2025, roughly [a hundred companies](https://www.prnewswire.com/news-releases/automation-anywhere-among-the-first-100-companies-to-earn-certification-of-the-iso-standard-for-ai-governance-and-security-strengthening-its-leadership-in-responsible-ai-management-302610256.html) had certified against a document most engineers have never opened. I read all 79 pages: 53 for 42001, 26 for its companion risk guidance, ISO/IEC 23894. Here is the honest assessment.

## What it is, briefly

ISO 42001 is a certifiable management system standard for organizations that develop, provide, or use AI systems. It follows the same Plan-Do-Check-Act skeleton as ISO 27001 and is designed to bolt on top of it. The substance lives in Annex A: 38 controls across nine domains (policies, internal organization, resources, impact assessment, lifecycle management, data, stakeholder information, AI use, third-party relationships). You do not implement all 38. You write a Statement of Applicability declaring which controls apply, which you exclude, and why. The Statement is the document auditors read.

The companion standard 23894 is guidance, not certifiable. Its value is Annex C: a table mapping risk management activities to each phase of the AI system lifecycle (inception, design, verification, deployment, operation, re-evaluation, retirement). If you build one thing from these two standards, build that table.

## What it gets right

The standard distinguishes two assessments most organizations conflate. **Risk assessment** looks at risks *to the organization*: legal exposure, reputational damage, operational failures. **Impact assessment** looks at consequences *for individuals and societies*: what your AI does to people who may never interact with it directly. The standard uses "shall" language for impact assessment. It is mandatory, recurring, and scoped to the technical and societal context where the system actually runs.

The distinction matters. In 2023, the EEOC settled its first AI discrimination case: iTutorGroup's hiring algorithm [automatically rejected female applicants 55 and older and male applicants 60 and older](https://www.eeoc.gov/newsroom/itutorgroup-pay-365000-settle-eeoc-discriminatory-hiring-suit), filtering out over 200 qualified applicants for a $365,000 settlement. The gendered age thresholds are the detail worth noticing: the algorithm encoded intersectional bias, and no human reviewed the rejections. The risk to the company is a risk assessment concern. The harm to the applicants is an impact assessment concern. Different processes, different stakeholders, different controls. Most AI governance frameworks treat impact assessment as a suggestion. ISO 42001 makes it auditable.

The data provenance controls (A.7.2 through A.7.6) encode what data engineers already know: data contracts, lineage tracking, and quality measures are the infrastructure every AI system needs. The standard's contribution is making them externally enforceable, creating a stick for practices that organizations skip under deadline pressure.

## What it gets wrong

Oxebridge, an ISO certification watchdog, [called it](https://www.oxebridge.com/emma/iso-42001-on-ai-includes-text-plagiarized-from-iso-27001/) "a rushed copy-and-paste of the ISO 27001 standard." They are not entirely wrong. Large sections (leadership commitment, competence, awareness, documented information) are transplanted with minimal modification. The implementation guidance in Annex B often reads like information security advice with "AI" substituted for "information."

The controls are vague where they should be specific. "The organization should define processes for data quality" does not tell you what data quality means for training data versus inference data versus evaluation data. "The organization should consider" appears throughout Annex B. "Consider" is not an auditable requirement.

The standard says nothing about model evaluation methodology, bias detection techniques, or specific testing approaches. It tells you to assess your AI systems. It does not tell you how. For an engineer looking for technical guidance, this is a framework-shaped hole. You still need to decide what [your evals actually measure](/blog/your-evals-wont-save-you/).

## What the certificate leaves open

[Freshfields compared the standard with the EU AI Act](https://technologyquotient.freshfields.com/post/102jcog/eu-ai-act-unpacked-10-iso-42001-a-tool-to-achieve-ai-act-compliance). A certificate tells me something about the management system covered by the audit. I still need to establish what role the company plays under the Act, how the particular use is classified and which evidence is required.

The [European Commission’s timeline](https://digital-strategy.ec.europa.eu/en/faqs/navigating-ai-act) lists December 2, 2027 for Annex III high-risk uses and August 2, 2028 for systems covered through the regulated product rules.

## When does the paperwork change a decision?

Imagine the team adds a tool that lets a customer support agent issue refunds. The previous assessment covered an agent that could only draft replies. Who has authority to decide whether the new permission fits the existing scope?

I’d ask for the last change that someone delayed because of the assessment. Show me the risk they found, the change to the system and how they decided it was safe to proceed. A team that can answer has given me something more useful than a logo on a procurement form.
