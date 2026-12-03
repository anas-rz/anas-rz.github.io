---
layout: page
title: "AutoMAS: Generating Working Multi-Agent Systems"
description: "Turns a plain-English description into a working multi-agent system: 82.75% Pass@1 across 91 real-world agentic systems (IEEE QRS 2026)."
importance: 1
category: "Research"
related_publications: true
---

<!-- prettier-ignore-start -->
> **At a glance:** Describe a multi-agent system in plain English and get working code. **82.75% Pass@1** on agentic systems from the literature and **72.58%** on GitHub systems, beating zero-shot and one-shot baselines.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Python, LLM agents, AST parsing and validation, multi-stage testing  
**Venue:** IEEE International Conference on Software Quality, Reliability and Security (QRS 2026)  
**Authors:** **Muhammad Anas Raza**, Niful Islam, Mohammad Wardat

---

## The problem

A single LLM prompt can write a script, but a multi-agent system has an architecture, tools, message passing, and failure modes. One-shot generation produces code that looks right and does not run.

## What I built

**AutoMAS** splits system construction across **5 cooperating layers**:

1. **Orchestrator:** turns the user's intent into a specification.
2. **Architect:** designs the agents and how they interact.
3. **Tool Agent:** generates tool interfaces and bindings.
4. **Code Generation Agent:** writes the executable agent logic.
5. **Multi-Stage Tester:** runs syntax checks and AST validation, scores errors with a penalty-based taxonomy, repairs them automatically, and executes the system in isolation.

## Results

- **Benchmark:** **91 real-world agentic systems** that I collected from academic literature and open-source GitHub repositories across many domains.
- **Literature benchmark:** **82.75% Pass@1** and **89.78% accuracy**.
- **GitHub benchmark:** **72.58% Pass@1** and **82.43% accuracy**.
- Evaluated with GPT-5.2, DeepSeek-v3.2, and Claude-Sonnet-4.6 as backends, and significantly better than zero-shot and one-shot baselines.
