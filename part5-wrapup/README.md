# Part 5: Wrap-up and Best Practices

**Duration:** 5 minutes
**Format:** Discussion

## Your Research Workflow Beyond This Workshop

The skills you practiced today map directly onto how containerized research works in the real world. Below are checklists for the four most common setups. Find the one that matches how you work.

---

### Which path fits you?

| I have... | Use this path |
|-----------|--------------|
| Mac or Windows + HPC cluster access | [Path 1: Codespace → HPC](#path-1-codespace--hpc-recommended-for-most-researchers) |
| Mac or Windows, no HPC | [Path 2: Codespace only](#path-2-codespace-only-no-hpc) |
| Mac or Windows, want fully local setup | [Path 3: Local VM → HPC](#path-3-local-vm--hpc-no-codespace) |
| Already on Linux / SSH'd into cluster | [Path 4: HPC directly](#path-4-hpc-only) |

---

### Path 1: Codespace → HPC (Recommended for most researchers)

Build and test your container in Codespaces, then move the `.sif` to the cluster for real compute jobs.

**Setup (once per project):**
- [ ] Create a GitHub repo for your project
- [ ] Add a `.devcontainer/` configuration (copy from this workshop repo)
- [ ] Open a Codespace — Apptainer is ready in ~3-5 minutes

**For each new analysis environment:**
- [ ] Write your `.def` file in the Codespace editor
- [ ] Build: `apptainer build --fakeroot my-env.sif my-env.def`
- [ ] Test locally: `apptainer exec my-env.sif python my_script.py`
- [ ] Commit the `.def` file to Git (not the `.sif` — it's too large)
- [ ] Copy the `.sif` to the cluster: `scp my-env.sif yournetid@cluster.university.edu:~/containers/`

**Running on the cluster:**
- [ ] SSH into the cluster
- [ ] Clone your repo: `git clone https://github.com/yourname/yourproject.git`
- [ ] Run with bind mount: `apptainer run --bind $(pwd):/app --pwd /app ~/containers/my-env.sif my_script.py`
- [ ] Submit via SLURM: add `apptainer run ...` inside your `#SBATCH` job script

---

### Path 2: Codespace only (no HPC)

Everything runs in the Codespace. Good for learning, lighter analyses, or if you don't have cluster access yet.

- [ ] Open a Codespace on your repo
- [ ] Write your `.def` file, build, and test — all in the same environment
- [ ] Use bind mounts to keep data and results in your repo directory
- [ ] View output images by clicking them in the VS Code file explorer (the `open` command won't work — click the file instead)
- [ ] Commit your `.def` file and results to Git before closing the Codespace
- [ ] Remember: Codespaces pause after 30 min of inactivity and are deleted after prolonged idle; don't store anything you haven't pushed

---

### Path 3: Local VM → HPC (no Codespace)

For researchers who want a fully offline development environment on their own machine.

**Mac users:**
- [ ] Install [Lima](https://lima-vm.io/): `brew install lima`
- [ ] Start a Linux VM: `limactl start` then `limactl shell default`
- [ ] Inside Lima: install Apptainer via the [official guide](https://apptainer.org/docs/admin/main/installation.html)

**Windows users:**
- [ ] Enable WSL2 and install Ubuntu from the Microsoft Store
- [ ] Inside WSL2: install Apptainer via the [official guide](https://apptainer.org/docs/admin/main/installation.html)

**After Apptainer is running locally:**
- [ ] Clone your project repo
- [ ] Write and build your `.def` file: `apptainer build --fakeroot my-env.sif my-env.def`
- [ ] Test locally with your data
- [ ] Copy `.sif` to cluster: `scp my-env.sif yournetid@cluster.university.edu:~/containers/`
- [ ] Commit the `.def` file to Git

---

### Path 4: HPC only

You're already on Linux. Build and run everything directly on the cluster.

- [ ] SSH into the cluster
- [ ] Load Apptainer: `module load apptainer`
- [ ] Clone your repo: `git clone https://github.com/yourname/yourproject.git`
- [ ] Build from a **login node** (compute nodes often lack internet): `apptainer build --fakeroot my-env.sif my-env.def`
- [ ] Test interactively: `apptainer shell my-env.sif`
- [ ] Run in a job: add `apptainer run --bind ...` to your SLURM `#SBATCH` script
- [ ] If `--fakeroot` is unavailable, ask your sysadmin to enable it, or build in Codespaces and `scp` the `.sif` over

---

## What You Accomplished

In this workshop you:

1. **Explained** the core differences between containers and virtual machines, and why Apptainer is preferred over Docker in secure HPC environments
2. **Executed** fundamental Apptainer CLI commands to pull remote images, explore containers interactively, and run non-interactive commands
3. **Constructed** an Apptainer Definition File (`.def`) to build a custom Linux environment containing specific biomedical libraries
4. **Analyzed** a biomedical dataset by binding local data into a containerized pipeline and extracting reproducible visualized results
5. **Evaluated** a research workflow's reproducibility based on environment documentation, image portability, and data provenance

## Housekeeping: Cleaning Up

Container images and cached layers can consume disk space. To reclaim space:

```bash
# Remove SIF files you no longer need
rm ubuntu.sif alpine.sif

# Clear the Apptainer download cache
apptainer cache clean
```

Check your cache size:

```bash
apptainer cache list
```

## Sharing Your Work

### Sharing `.sif` Files

Because Apptainer images are single files, sharing is straightforward:

- **With collaborators:** `scp`, shared drives, or cloud storage (Box, Google Drive, Dropbox)
- **For publication:** Upload to [Zenodo](https://zenodo.org/) alongside your data and manuscript to get a DOI
- **Within your institution:** Place on a shared filesystem accessible from the HPC cluster

### Sharing Definition Files

For long-term reproducibility, share the `.def` file alongside the `.sif` image. The `.def` file is human-readable documentation of exactly how the environment was built. Anyone can rebuild the image from the `.def` file.

## Best Practices for Reproducible Containerized Research

1. **Version your Definition Files** in Git alongside your analysis code
2. **Pin dependency versions** when possible (e.g., `pip install pandas==2.1.0` instead of `pip install pandas`)
3. **Document your data provenance** — where it came from, when it was retrieved, any preprocessing
4. **Use bind mounts explicitly** (`--bind`) rather than relying on automatic home directory mounting
5. **Test your pipeline** by cloning the repo on a different machine and running it from scratch
6. **Archive your `.sif` file** if exact bit-for-bit reproducibility matters (rebuilding from a `.def` may produce slightly different results if upstream packages change)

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
