# Pre-Workshop Setup

Complete these steps **before** attending the workshop to ensure your environment is ready.

## 1. Verify Apptainer Installation

Apptainer should be available on your institution's HPC cluster or Linux workstation. Verify by running:

```bash
apptainer --version
```

You should see output like `apptainer version 1.3.x` or similar. If Apptainer is not installed, see the [installation options](#installation-options) below.

## 2. Verify Internet Access (for pulling images)

The workshop requires pulling container images from Docker Hub. Confirm you can reach external registries:

```bash
apptainer pull --help
```

If your institution restricts network access on compute nodes, plan to run the `pull` and `build` steps from a login node or local workstation.

## 3. Clone This Repository

```bash
git clone https://github.com/[organization]/apptainer.git
cd apptainer
```

## 4. Create the Output Directory

```bash
mkdir -p part4-pipeline/output
```

## 5. Download the Dataset

Follow the instructions in [part4-pipeline/data/README.md](../part4-pipeline/data/README.md) to retrieve the Pima Indians Diabetes dataset before the workshop.

## Installation Options

If Apptainer is not already available on your system:

### On an HPC Cluster
Contact your system administrator — Apptainer is commonly pre-installed. Try:

```bash
module avail apptainer
module load apptainer
```

### On a Local Linux Machine
Follow the official installation guide: https://apptainer.org/docs/admin/main/installation.html

### On macOS or Windows
Apptainer runs natively on Linux. For macOS/Windows users:
- Use a Linux virtual machine (e.g., via [Vagrant](https://apptainer.org/docs/admin/main/installation.html#installation-on-windows-or-mac) or [Lima](https://lima-vm.io/))
- Use your institution's remote Linux resources via SSH

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `command not found: apptainer` | Check if it needs to be loaded as a module (`module load apptainer`) |
| Permission denied on build | Try using the `--fakeroot` flag: `apptainer build --fakeroot ...` |
| Network errors during pull | You may be on a restricted node — try from a login node |
| Disk space errors | Check your quota with `quota` or `df -h` — SIF files can be several hundred MB |
