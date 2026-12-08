# SDEV 2300: DevOps

This repository holds the starter files and instructions for every project in SDEV 2300, DevOps, at Western Wyoming Community College. Create your own private copy from the course template, as described in the Module 1 setup assignment, and do all of your work here.

## Getting started

In your cloud development environment, open a terminal and run:

```
cd SDEV2300
python -m pip install -r requirements-dev.txt
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Use the email address on your GitHub account, or your GitHub no-reply address (GitHub Settings, then Emails). The tools include pytest, Ruff, and ShellCheck.

## Projects

**Projects in this repository**

| Project | Module | Folder | Title |
|---|---|---|---|
| Project 1 | 2 | `p01-linux/` | Linux Command Line Investigation |
| Project 2 | 3 | `p02-shell-scripting/` | Shell Scripting: A Backup Tool |
| Project 3 | 4 | `p03-logs/` | Analyzing Log Files |
| Project 4 | 5 | `p04-automation/` | Automating the Developer Workflow |
| Project 5 | 6 | `p05-ci/` | Continuous Integration with GitHub Actions |
| Project 6 | 7 | `p06-fix-the-pipeline/` | Troubleshooting a Broken Pipeline |
| Project 7 | 9 | `p07-containers/` | Containerizing the App |
| Project 8 | 10 | `p08-config/` | Configuration, Secrets, and Docker Compose |
| Project 9 | 11 | `p09-release/` | Release Automation |
| Project 10 | 12 | `p10-deploy/` | Automated Deployment and Rollback |
| Project 11 | 13 | `p11-monitoring/` | Monitoring and Diagnosing Automation Problems |
| Final, Sprint 1 | 14 | `final-project/` | Final Project, Sprint 1: Design and Continuous Integration |
| Final, Sprint 2 | 15 | `final-project/` | Final Project, Sprint 2: Delivery, Deployment, and Demo |

Each project folder has a README.md with its full instructions. Projects that use GitHub Actions include a workflow file to copy into `.github/workflows` at the top of the repository; each workflow only runs when files in its own project folder change.

## Everyday commands

```
git pull                     # get the latest changes
git checkout -b my-branch    # start a branch
python -m pytest -v          # run the tests in the current folder
ruff check .                 # check Python code quality
shellcheck script.sh         # check a shell script
```

## Rules for this repository

- Keep this repository **private**. Future students complete the same projects.
- Never commit secrets or `.env` files. Use GitHub repository secrets instead; the `.gitignore` file already excludes `.env`.
- Do not change the provided test files unless a project tells you to.
- Work on a branch and merge through a pull request.

## Accessibility

Every log, report, and output in this course can be read as text. In VS Code, the accessible view (Alt+F2 on Windows and Linux, Option+F2 on Mac) shows terminal output in a screen-reader-friendly buffer, and GitHub lets you download any workflow log as a text file.
