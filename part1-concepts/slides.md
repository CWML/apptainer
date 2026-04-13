---
marp: true
theme: default
paginate: true
header: "Introduction to Apptainer for Reproducible Biomedical Research"
footer: "Part 1: Concepts and the HPC Ecosystem"
style: |
  section {
    font-size: 28px;
  }
  h1 {
    color: #2e6da4;
  }
  h2 {
    color: #2e6da4;
  }
  table {
    font-size: 24px;
  }
  blockquote {
    border-left: 4px solid #2e6da4;
    padding-left: 1em;
    font-style: italic;
    color: #555;
  }
---

# Introduction to Apptainer for Reproducible Biomedical Research

### A 2-Hour Hands-on Workshop

---

## Workshop Roadmap

| Time | Section |
|------|---------|
| **0:00–0:20** | **Part 1: Concepts and the HPC Ecosystem** ← _You are here_ |
| 0:20–0:45 | Part 2: Hands-on with the Apptainer CLI |
| 0:45–0:55 | Break |
| 0:55–1:25 | Part 3: Building a Custom Research Environment |
| 1:25–1:55 | Part 4: The Reproducible Pipeline Project |
| 1:55–2:00 | Part 5: Wrap-up and Best Practices |

---

## Learning Objectives

By the end of this workshop, you will be able to:

1. Explain the core differences between containers and virtual machines, and why Apptainer is preferred over Docker in secure HPC environments.
2. Execute fundamental Apptainer CLI commands to pull remote images, explore containers interactively, and run non-interactive commands.
3. Construct an Apptainer Definition File (.def) to build a custom Linux environment containing specific biomedical libraries (e.g., pandas, matplotlib).
4. Analyze a biomedical dataset by binding local data into a containerized pipeline and extracting reproducible, visualized results.
5. Evaluate a research workflow’s reproducibility based on environment documentation, image portability, and data provenance.

---

## The Reproducibility Problem

> "I can't get your code to run on my machine."

Sound familiar?

Sharing code is **not enough** to reproduce results. Your analysis also depends on:

- Operating system and version
- Software libraries and their exact versions
- System configurations and environment variables
- The order dependencies were installed

---

## The Reproducibility Problem (cont.)

A study might use:

- **Python 3.8** on **Ubuntu 20.04**
- **pandas 1.3.5**, **matplotlib 3.5.1**, **seaborn 0.11.2**
- A specific locale setting and system library version

Change **any one** of these and your results may differ — or the code may not run at all.

---

## How Containers Solve This

A container packages **everything** needed to run your analysis:

```
┌─────────────────────────────┐
│        Your Analysis        │
│   (scripts, notebooks)      │
├─────────────────────────────┤
│    Python + Libraries       │
│  (pandas, seaborn, etc.)    │
├─────────────────────────────┤
│     Operating System        │
│   (e.g., Debian slim)       │
└─────────────────────────────┘
        = One portable file
```

The environment travels **with** the analysis.

---

## Containers vs. Virtual Machines

| | Virtual Machine | Container |
|---|---|---|
| **Includes** | Full OS + kernel | App + dependencies only |
| **Size** | Gigabytes | Megabytes |
| **Startup** | Minutes | Seconds |
| **Performance** | Near-native | Near-native |
| **Portability** | Heavy | Lightweight |

Containers share the host's kernel → much less overhead.

---

## Why Not Docker?

Docker is the most well-known container platform, but it has a problem in shared environments:

**Docker requires root (administrator) access.**

- The Docker daemon runs as `root`
- Users inside Docker containers can act as `root`
- System administrators **block Docker** on shared clusters for security

---

## Enter Apptainer

Apptainer (formerly Singularity) was built **for research computing**:

| Concern | Docker | Apptainer |
|---------|--------|-----------|
| Requires root? | **Yes** | **No** |
| User identity | Can be root in container | Always yourself |
| Image format | Layered (requires daemon) | **Single `.sif` file** |
| HPC compatible? | Generally blocked | **Designed for HPC** |
| Docker Hub access? | Native | **Full interoperability** |

---

## The `.sif` File: Portable Science

An Apptainer image is a **single file** (`.sif` = Singularity Image Format).

You can:

- **Copy** it: `cp`, `scp`, `rsync`
- **Share** it: email, USB drive, cloud storage
- **Archive** it: upload to Zenodo alongside your manuscript
- **Trust** it: the same file always produces the same environment

Your entire computational environment is as portable as a CSV file.

---

## The Security Model

```
┌──────────────────────┐     ┌──────────────────────┐
│       Docker         │     │      Apptainer       │
│                      │     │                      │
│  $ whoami            │     │  $ whoami            │
│  root                │     │  jsmith              │
│                      │     │                      │
│  ⚠️ Can modify host  │     │  ✅ Same permissions  │
│    if misconfigured  │     │     as on host       │
└──────────────────────┘     └──────────────────────┘
```

In Apptainer, **you are always you**. No privilege escalation.

---

## Key Vocabulary

| Term | Definition |
|------|-----------|
| **Image** | Read-only template with OS + software. The blueprint. |
| **Container** | A running instance of an image. |
| **Definition File** (`.def`) | Recipe for building an image. |
| **SIF** | Single-file, portable image format. |
| **Docker Hub** | Public image registry (Apptainer can pull from it). |
| **Bind mount** | Connecting a host directory to a path in the container. |

---

## Discussion

Think about your own research:

- Have you ever struggled to reproduce someone else's computational work?
- Have you ever had code break after a software update?
- How do you currently document your computational environment?

---

## What's Next

**Part 2: Hands-on with the Apptainer CLI**

You will:
- Pull a container image from Docker Hub
- Open an interactive shell inside a container
- Run commands inside a container
- See the user identity mapping in action

Let's open a terminal.

---
