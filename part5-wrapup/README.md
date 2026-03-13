# Part 5: Wrap-up and Best Practices

**Duration:** 5 minutes
**Format:** Discussion

## What You Accomplished

In this workshop you:

1. Learned why containerization matters for reproducible research
2. Pulled and explored container images using the Apptainer CLI
3. Wrote a Definition File to create a custom research environment
4. Ran a complete biomedical data analysis pipeline inside a container
5. Produced reproducible results that anyone can recreate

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

### Your Institution's HPC Resources
- Contact your research computing team for cluster-specific guidance on using Apptainer
- Many institutions offer office hours or consultations for containerization help
