# Project 10: Automated Deployment and Rollback

*SDEV 2300, Module 12. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

Delivery puts a release on the shelf; deployment puts it into service. A safe deployment script never takes the working version down until the new one is ready, checks that the new version is actually healthy, and puts the old version back automatically if it is not. You will write that script and prove it works by deploying a good release and then a deliberately broken one to a staging server.

The staging server is a virtual machine: the GitHub Actions runner that your workflow runs on. The same script would work on a real server reached over SSH; only the trigger changes.

## Part 1: deploy.sh

**What deploy.sh must do**

| Step | Required behavior |
|---|---|
| Usage | `deploy.sh IMAGE`. Without exactly one argument, print the usage to standard error and exit with status 2. |
| Pull | Unless `SKIP_PULL=1`, run `docker pull IMAGE` first. If it fails, log it and exit 1 without touching the running container. |
| Record and stop | Record the image the current container (named `$CONTAINER_NAME`) runs, if there is one, then remove that container. |
| Start | Run IMAGE detached, named `$CONTAINER_NAME`, publishing `$HOST_PORT` to container port 8000, mounting the named volume `$DATA_VOLUME` at `/data`, and passing `--env-file "$ENV_FILE"` only when ENV_FILE is set. |
| Health check | Request `http://localhost:$HOST_PORT/health` with curl up to `$HEALTH_RETRIES` times, `$HEALTH_DELAY` seconds apart. |
| Success | Log `Deployed IMAGE.` and exit 0. |
| Failure | Log the failure, save the new container's last 20 log lines to the deploy log, remove it, start the previous image again, wait until it is healthy, log `Rolled back to PREVIOUS.`, and exit 1. With no previous image, log that and exit 1. |
| Logging | Every message goes to standard output and is appended to `$DEPLOY_LOG`, each line starting with a UTC timestamp. |

The tests in `test_deploy.py` replace `docker` and `curl` with small fake programs, so they can check every decision your script makes without Docker. Run them with `python -m pytest -v test_deploy.py`.

## Part 2: Prove it in a pipeline

This project uses the `APP_SECRET_KEY` repository secret you created in Project 8. Copy `deploy-workflow.yml` to `.github/workflows/p10-deploy.yml` and complete the TODOs. The workflow builds the good release and a broken one (`broken.Dockerfile` starts but never becomes healthy), writes the staging settings from the secret, deploys the good release, deploys the broken release (the step must pass only if deploy.sh rolls it back), and checks that the good release is still serving. It saves `deploy.log` as an artifact.

## Part 3: runbook.md

A runbook tells the person on call exactly what to do. Write one for this deployment: how to deploy a specific version by hand, how to tell whether it worked, how to roll back manually if the script cannot, where the logs are, and who to contact. Use numbered steps and real commands. Then download your run's `deploy-log` artifact and paste the rollback section of it (as text) at the end, with a sentence explaining each line.

## What to submit

Submit the URL of your merged pull request and the URL of a passing deploy workflow run.
