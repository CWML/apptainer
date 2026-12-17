# Practical Apptainer for Reproducible Biomedical Research
# https://github.com/CWML/apptainer
## Workshop Overview

**Bridge the "it works on my machine" gap with portable, HPC-ready research environments.**

In biomedical research, computational reproducibility is often hindered by complex software dependencies and restrictive High-Performance Computing (HPC) environments. While Docker is the industry standard for general containerization, **Apptainer** (formerly Singularity) is the gold standard for secure, multi-user research clusters.

This 2-hour, hands-on workshop demystifies containerization for the life sciences. We will move from basic concepts to building a custom, lightweight Linux container specifically for biomedical data science. Using a real-world **diabetes analysis pipeline**, you will learn how to "freeze" your entire computational environment into a single, portable file (`.sif`) that can be shared with collaborators or moved from your laptop to a supercomputer without installation errors.

**Duration:** 2 Hours

---

## Learning Objectives

By the end of this workshop, participants will be able to:

1.  **Explain** the core differences between containers and virtual machines, and why Apptainer is preferred over Docker in secure HPC environments.
2.  **Execute** fundamental Apptainer CLI commands to pull remote images, explore containers interactively, and run non-interactive commands.
3.  **Construct** an Apptainer Definition File (`.def`) to build a custom Linux environment containing specific biomedical libraries (e.g., pandas, matplotlib).
4.  **Analyze** a biomedical dataset by binding local data into a containerized pipeline and extracting reproducible visualized results.
5.  **Evaluate** a research workflow’s reproducibility based on environment documentation, image portability, and data provenance.

---

## Prerequisites

### Required Knowledge
* **Unix/Linux command line basics:** Navigating the filesystem (`cd`, `ls`, `pwd`), creating directories (`mkdir`), and editing files from the terminal. 

### Required Accounts
* **GitHub account** (free): Needed to launch the Codespace.

### Nice to Have (Not Required)
* Prior exposure to virtual machines or Docker.
* Basic experience with Python (helpful for understanding the analysis script).

---

## Getting Started: Choose Your Environment

### Option A: GitHub Codespaces (Recommended — Any OS)
**The fastest way to get started.** Works on macOS, Windows, Linux, and Chromebooks via your browser.
1.  Click the green **Code** button at the top of this repository.
2.  Select the **Codespaces** tab and click **Create codespace on main**.
3.  Wait for the codespace to open (usually about a minute). Apptainer is already installed and the workshop's container images are already downloaded.
4.  *Note: No Linux experience is required for setup.*

### Option B: YCRC  HPC Cluster
On YCRC Cluster:
1.  SSH into the cluster.
2.  Load Apptainer: `module load apptainer`.
3.  Clone this repo: `git clone https://github.com/j-demayo/apptainer.git`.

### Option C: Local Linux Machine or VM
If you have a Linux workstation, [WSL2](https://learn.microsoft.com/en-us/windows/wsl/install) (Windows), or [Lima](https://lima-vm.io/) (macOS):
1.  Install Apptainer following the [official guide](https://apptainer.org/docs/admin/main/installation.html).
2.  Clone this repo.

---

## Pre-Workshop Setup Check

Run these commands to confirm your environment is ready:

```bash
# 1. Verify installation
apptainer --version

# If Apptainer is missing in Codespaces, install it:
sudo apt update
sudo apt install -y software-properties-common
sudo add-apt-repository -y ppa:apptainer/ppa
sudo apt update
sudo apt install -y apptainer

# 2. Test that you can pull a container image
apptainer pull test.sif docker://alpine:latest

# 3. Test execution
apptainer exec test.sif echo "Setup check passed!"

# 4. Clean up
rm test.sif

# 5. Verify the dataset is present (ships with the repo)
ls part4-pipeline/data/diabetes.csv
```

**Expected results:**

| Step | What you should see |
|------|-------------------|
| 1 | `apptainer version 1.x.x` |
| 2 | `test.sif` file created (may take a minute) |
| 3 | `Setup check passed!` |
| 5 | `part4-pipeline/data/diabetes.csv` listed |

If any step fails, see the [detailed setup guide](setup/README.md) for troubleshooting.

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
## Next Steps and Resources

### Apptainer Documentation
- Official docs: https://apptainer.org/docs/
- Definition File reference: https://apptainer.org/docs/user/main/definition_files.html

### Docker Hub (as an image source)
- Browse images: https://hub.docker.com/
- Apptainer can pull from Docker Hub: `apptainer pull docker://image:tag`

### Multi-container Workflows
- For complex pipelines with multiple containers, look into workflow managers:
  - [Nextflow](https://www.nextflow.io/) — supports Apptainer natively
  - [Snakemake](https://snakemake.readthedocs.io/) — supports Apptainer natively

### Reproducibility Frameworks
- ENCORE: https://github.com/EDS-Bioinformatics-Laboratory/ENCORE
- The Turing Way: https://the-turing-way.netlify.app/

### Yale HPC Resources
- Yale Center for Research Computing Apptainer video: https://www.youtube.com/watch?v=lq_hDPMA9iA
- Yale Center for Research Computing: https://research.computing.yale.edu/
- YCRC documentation (clusters, software, storage): https://docs.ycrc.yale.edu/
- YCRC training (instructor-led workshops and self-guided learning): https://research.computing.yale.edu/training-overview
- For cluster-specific Apptainer guidance, contact the YCRC support team

## Citation

If you use or adapt these materials, see [CITATION.md](CITATION.md).
