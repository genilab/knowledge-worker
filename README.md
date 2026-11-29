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

Clone the repository into a folder for your research portfolio.

```sh
git clone https://github.com/genilab/knowledge-worker.git my-research-portfolio
cd my-research-portfolio
```

Open the folder with an AI coding agent that can read [AGENTS.md](AGENTS.md) and edit local files. Ask it to `Initialize project`. Tell the agent what you study, which questions you want to answer, and what material you already have. Together you’ll decide how to organize your areas of interest. You can revise the agent’s proposed topics before choosing where to begin.

When you’re ready, ask the agent to `Create topic {name}`. Then attach a document, paste text, or share a source link and ask it to `Learn info about {topic}`. Review the summary together and check that it points back to the original source.

### Saving your copy

Saving a copy on GitHub is optional and gives you a backup of your committed work. Create an empty repository on GitHub, or use the GitHub CLI command below. Choose `--private` to limit access or `--public` to share your research. Replace `YOUR-ACCOUNT` with your GitHub username.

```sh
gh repo create YOUR-ACCOUNT/my-research-portfolio --private
```

From your portfolio folder, connect your repository once. The `portfolio` remote is your destination for saving work. The original `origin` remote remains available for skill updates.

```sh
git remote add portfolio https://github.com/YOUR-ACCOUNT/my-research-portfolio.git
git remote -v
```

To save changes, list the files and stage the ones you want to share. Replace `PATH-TO-FILE` with a file from the status output and repeat the add command for each file.

```sh
git status --short
git add -- "PATH-TO-FILE"
git diff --cached
```

After reviewing the staged changes, commit and push. If your work is already committed, just run the push command.

```sh
git commit -m "Save research portfolio"
git push -u portfolio HEAD
```

### Keeping it up to date

Ask the agent to `Refresh project skills` to review updates from Knowledge-worker and choose which to apply. Your topics, documents, and reports stay in place.

## Available actions

These are requests to the agent, not shell commands. Detailed workflows are in the [skills catalog](skills/INDEX.md).

- `Show knowledge [ALL or topic]` displays available topics or a topic's source-backed information without changing files.
- `Create topic {name}` creates an empty knowledge node and adds it to the master index.
- `Learn info about {topic}` registers each supplied document, retains its source reference, and updates the topic summary and document list.
- `Search knowledge {query} [in {topic}]` finds supporting records and returns cited findings and gaps in chat.
- `Create report {purpose} [from {topics}]` saves a cited report locally and registers it in the master report table for review.
