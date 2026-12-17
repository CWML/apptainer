# Codespaces image for the Apptainer workshop.
# Apptainer is installed here (at image build time) so Codespaces prebuilds
# cache it and students don't wait for an install when they open a codespace.
FROM mcr.microsoft.com/devcontainers/base:ubuntu-24.04

ARG DEBIAN_FRONTEND=noninteractive

RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get install -y --no-install-recommends software-properties-common \
    && add-apt-repository -y ppa:apptainer/ppa \
    && apt-get update \
    && apt-get install -y --no-install-recommends \
        apptainer \
        fuse2fs \
        squashfuse \
        uidmap \
    && rm -rf /var/lib/apt/lists/*

# Subordinate UID/GID ranges so `apptainer build --fakeroot` works for the
# default Codespaces user.
RUN for f in /etc/subuid /etc/subgid; do \
        grep -q '^vscode:' "$f" || echo 'vscode:100000:65536' >> "$f"; \
    done
