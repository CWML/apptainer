# Part 4: The Reproducible Pipeline Project

**Duration:** 30 minutes
**Format:** Hands-on exercise

## Overview

You now have a custom container image (`biomed-viz.sif`) with Python, Pandas, Seaborn, and Matplotlib. In this section you will use it to run a complete data analysis pipeline on a real biomedical dataset — the Pima Indians Diabetes Database.

## 4.1 The Scenario

You are a researcher who needs to:

1. **Load** a clinical dataset containing patient vitals
2. **Clean** the data (handle missing values)
3. **Compute** summary statistics
4. **Visualize** the relationship between BMI and blood pressure, colored by diabetes outcome
5. **Save** all results to an output directory

The catch: you need this analysis to be **reproducible** — anyone with the same `.sif` file and dataset should get identical results, regardless of their machine.

## 4.2 Retrieve the Dataset

If you haven't already, follow the instructions in [`data/README.md`](data/README.md) to download the Pima Indians Diabetes dataset.

Verify the file is in place:

```bash
ls -l data/diabetes.csv
```

## 4.3 Review the Pipeline Script

Open [`analyze.py`](analyze.py) and review what it does:

1. Reads `data/diabetes.csv` using Pandas
2. Filters out rows with missing values encoded as `0` (a known issue in this dataset)
3. Generates descriptive statistics and writes them to `output/summary_stats.txt`
4. Creates a scatter plot of BMI vs. Blood Pressure, colored by diabetes outcome
5. Saves the plot to `output/bmi_vs_bp_plot.png`

## 4.4 Understanding Bind Mounts

The container's filesystem is **read-only**. To get data in and results out, we use **bind mounts** — connections between directories on your host machine and paths inside the container.

Apptainer automatically mounts:

- Your **current working directory**
- Your **home directory**
- `/tmp`

For explicit control (and best practice), use the `--bind` or `-B` flag:

```
--bind <host_path>:<container_path>
```

This means: "Make `<host_path>` on my machine accessible at `<container_path>` inside the container."

## 4.5 Run the Pipeline

Make sure you are in the `part4-pipeline/` directory:

```bash
cd part4-pipeline/
```

Copy the built image from Part 3 (if not already here):

```bash
cp ../part3-building/biomed-viz.sif .
```

Create the output directory if it doesn't exist:

```bash
mkdir -p output
```

Run the pipeline:

```bash
apptainer run --bind $(pwd):/app --pwd /app biomed-viz.sif analyze.py
```

Let's break down this command:

| Flag | Purpose |
|------|---------|
| `apptainer run` | Execute the container's `%runscript` |
| `--bind $(pwd):/app` | Mount the current directory to `/app` inside the container |
| `--pwd /app` | Set the working directory inside the container to `/app` |
| `biomed-viz.sif` | The container image to use |
| `analyze.py` | Passed to the `%runscript` as `$@` → becomes `python3 analyze.py` |

## 4.6 Verify the Results

Check that the output files were created:

```bash
ls -l output/
```

You should see:

- `output/summary_stats.txt` — descriptive statistics for the clinical variables
- `output/bmi_vs_bp_plot.png` — scatter plot visualization

View the summary statistics:

```bash
cat output/summary_stats.txt
```

Open the plot using your system's image viewer:

```bash
# On macOS (if local):
open output/bmi_vs_bp_plot.png

# In GitHub Codespaces:
# Click the file in the VS Code Explorer panel (left sidebar) under
# part4-pipeline/output/bmi_vs_bp_plot.png — it will open in a preview tab.

# From a remote cluster, use scp to copy to your local machine:
# scp user@cluster:~/apptainer/part4-pipeline/output/bmi_vs_bp_plot.png .
```

## 4.7 Why This Is Reproducible

Consider what you just did:

- The **data** is a versioned, publicly available dataset with documented provenance
- The **code** (`analyze.py`) is version-controlled in this repository
- The **environment** (OS, Python version, library versions) is frozen in `biomed-viz.sif`
- The **execution** is a single, documented command

Anyone can take these three components — the data, the code, and the `.sif` file — and reproduce your exact results on any Linux machine with Apptainer installed.

## Exercises

1. Modify `analyze.py` to create a second plot (e.g., Age vs. Glucose). Rerun the pipeline — you don't need to rebuild the container because the code is bind-mounted.

   The second plot code is already in `analyze.py`, just commented out. Select the block and uncomment it:
   - **Mac:** `Cmd+K, Cmd+U`
   - **Windows/Linux:** `Ctrl+K, Ctrl+U`

   To re-comment a selection: `Cmd+K, Cmd+C` (Mac) or `Ctrl+K, Ctrl+C` (Windows/Linux).

2. Run the pipeline using `exec` instead of `run`:
   ```bash
   apptainer exec --bind $(pwd):/app --pwd /app biomed-viz.sif python3 analyze.py
   ```
   What is the difference?

   `run` executes the `%runscript` defined in the `.def` file — in this case it prints `"Starting the Reproducible Biomedical Pipeline..."` before calling `python3`. `exec` bypasses the runscript entirely and runs your command directly, so no banner appears. Use `run` when the image has a defined entry point; use `exec` when you want full control over what runs.

3. Try running the analysis *without* a bind mount. What happens? Why?
