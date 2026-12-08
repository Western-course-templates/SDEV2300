#!/usr/bin/env bash
# deploy.sh: deploy a Mustang Events image to this server, and roll back if it is unhealthy.
#
# Usage: deploy.sh IMAGE
#
# Complete the TODOs. The tests in test_deploy.py replace docker and curl with fakes,
# so they run anywhere: python -m pytest -v test_deploy.py
#
# Settings (environment variables):
#   CONTAINER_NAME  name of the running container      (default mustang-staging)
#   HOST_PORT       port on this server for the app    (default 8080)
#   ENV_FILE        file of settings for the container (optional)
#   DATA_VOLUME     named volume mounted at /data      (default mustang-data)
#   HEALTH_RETRIES  health checks before giving up     (default 15)
#   HEALTH_DELAY    seconds between health checks      (default 2)
#   SKIP_PULL       set to 1 to use a local image      (default 0)
#   DEPLOY_LOG      file to append the log to          (default deploy.log)

set -euo pipefail

CONTAINER_NAME="${CONTAINER_NAME:-mustang-staging}"
HOST_PORT="${HOST_PORT:-8080}"
ENV_FILE="${ENV_FILE:-}"
DATA_VOLUME="${DATA_VOLUME:-mustang-data}"
HEALTH_RETRIES="${HEALTH_RETRIES:-15}"
HEALTH_DELAY="${HEALTH_DELAY:-2}"
SKIP_PULL="${SKIP_PULL:-0}"
DEPLOY_LOG="${DEPLOY_LOG:-deploy.log}"

log() {
    echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*" | tee -a "$DEPLOY_LOG"
}

usage() {
    echo "Usage: $(basename "$0") IMAGE" >&2
}

# TODO 1: write start_container IMAGE: run IMAGE detached, named $CONTAINER_NAME, publishing
#         $HOST_PORT on the host to port 8000 in the container, mounting the volume
#         $DATA_VOLUME at /data (so the database survives deploys), and passing --env-file
#         "$ENV_FILE" only if ENV_FILE is set.

# TODO 2: write wait_healthy: try curl on http://localhost:$HOST_PORT/health up to
#         $HEALTH_RETRIES times, $HEALTH_DELAY seconds apart. Return 0 as soon as one
#         succeeds (and log which attempt), or 1 if none do.

if [[ $# -ne 1 ]]; then
    usage
    exit 2
fi
IMAGE="$1"

log "Deploying $IMAGE as $CONTAINER_NAME on port $HOST_PORT."

# TODO 3: unless SKIP_PULL is 1, pull IMAGE. If the pull fails, log it and exit 1
#         without touching the running container.

# TODO 4: record the image the current container runs (docker inspect --format
#         '{{.Config.Image}}'), if there is one, then remove that container.

# TODO 5: start IMAGE. If it becomes healthy, log "Deployed IMAGE." and exit 0.

# TODO 6: otherwise log the failure, save its last 20 log lines to the deploy log, remove it,
#         and roll back: start the previous image, wait until it is healthy, log
#         "Rolled back to PREVIOUS." (or that the rollback failed), and exit 1.
#         With no previous image, log that and exit 1.
