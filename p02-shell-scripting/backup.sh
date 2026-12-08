#!/usr/bin/env bash
# backup.sh: make a compressed, timestamped backup of a folder and keep only the newest few.
#
# Usage: backup.sh [-k KEEP] SOURCE_DIR DEST_DIR
#
# Read the requirements in README.md, then complete each TODO below.
# Run the tests often: python -m pytest -v

set -euo pipefail

KEEP=5

usage() {
    echo "Usage: $(basename "$0") [-k KEEP] SOURCE_DIR DEST_DIR" >&2
    echo "  -k KEEP  number of backups of SOURCE_DIR to keep (default 5)" >&2
}

# TODO 1: Read the optional -k KEEP option with getopts.
#         Any other option prints the usage and exits with status 1.

# TODO 2: Check that exactly two arguments remain (SOURCE_DIR and DEST_DIR),
#         and that KEEP is a positive whole number. Otherwise print the usage
#         and exit with status 1.

# TODO 3: If SOURCE_DIR is not a folder, print an error to standard error
#         and exit with status 2.

# TODO 4: Create DEST_DIR if it does not exist, then create the archive
#         DEST_DIR/backup-NAME-YYYYMMDD-HHMMSS.tar.gz, where NAME is the
#         source folder's name. Print "Created " followed by the archive path.

# TODO 5: Delete the oldest backups of this source folder in DEST_DIR so that
#         only the newest KEEP remain. Print "Removed " and the path of each
#         file you delete.
