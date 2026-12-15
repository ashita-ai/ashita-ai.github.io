---
layout: post
last_modified_at: 2026-12-13
correction: "The public repositories span about eleven weeks up to this post. I removed a commit total and percentage I couldn’t reproduce."
title: "What I Learned Building Four Tools With AI Agents"
date: 2026-01-28
category: "building-with-agents"
description: "Building four open-source tools with coding agents surfaced eight lessons: design for deletion, decompose specs, validate early, and keep state in GitHub."
tags: [agents, open-source, architecture]
image:
  path: /assets/images/og/blog-what-i-learned-building-four-tools-with-ai-agents.png
  width: 1200
  height: 630
  alt: "What I Learned Building Four Tools With AI Agents"
---

In the eleven weeks leading up to this post, I built four open-source tools almost entirely with AI coding agents. [Arbiter](https://github.com/ashita-ai/arbiter) evaluated model outputs, [Conduit](https://github.com/ashita-ai/conduit) routed requests, [Tessera](https://github.com/ashita-ai/tessera) coordinated data contracts and [Engram](https://github.com/ashita-ai/engram) kept the conversations behind an AI’s memories.

Here’s what I learned about designing systems that agents can build.

*December 2026 update. I’ve since archived Arbiter, Conduit and Engram. [Tessera](/projects/tessera/) has changed substantially.*

## The workflow

Every project started the same way.

**Step 1: Write the CLAUDE.md file.** Before any code, an agent constitution. What the project is. What the agent's role is. What it should always do, what it should ask about first, and what it should never do. The skeleton stayed constant across projects; the guardrails got more specific each time. The [Engram version](https://github.com/ashita-ai/engram/blob/main/CLAUDE.md) is the compact baseline; the [Conduit](https://github.com/ashita-ai/conduit/blob/main/CLAUDE.md) and [Arbiter](https://github.com/ashita-ai/arbiter/blob/main/CLAUDE.md) versions show how it grows under contact.

**Step 2: Create GitHub Issues for coordination.** Issues as durable state. Each issue had clear acceptance criteria with checkboxes. Labels routed work: `focus:core-functionality`, `phase-1-foundation`, `priority:high`. The agent could not close an issue until every checkbox was checked.

**Step 3: Let the agent build.** Point the agent at an issue, it works, opens a PR, I review. Repeat.

The workflow sounds simple. Getting it to work required learning some lessons the hard way.

## What actually mattered

### 1. Design for deletion

Across the four projects, 20-30% of agent-written code was eventually removed. Not because it was wrong, but because it was unnecessary: scaffolding I did not need, abstractions that never got reused, and edge case handling for cases that never happened. Small, deletable modules beat monoliths because when you cut agent code, you want to delete a file, not untangle a dependency graph.

### 2. Put security and validation in the first issues

I kept coming back to input validation, error handling, and authentication after basic functionality was already working. That was my fault, not the agent's. The happy path worked for weeks before edge cases got attention because I did not put validation and security requirements into `CLAUDE.md` and the first issues upfront.

### 3. Documentation describes intent, not reality

Agent-written documentation is aspirational. I found README sections for features that were half-implemented, API docs for endpoints that had drifted, and architecture diagrams that no longer matched the code. Treat agent documentation as a first draft and verify claims against the implementation before publishing.

### 4. Modules do not emerge naturally

Agents do not refactor toward better abstractions on their own; they add code where you point them. One Conduit file hit 800 lines before I noticed. Sketch the folder structure yourself and tell the agent where each type of code belongs.

### 5. Decomposition is the specification

"Implement authentication" leaves too much for the agent to decide. When I spelled out token lifetimes and what should happen on refresh, I had something I could test. Writing smaller, bounded issues (and enforcing smaller PRs instead of bundling multiple issues together) paid back immediately during review.

### 6. State lives in GitHub, not agent memory

Agents forget, context windows fill up, and sessions end. Putting every decision, requirement, and acceptance criterion into GitHub Issues (with a simple label taxonomy like `focus:`, `phase-`, and `priority:`) meant a fresh session could pick up where the last one stopped. Write issues as if explaining to a new team member, because every session is a new team member.

## The second engineer

I do not yet know whether this workflow scales beyond solo development. One person reviewing AI-generated PRs works because the reviewer holds the full mental model. Two people reviewing introduces coordination: who owns which modules, what conventions matter, and how to resolve disagreements about `CLAUDE.md`. The document becomes a shared governance artifact rather than a personal operating guide, and I have not tested where that breaks with a team.

*Thanks to the contributors who helped with these projects: [SoulSniper-V2](https://github.com/SoulSniper-V2), [ChanfeiLi](https://github.com/ChanfeiLi), [MukeshK17](https://github.com/MukeshK17), [JithinBathula](https://github.com/JithinBathula), [nicoleman0](https://github.com/nicoleman0), [Aditya-Singh-008](https://github.com/Aditya-Singh-008), [Nikhita-14](https://github.com/Nikhita-14), [harshit-69](https://github.com/harshit-69), [hhayan](https://github.com/hhayan), [DAShaikh10](https://github.com/DAShaikh10), [MeghanBao](https://github.com/MeghanBao), and [jskrable](https://github.com/jskrable).*

*What happened next.* By December three of these repositories were archived. The fourth, [Tessera](/projects/tessera/), had been rewritten in Go.
