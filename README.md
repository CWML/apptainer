# Introduction to Apptainer for Reproducible Biomedical Research

A 2-hour hands-on workshop for researchers and library staff at research universities.

## Workshop Overview

This workshop introduces [Apptainer](https://apptainer.org/) (formerly Singularity), the container platform designed for shared computing and High-Performance Computing (HPC) environments. Participants will progress from understanding containerization concepts to building and running a reproducible biomedical data analysis pipeline inside a container.

**Duration:** 2 Hours
**Target Audience:** Medical library staff, researchers, and bioinformaticians utilizing shared computing resources
**Prerequisites:** Basic Unix/Linux command-line navigation (e.g., `cd`, `ls`, `mkdir`, file management). Completion of a Unix basics course or equivalent experience is recommended.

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

## Getting Started

Before the workshop, complete the setup instructions in the [setup guide](setup/README.md).

## Repository Structure

```
apptainer/
├── README.md                 # This file — workshop landing page
├── LICENSE
├── CITATION.md
├── setup/                    # Pre-workshop installation and setup
├── part1-concepts/           # Containerization concepts and context
├── part2-cli/                # Hands-on Apptainer CLI exercises
├── part3-building/           # Writing and building Definition Files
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
