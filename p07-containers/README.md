# Project 7: Containerizing the App

*SDEV 2300, Module 9. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

"It works on my machine" stops being a problem when the machine is part of the package. A container image bundles the app with the exact operating system files, Python version, and libraries it needs, so it runs the same way everywhere. You will write the Dockerfile, a smoke-test script that checks a running copy of the app, and a short comparison of containers and virtual machines.

Your cloud development environment may not be able to run Docker itself. That is fine: the provided workflow builds and runs your container on a GitHub-hosted virtual machine, which is exactly how a CI server would do it.

## Part 1: The Dockerfile

Complete the TODOs in `Dockerfile` and `.dockerignore`. The finished image must: start from `python:3.12-slim`; install dependencies before copying the code (so that layer is cached); copy only `app.py` and `db.py`; run as a non-root user named `appuser` with a writable `/data` folder and `DATABASE_PATH=/data/events.db`; expose port 8000; include a `HEALTHCHECK` written in Python; and start the app with gunicorn.

## Part 2: smoke_test.sh

A smoke test is a quick check that a freshly started system basically works. Complete `smoke_test.sh`: given a base URL, it checks `/health`, creates an event, confirms the event is listed, and checks the home page, printing `PASS:` for each check. On the first failure it prints `FAIL:` to standard error and exits with status 1. The tests in `test_smoke.py` start a real copy of the app (no Docker needed) and run your script against it, including against broken servers.

## Part 3: Run it in CI

Copy `container-workflow.yml` to `.github/workflows/p07-container.yml`. It is complete: it lints your Dockerfile with hadolint, builds the image, starts a container, waits for Docker to report it healthy, runs your smoke test, and prints the container's logs and the image size.

## Part 4: virtualization.md

Answer each question in a short paragraph, using evidence from your own workflow logs where you can:

1. What does a virtual machine virtualize, and what does a container virtualize? What does each share with its host?
2. What is a hypervisor? Give an example of a type 1 and a type 2 hypervisor.
3. Your container ran inside a GitHub Actions runner, which is itself a virtual machine. Describe the layers, from physical hardware to your Python code.
4. What is the difference between an image, a container, and a registry?
5. Why does the Dockerfile copy `requirements.txt` and install packages before copying the code? Find evidence of layer caching in a build log (look for `CACHED`) and quote it.
6. Why should the app run as a non-root user inside the container?
7. How large is your image? Name one way to make it smaller.

## Steps

1. Create a branch named `p07-containers` and change into the folder. Complete Part 2 first, running `python -m pytest -v test_smoke.py`.
2. Complete Part 1, add the workflow (Part 3), push, and fix anything the run reports. Run it at least twice so the second build shows cached layers.
3. Write `virtualization.md`, then open a pull request and merge it once the checks pass.

## What to submit

Submit the URL of your merged pull request and the URL of a passing workflow run.
