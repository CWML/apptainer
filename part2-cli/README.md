# Part 2: Hands-on with the Apptainer CLI

**Duration:** 25 minutes
**Format:** Live coding / follow along

## Overview

In this section you will pull a container image, explore it interactively, and run commands inside it — all from the command line.

## 2.1 Pulling an Image from Docker Hub

Apptainer can pull images directly from Docker Hub and convert them to its `.sif` format.

```bash
apptainer pull ubuntu.sif docker://ubuntu:22.04
```

This downloads the Ubuntu 22.04 Docker image and converts it into a single portable file. Inspect the result:

```bash
ls -lh ubuntu.sif
```

Notice that the entire operating system image is a single file on your filesystem. You can copy, move, or share this file just like any other.

## 2.2 Interactive Shell

Open an interactive shell inside the container:

```bash
apptainer shell ubuntu.sif
```

You are now inside the container. Try exploring:

```bash
cat /etc/os-release
```

You should see Ubuntu 22.04 information, regardless of what OS your host machine runs.

```bash
whoami
```

Notice that your **username is the same** as on the host system. This is a key difference from Docker — Apptainer does not give you root access inside the container.

```bash
pwd
```

Your current working directory is accessible. Apptainer automatically mounts your current directory and home directory by default.

To exit the container shell:

```bash
exit
```

## 2.3 Executing a Single Command

Instead of opening an interactive shell, you can run a single command with `exec`:

```bash
apptainer exec ubuntu.sif echo "Hello from inside the container"
```

```bash
apptainer exec ubuntu.sif cat /etc/os-release
```

This is how you will run scripts inside a container in practice — no need for an interactive session.

## 2.4 Container Lifecycle

Unlike Docker, Apptainer containers are ephemeral by default. There is no persistent container to start, stop, or remove. When your command or shell session ends, the container is gone.

Compare this to Docker's workflow:

| Action | Docker | Apptainer |
|--------|--------|-----------|
| Start interactive session | `docker run -it ubuntu bash` | `apptainer shell ubuntu.sif` |
| Run a command | `docker run ubuntu echo "hi"` | `apptainer exec ubuntu.sif echo "hi"` |
| List running containers | `docker ps` | Not needed — containers don't persist |
| Clean up stopped containers | `docker rm ...` | Not needed — nothing to clean up |

## 2.5 Inspecting an Image

View metadata about an image:

```bash
apptainer inspect ubuntu.sif
```

View the definition file used to build an image (if available):

```bash
apptainer inspect --deffile ubuntu.sif
```

## Exercises

1. Pull the `alpine:latest` image from Docker Hub. How does its file size compare to the Ubuntu image?

   ```bash
   apptainer pull alpine.sif docker://alpine:latest
   ls -lh alpine.sif ubuntu.sif
   ```

2. Open a shell in the Alpine container. What happens when you try to run `apt-get`? Why?

3. Use `apptainer exec` to check the Python version inside the Ubuntu container. What happens?

   ```bash
   apptainer exec ubuntu.sif python3 --version
   ```

   (Python is not installed in the base Ubuntu image — this motivates Part 3.)

## Key Commands Reference

| Command | Purpose |
|---------|---------|
| `apptainer pull <name>.sif docker://<image>:<tag>` | Pull and convert a Docker image |
| `apptainer shell <image>.sif` | Open an interactive shell in a container |
| `apptainer exec <image>.sif <command>` | Run a single command in a container |
| `apptainer inspect <image>.sif` | View image metadata |
| `apptainer inspect --deffile <image>.sif` | View the definition file of an image |
