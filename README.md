<h1 align="center">Knowledge-worker</h1>

<p align="center">Agent workflows for organizing sources by topic and writing cited reports.</p>

![Documents, information, and conversations feed a four-stage knowledge workflow with human review and topic-based records](assets/diagrams/knowledge-worker-two-loop-architecture-v2.png)

<p align="center">
  <img alt="Agent Skills" src="https://img.shields.io/badge/Agent-Skills-teal">
  <img alt="Python 3.12 and 3.15" src="https://img.shields.io/badge/Python-3.12%20%7C%203.15-blue">
  <img alt="Skills: 14" src="https://img.shields.io/badge/Skills-14-blue">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-green"></a>
</p>

## Overview

Knowledge-worker stores each topic in a folder of Markdown records. A topic overview links to its documents, each document retains its source, and reports cite the records behind their findings. Reusable agent skills guide this work in a local clone.

The diagram shows a conceptual view of the knowledge base. A single agent can run the workflows using the files in the checkout.

<p align="center"><strong>Create a topic → Learn information → Search information → Create reports</strong></p>

Each action can be requested independently when its preconditions are met. A human remains responsible for decisions and review.

### Why do we need this?

- **Keep knowledge traceable.** Preserve sources and connect claims to their supporting material.
- **Review work as it progresses.** Use the summaries, evidence gaps, and citations to check findings.
- **Find records by topic.** Use each topic's summary and document list to locate source descriptions and available transcriptions.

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
- `Create topic {name}` creates a topic overview under `assets/knowledge/` and adds it to the master index.
- `Learn info about {topic}` registers each supplied document, retains its source reference, and updates the topic summary and document list.
- `Search knowledge {query} [in {topic}]` finds supporting records and returns cited findings and gaps in chat.
- `Create report {purpose} [from {topics}]` saves a cited report under `assets/reports/` and registers it in the master report table for review.
