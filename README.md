<h1 align="center">Knowledge-worker</h1>

<p align="center">A multi-agent system for managing a graph-based knowledge base organized by topic.</p>

![Documents, information, and conversations flow through an agent-based knowledge-worker cycle into a managed knowledge graph database](assets/diagrams/knowledge-worker-two-loop-architecture-v2.png)

<p align="center">
  <img alt="Agent Skills" src="https://img.shields.io/badge/Agent-Skills-teal">
  <img alt="Python 3.12 and 3.15" src="https://img.shields.io/badge/Python-3.12%20%7C%203.15-blue">
  <img alt="Skills: 14" src="https://img.shields.io/badge/Skills-14-blue">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-green"></a>
</p>

## Overview

Knowledge-worker stores each topic in a folder of Markdown records. A topic overview links to its documents, each document retains its source, and reports cite the records behind their findings. Reusable agent skills guide this work in a local clone.

The cycle works as follows:

<p align="center"><strong>Create a topic → Learn information → Search information → Create reports</strong></p>

Each action can be requested independently when its preconditions are met. A human remains responsible for decisions and review.

### Why do we need this?

Knowledge-worker is designed to help people and agents:

- **Keep knowledge traceable:** preserve sources and connect claims to their supporting material.
- **Work with human oversight:** make decisions, uncertainties, and review points visible.
- **Well-structured knowledge topics.** Each topic has a summary and document list; its `source/` folder holds document records with source references and descriptions, plus optional useful transcriptions.
- **Clear agent workflows.** The project documents actions, their owning skills, and human handoffs. The intended multi-agent structure can evolve without requiring parallel workers or a separate agent runtime for the defined workflows.

## Getting started

The included Python skill-package validator supports Python **3.12 and 3.15**;
the knowledge workflows themselves are agent instructions and do not require a
Python runtime.

To start, clone the repository into a folder of your choice. The clone provides a local project for your topics and material:

```sh
git clone https://github.com/genilab/knowledge-worker.git /path/to/your-knowledge-base
cd /path/to/your-knowledge-base
```

Open the clone with an agent that can read [AGENTS.md](AGENTS.md), then request `Initialize project` to adapt the baseline to your project. The inherited Git remote points to the source repository; configure your own destination before publishing your project.

Alternatively, download and extract the latest release archive:

```sh
curl -L -o knowledge-worker_latest.zip https://github.com/genilab/knowledge-worker/releases/latest/download/knowledge-worker_latest.zip
unzip knowledge-worker_latest.zip -d /path/to/your-knowledge-base
cd /path/to/your-knowledge-base
```

## Available actions

These are requests to the agent, not shell commands. Detailed workflows are in the [skills catalog](skills/INDEX.md).

- `Show knowledge [ALL or topic]` displays available topics or a topic's source-backed information without changing files.
- `Create topic {name}` creates an empty knowledge node and adds it to the master index.
- `Learn info about {topic}` registers each supplied document, retains its source reference, and updates the topic summary and document list.
- `Search knowledge {query} [in {topic}]` finds supporting records and returns cited findings and gaps in chat.
- `Create report {purpose} [from {topics}]` saves a cited report locally and registers it in the master report table for review.
