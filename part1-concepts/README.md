# Part 1: Concepts and the HPC Ecosystem

**Duration:** 20 minutes
**Format:** Lecture with discussion
**Slides:** [slides.md](slides.md) (MARP format — see [rendering instructions](#rendering-the-slides) below)

## Overview

This section establishes **why** containers matter for research reproducibility and **why** Apptainer is the tool of choice in shared computing environments.

## 1.1 The Reproducibility Problem

Sharing code alone is not enough to reproduce computational results. Research computations depend on:

- The **operating system** and its version
- **Software libraries** and their exact versions
- **System configurations** and environment variables
- The **order** in which dependencies were installed

This leads to the well-known "it works on my machine" problem. A 2018 study found that many computational studies could not be fully reproduced even when code and data were available. The ENCORE framework (van Kampen et al., 2024) identifies preserving the computing environment as one of the key challenges for computational reproducibility.

**Discussion prompt:** Has anyone encountered a situation where code or an analysis worked on one machine but not another? What happened?

## 1.2 Containers vs. Virtual Machines

| Feature | Virtual Machine | Container |
|---------|----------------|-----------|
| Includes | Full OS + kernel | Application + dependencies only |
| Size | Gigabytes | Megabytes to low gigabytes |
| Startup | Minutes | Seconds |
| Performance | Near-native (with overhead) | Near-native |
| Isolation | Complete (own kernel) | Process-level (shared kernel) |

Containers package an application and its dependencies into a portable unit that shares the host's kernel. This makes them lightweight and fast compared to virtual machines.

## 1.3 Apptainer vs. Docker

Docker is widely used in software development, but it presents challenges in shared research environments:

| Concern | Docker | Apptainer |
|---------|--------|-----------|
| **Requires root/admin?** | Yes (Docker daemon runs as root) | No (runs as your user) |
| **Security model** | Users can escalate to root inside containers | You are always yourself — `whoami` returns your username |
| **Image format** | Layered filesystem (requires daemon) | Single `.sif` file — portable like any other file |
| **HPC compatibility** | Generally blocked by admins | Designed for HPC; widely deployed on clusters |
| **Docker Hub access** | Native | Full interoperability — can pull and convert Docker images |

### The `.sif` File: Portable Science

An Apptainer image is a single `.sif` (Singularity Image Format) file. This means:

- You can **copy** it like any file (`cp`, `scp`, `rsync`)
- You can **share** it via email, USB drive, or a file share
- You can **archive** it alongside your data and manuscript in a repository (e.g., Zenodo)
- It is **immutable** — the same file always produces the same environment

This aligns with the ENCORE principle of creating a self-contained project compendium that integrates data, code, results, and the computational environment.

## Key Vocabulary

| Term | Definition |
|------|-----------|
| **Image** | A read-only template containing the OS, software, and configuration. The blueprint. |
| **Container** | A running instance created from an image. The active environment. |
| **Definition File (`.def`)** | A recipe that specifies how to build an Apptainer image. |
| **SIF** | Singularity Image Format — Apptainer's single-file, portable image format. |
| **Docker Hub** | A public registry of Docker images that Apptainer can pull from directly. |
| **Bind mount** | Connecting a directory on the host system to a path inside the container. |

## Check Your Understanding

- Why might a system administrator block Docker on a shared cluster but allow Apptainer?
- What makes a `.sif` file useful for research reproducibility?
- What is the difference between an image and a container?

## Rendering the Slides

The slide deck (`slides.md`) uses [MARP](https://marp.app/) (Markdown Presentation Ecosystem).

**In VS Code:**
1. Install the [Marp for VS Code](https://marketplace.visualstudio.com/items?itemName=marp-team.marp-vscode) extension
2. Open `slides.md`
3. Click the preview icon or use the command palette: "Marp: Open Preview"
4. Export to PDF/HTML/PPTX via: "Marp: Export Slide Deck"

**From the command line (Marp CLI):**
```bash
# Install
npm install -g @marp-team/marp-cli

# Export to HTML
marp slides.md -o slides.html

# Export to PDF
marp slides.md --pdf -o slides.pdf
```
