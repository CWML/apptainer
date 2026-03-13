# Introduction to Apptainer for Reproducible Biomedical Research

## Workshop Overview

Bridge the "it works on my machine" gap with portable, HPC-ready research environments.

In biomedical research, computational reproducibility is often hindered by complex software dependencies and restrictive high-performance computing (HPC) environments. While Docker is the industry standard for containerization, Apptainer (formerly Singularity) is the gold standard for secure, multi-user research clusters.

This 2-hour, hands-on workshop demystifies containerization for the life sciences. We will move from basic concepts to building a custom, lightweight Linux container specifically for biomedical data science. Using a real-world diabetes analysis pipeline, you will learn how to "freeze" your entire computational environment into a single, portable file that can be shared with collaborators or moved from your laptop to a supercomputer without installation errors.

What you will build: A reproducible analysis pipeline that binds local data into a custom-built container image to produce validated research outputs.

**Duration:** 2 Hours

## Prerequisites

### Required Knowledge
- **Unix/Linux command line basics:** You should be comfortable navigating the filesystem (`cd`, `ls`, `pwd`), creating directories (`mkdir`), and editing files from the terminal. Completion of a Unix basics course or equivalent experience is recommended.

### Required Accounts
- **GitHub account** (free): Needed to launch the Codespace and clone this repository. Sign up at https://github.com/ if you don't have one.
- **Kaggle account** (free): Needed to download the dataset used in Part 4. Sign up at https://www.kaggle.com/ before the workshop.

### Nice to Have (Not Required)
- Prior exposure to the concept of virtual machines
- Experience with Python (helpful for understanding the pipeline script, but not required to run it)

## Getting Started: Choose Your Environment

### Option A: GitHub Codespaces (Recommended — Any OS)

The fastest way to get started. Works on **macOS, Windows, Linux, and Chromebooks** — all you need is a browser. Apptainer and all dependencies are pre-installed automatically.

1. Click the green **Code** button at the top of this repository
2. Select the **Codespaces** tab
3. Click **Create codespace on main**
4. Wait for the environment to build (~3-5 minutes on first launch)
5. You'll land in a VS Code editor in your browser with a terminal ready to go

> **Free tier:** GitHub provides 120 core-hours/month free (60 hours on a 2-core machine). This is more than enough for this workshop. Codespaces pause automatically after 30 minutes of inactivity.

### Option B: Your Institution's HPC Cluster

If your university provides a shared Linux cluster:

1. SSH into the cluster
2. Load Apptainer: `module load apptainer` (or check with your research computing team)
3. Clone this repo: `git clone https://github.com/j-demayo/apptainer.git`

### Option C: Local Linux Machine or VM

If you have a Linux workstation or VM:

1. Install Apptainer following the [official guide](https://apptainer.org/docs/admin/main/installation.html)
2. Clone this repo: `git clone https://github.com/j-demayo/apptainer.git`

> **macOS and Windows users:** Apptainer runs natively on Linux only. Use **Option A (Codespaces)** for the simplest experience, or set up a Linux VM using [Lima](https://lima-vm.io/) (macOS) or [WSL2](https://learn.microsoft.com/en-us/windows/wsl/install) (Windows).

## Pre-Workshop Setup Check

After launching your environment (Codespace, cluster, or local), run these commands to confirm everything is ready:

```bash
# 1. Verify Apptainer is installed
apptainer --version

# 2. Test that you can pull a container image
apptainer pull test.sif docker://alpine:latest

# 3. Test that you can run a command inside the container
apptainer exec test.sif echo "Setup check passed!"

# 4. Clean up the test image
rm test.sif

# 5. Download the dataset (see part4-pipeline/data/README.md for details)
#    Then verify it's in place:
ls part4-pipeline/data/diabetes.csv
```

**Expected results:**

| Step | What you should see |
|------|-------------------|
| 1 | `apptainer version 1.x.x` |
| 2 | `test.sif` file created (may take a minute) |
| 3 | `Setup check passed!` |
| 5 | File listed (after downloading from Kaggle) |

If any step fails, see the [detailed setup guide](setup/README.md) for troubleshooting.

## Learning Objectives

By the end of this workshop, participants will be able to:

1. **Explain** core containerization concepts and identify why Apptainer is preferred over Docker in HPC and shared research environments (rootless execution, security, portability).
2. **Execute** fundamental Apptainer CLI commands to pull images from external registries (like Docker Hub), explore containers interactively, and run commands within them.
3. **Author** an Apptainer Definition File (`.def`) to build a custom, lightweight Linux container image with specific biomedical data science dependencies.
4. **Run** a reproducible data science pipeline by binding local biomedical data into an Apptainer container, processing it, and extracting visualized results.
5. **Apply** reproducibility best practices including documenting computational environments, managing data provenance, and sharing portable container images.

## Workshop Schedule (120 Minutes)

| Time | Section | Description |
|------|---------|-------------|
| 0:00–0:20 | [Part 1: Concepts and the HPC Ecosystem](part1-concepts/README.md) ([slides](part1-concepts/slides.md)) | Reproducibility crisis, containers vs VMs, Apptainer vs Docker |
| 0:20–0:45 | [Part 2: Hands-on with the Apptainer CLI](part2-cli/README.md) | Pulling images, interactive shells, executing commands |
| 0:45–0:55 | **Break** | |
| 0:55–1:25 | [Part 3: Building a Custom Research Environment](part3-building/README.md) | Writing a Definition File, building a `.sif` image |
| 1:25–1:55 | [Part 4: The Reproducible Pipeline Project](part4-pipeline/README.md) | Running a biomedical data analysis pipeline in a container |
| 1:55–2:00 | [Part 5: Wrap-up and Best Practices](part5-wrapup/README.md) | Cleanup, sharing images, next steps |

## Repository Structure

```
apptainer/
├── README.md                 # This file — workshop landing page
├── LICENSE
├── CITATION.md
├── .devcontainer/            # GitHub Codespaces configuration
├── setup/                    # Pre-workshop setup guide (all platforms)
├── part1-concepts/           # Containerization concepts and context
│   └── slides.md             # MARP slide deck for lecture
├── part2-cli/                # Hands-on Apptainer CLI exercises
├── part3-building/           # Writing and building Definition Files
│   └── biomed-viz.def        # Apptainer definition file
├── part4-pipeline/           # Reproducible biomedical pipeline project
│   ├── analyze.py            # Python analysis script
│   ├── data/                 # Data directory with retrieval instructions
│   └── output/               # Directory for pipeline results
└── part5-wrapup/             # Best practices and next steps
```

## License

See [LICENSE](LICENSE) for details.

## Citation

If you use or adapt these materials, see [CITATION.md](CITATION.md).
