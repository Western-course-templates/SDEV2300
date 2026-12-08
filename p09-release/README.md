# Project 9: Release Automation

*SDEV 2300, Module 11. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

Continuous delivery means every change that passes the pipeline could be released at the press of a button. In this project the button is a Git tag. When you push a tag such as `p09-v1.2.0`, a workflow tests the code, checks that the version numbers agree, builds the container image, publishes it to GitHub Container Registry as both `1.2.0` and `latest`, and creates a GitHub release whose notes come from `CHANGELOG.md`.

## Versions and changelogs

- The project uses Semantic Versioning: MAJOR.MINOR.PATCH. A fix bumps PATCH, a new feature bumps MINOR, and a change that breaks existing users bumps MAJOR.
- `CHANGELOG.md` follows Keep a Changelog: one section per version, newest first, with headings such as Added, Changed, Fixed, and Security.
- The app's version lives in one place: `VERSION` in `app.py`. The release must refuse to run if the tag and `VERSION` disagree.

## Part 1: release_tools.py

Complete `parse_tag` (turn `p09-v1.2.0` into `1.2.0` and reject anything else), `bump` (compute the next major, minor, or patch version), and `notes_for` (pull one version's section out of the changelog). The command-line part is already written: `python release_tools.py notes p09-v1.2.0` prints the notes or explains what is wrong.

## Part 2: The release workflow

Copy `release-workflow.yml` to `.github/workflows/p09-release.yml` and complete the TODOs in the `release` job: log in to `ghcr.io` with the workflow's own `GITHUB_TOKEN` (passed through an environment variable and `--password-stdin`, never on the command line), build the image with both tags and the `org.opencontainers.image.source` label, push both tags, and create the release with `gh release create`. The job already has the `contents: write` and `packages: write` permissions it needs.

## Part 3: Ship two releases

1. On a branch named `p09-release`, finish Parts 1 and 2 and merge them into `main` through a pull request.
2. Release 1.2.0: on `main`, set `VERSION = "1.2.0"` in `app.py` and add a `## [1.2.0]` section to `CHANGELOG.md` (under Added: release automation). Commit, push, then tag and push the tag:
3. Watch the run in the Actions tab. When it passes, open the repository's **Releases** page and your profile's **Packages** tab to see the results.
4. Release 1.2.1: make a small real fix (for example, improve an error message), bump the patch number in both places, add a `## [1.2.1]` section under Fixed, and release again the same way.
5. Try a mistake on purpose: push a tag `p09-v9.9.9` without changing `VERSION`. The workflow must fail with a clear message, and no release or image may be published. Delete the bad tag afterward (`git push --delete origin p09-v9.9.9`).

**Tag and push a release**

```
git tag -a p09-v1.2.0 -m "Mustang Events 1.2.0"
git push origin p09-v1.2.0
```

## Part 4: release-notes.md

In a short page: explain continuous delivery compared with continuous deployment; describe what your pipeline does, in order, when a tag is pushed; explain how it protects against releasing the wrong version (with evidence from the 9.9.9 run); and say how a user would run version 1.2.0 of your image (`docker run ...`).

## What to submit

Submit the URL of your Releases page and the URL of the container package.

Note: your package is private, like your repository, and counts toward your account's free package storage. You can delete old versions on the package's settings page.
