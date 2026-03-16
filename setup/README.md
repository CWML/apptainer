# Pre-Workshop Setup

Complete these steps **before** attending the workshop to ensure your environment is ready.

## Option A: GitHub Codespaces (Recommended)

This is the easiest path — works on **any operating system** (macOS, Windows, Linux, Chromebook). Apptainer is pre-installed automatically.

### Step 1: Launch the Codespace

1. Go to the [workshop repository](https://github.com/j-demayo/apptainer) on GitHub
2. Click the green **Code** button
3. Select the **Codespaces** tab
4. Click **Create codespace on main**
5. Wait for the environment to build (~3-5 minutes on first launch)

The setup script installs Apptainer and configures the environment automatically. When it finishes, you'll see a message confirming the Apptainer version.

### Step 2: Verify the Setup

In the Codespace terminal:

```bash
apptainer --version

# If Apptainer is missing, install it:
sudo apt update
sudo apt install -y software-properties-common
sudo add-apt-repository -y ppa:apptainer/ppa
sudo apt update
sudo apt install -y apptainer

apptainer exec docker://alpine:latest echo "Apptainer is working!"
```

### Step 3: Download the Dataset

Follow the instructions in [part4-pipeline/data/README.md](../part4-pipeline/data/README.md) to download the Pima Indians Diabetes dataset from Kaggle.

> **Tip:** You can upload the downloaded CSV directly into the Codespace by dragging it into the file explorer panel, or using the terminal.

### Codespace Free Tier Notes

- GitHub provides **120 core-hours/month** free (60 hours on a 2-core machine)
- Codespaces **pause automatically** after 30 minutes of inactivity
- To resume: go to https://github.com/codespaces and click on your codespace
- To delete when done: click the `...` menu next to the codespace and select **Delete**

---

## Option B: HPC Cluster

If your university provides a shared Linux cluster with Apptainer:

### Step 1: Connect and Load Apptainer

```bash
# SSH into your cluster
ssh yournetid@cluster.university.edu

# Check if Apptainer is available as a module
module avail apptainer
module load apptainer
apptainer --version
```

### Step 2: Clone the Repository

```bash
git clone https://github.com/j-demayo/apptainer.git
cd apptainer
```

### Step 3: Create the Output Directory

```bash
mkdir -p part4-pipeline/output
```

### Step 4: Download the Dataset

Follow the instructions in [part4-pipeline/data/README.md](../part4-pipeline/data/README.md).

> **Note:** If your cluster restricts internet access on compute nodes, run `pull` and `build` commands from a login node.

---

## Option C: Local Linux Machine or VM

### Step 1: Install Apptainer

Follow the official installation guide: https://apptainer.org/docs/admin/main/installation.html

### Step 2: Clone and Set Up

```bash
git clone https://github.com/j-demayo/apptainer.git
cd apptainer
mkdir -p part4-pipeline/output
```

### Step 3: Download the Dataset

Follow the instructions in [part4-pipeline/data/README.md](../part4-pipeline/data/README.md).

### macOS Users

Apptainer runs natively on Linux only. Your options:

- **GitHub Codespaces** (Option A) — recommended, no setup needed
- **Lima VM:** https://lima-vm.io/ — lightweight Linux VMs for macOS
- **SSH to your institution's cluster** (Option B)

### Windows Users

- **GitHub Codespaces** (Option A) — recommended, no setup needed
- **WSL2 (Windows Subsystem for Linux):** Install Ubuntu via WSL2, then install Apptainer inside it. See https://learn.microsoft.com/en-us/windows/wsl/install
- **SSH to your institution's cluster** (Option B)

---

## Pre-Workshop Setup Check

Regardless of which option you chose, run this checklist to confirm everything works:

```bash
# 1. Apptainer is installed
apptainer --version

# 2. Can pull an image
apptainer pull test.sif docker://alpine:latest

# 3. Can run a command in a container
apptainer exec test.sif echo "Setup check passed!"

# 4. Clean up
rm test.sif

# 5. Dataset is downloaded
ls part4-pipeline/data/diabetes.csv
```

All five steps should complete without errors.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `command not found: apptainer` | On a cluster: `module load apptainer`. In Codespaces: wait for setup to finish. |
| Permission denied on build | Use the `--fakeroot` flag: `apptainer build --fakeroot ...` |
| Network errors during pull | On a cluster, try from a login node. In Codespaces, check your internet connection. |
| Disk space errors | Check quota with `quota` or `df -h`. In Codespaces, clean cache: `apptainer cache clean` |
| Codespace build fails | Delete the codespace and create a new one. If it persists, file an issue on this repo. |
| FUSE errors in Codespace | The devcontainer is configured with `--privileged` to handle this. Recreate the codespace if needed. |
