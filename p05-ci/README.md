# Project 5: Continuous Integration with GitHub Actions

*SDEV 2300, Module 6. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

Continuous integration (CI) means every change is automatically built and tested on a clean machine as soon as it is pushed, so problems are found in minutes instead of weeks. In this project you write a GitHub Actions workflow for the Mustang Events app. Each run takes place on a fresh virtual machine that GitHub creates for the job and deletes afterward.

## The workflow

Copy `ci-workflow.yml` to `.github/workflows/p05-ci.yml` at the top of your repository (create the folders if they do not exist). Then complete each TODO:

1. **Triggers:** run on pull requests as well as pushes, using the same `paths` filter, so the workflow only runs when this project changes.
2. **Matrix:** test on Python 3.11, 3.12, and 3.13. GitHub runs one job per version, in parallel.
3. **Caching:** set `cache: pip` and `cache-dependency-path: p05-ci/requirements-dev.txt` on the setup-python step, so packages are not downloaded from scratch every time.
4. **Install:** install everything in `requirements-dev.txt`.
5. **Lint:** run `ruff check .` and `ruff format --check .`.
6. **Test:** run `python -m pytest -v --junitxml=test-results.xml`.
7. **Artifact:** add a step with `if: always()` that uses `actions/upload-artifact@v6` to save `p05-ci/test-results.xml` under the name `test-results-python-` followed by the version.

Quote every Python version ("3.11", not 3.11). Project 6 shows why.

## Steps

1. Create a branch named `p05-ci`. Add and complete the workflow file. Commit and push the branch.
2. Open the **Actions** tab on GitHub. Watch the run, open each of the three jobs, and expand the steps. If a job fails, read its log, fix the problem, and push again.
3. Open a pull request into `main`. The three checks appear at the bottom of the pull request.
4. Prove the CI catches problems: on the same branch, change `MAX_TITLE` in `app.py` from 100 to 10, commit, and push. The tests fail on all three versions. Then change it back, commit, and push. All checks pass again.
5. Add a status badge for the workflow to the top of the repository's main `README.md`. On the workflow's page in the Actions tab, the **...** menu has **Create status badge**. Give the badge image meaningful alt text such as `P05 CI status`.
6. Write `ci.md`: a short explanation of what happens, step by step, from your `git push` to the passing check, and what the cache saved (compare the install step's time with and without a cache hit).
7. Merge the pull request once all checks pass.

## What to submit

Submit the URL of your merged pull request and the URL of one successful workflow run.
