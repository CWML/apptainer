#!/usr/bin/env bash
# Pull the images the workshop uses into Apptainer's cache.
# Runs as updateContentCommand, so a Codespaces prebuild keeps the cache and
# students' `apptainer pull` / `apptainer build` steps start from cached layers.
# The .sif files go to a temp folder and are deleted: students still create
# their own in class, they just don't wait on the download.
set -euo pipefail

images=(
    docker://alpine:latest        # setup check, part 2 exercise
    docker://ubuntu:22.04         # part 2
    docker://python:3.10-slim     # base of part3-building/biomed-viz.def
)

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

for img in "${images[@]}"; do
    echo "Caching $img"
    apptainer pull --force "$tmp/image.sif" "$img"
    rm -f "$tmp/image.sif"
done

mkdir -p part4-pipeline/output
apptainer cache list
