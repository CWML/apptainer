# Part 3: Building a Custom Research Environment

**Duration:** 30 minutes
**Format:** Live coding / follow along

## Overview

In Part 2 you saw that the base Ubuntu image doesn't include Python. In this section you will write an Apptainer Definition File (`.def`) to build a custom image with everything needed for biomedical data analysis.

## 3.1 What Is a Definition File?

A Definition File is a plain-text recipe that tells Apptainer:

1. **What base image to start from** (the `Header`)
2. **What software to install** (the `%post` section)
3. **What environment to configure** (the `%environment` section)
4. **What to do when the container runs** (the `%runscript` section)
5. **What metadata to attach** (the `%labels` section)

This is analogous to Docker's `Dockerfile`, but with a different syntax.

## 3.2 Walkthrough: `biomed-viz.def`

Open the file [`biomed-viz.def`](biomed-viz.def) in this directory. Let's examine it section by section.

### Header

```
Bootstrap: docker
From: python:3.10-slim
```

- **Bootstrap:** Tells Apptainer where the base image comes from. `docker` means we are pulling from Docker Hub.
- **From:** The specific image. `python:3.10-slim` is a lightweight Debian-based Linux image with Python 3.10 pre-installed. The `slim` variant strips out unnecessary files to reduce image size.

### `%post` — Build-time Setup

```
%post
    apt-get update && apt-get install -y --no-install-recommends procps
    rm -rf /var/lib/apt/lists/*
    pip install --no-cache-dir pandas seaborn matplotlib
```

This section runs **during the build** (not at runtime). It:

1. Updates the package manager and installs `procps` (provides `ps`, useful for debugging)
2. Cleans up the package cache to reduce image size
3. Installs the Python libraries we need for analysis

### `%environment` — Runtime Configuration

```
%environment
    export LC_ALL=C
    export MPLCONFIGDIR=/tmp
```

These environment variables are set every time the container runs:

- `LC_ALL=C` prevents locale-related warnings
- `MPLCONFIGDIR=/tmp` tells Matplotlib to write its config to a writable location (the container filesystem is read-only)

### `%runscript` — Default Execution

```
%runscript
    echo "Starting the Reproducible Biomedical Pipeline..."
    python3 "$@"
```

This defines what happens when you use `apptainer run`. The `"$@"` passes through any arguments, so `apptainer run biomed-viz.sif analyze.py` will execute `python3 analyze.py`.

### `%labels` — Metadata

```
%labels
    Author MedicalLibraryTeam
    Version v1.0
    Description Data science environment for biomedical analysis
```

Metadata that can be viewed later with `apptainer inspect`.

## 3.3 Building the Image

From this directory (`part3-building/`), run:

```bash
apptainer build --fakeroot biomed-viz.sif biomed-viz.def
```

> **Note:** The `--fakeroot` flag allows you to build images without true root access. If your system does not support `--fakeroot`, ask your system administrator or try building with `sudo` if on a personal machine.

The build process will:

1. Download the `python:3.10-slim` Docker image
2. Execute the `%post` commands (install packages)
3. Package everything into `biomed-viz.sif`

This takes a few minutes. Watch the output — you can see each step executing.

## 3.4 Verify the Build

Test that your image works:

```bash
apptainer exec biomed-viz.sif python3 -c "import pandas; import seaborn; print('All libraries loaded successfully')"
```

Check the metadata:

```bash
apptainer inspect biomed-viz.sif
```

Check the image size:

```bash
ls -lh biomed-viz.sif
```

## 3.5 Build Caching

Apptainer caches downloaded layers. If you modify the `%post` section and rebuild, the base image won't need to be re-downloaded. This speeds up iterative development.

The cache is stored in `~/.apptainer/cache/` by default. To clear it:

```bash
apptainer cache clean
```

## Exercises

1. Add the `scipy` library to the `%post` section and rebuild. What changes in the output?

   ```bash
   apptainer build --fakeroot biomed-viz.sif biomed-viz.def
   ```
2. Use `apptainer inspect --deffile biomed-viz.sif` to verify your definition file is embedded in the image.
3. Open an interactive shell in the image and verify the Python version and installed packages:
   ```bash
   apptainer shell biomed-viz.sif
   python3 --version
   pip list
   exit
   ```

## Key Concepts

| Concept | Description |
|---------|-------------|
| Definition File (`.def`) | Plain-text recipe for building an Apptainer image |
| `Bootstrap` | Specifies the source of the base image (e.g., `docker`, `library`) |
| `%post` | Commands run during build — install software here |
| `%environment` | Environment variables set at runtime |
| `%runscript` | Default command when using `apptainer run` |
| `%labels` | Image metadata |
| `--fakeroot` | Build without root by emulating root privileges |
