# Final Project

*SDEV 2300, Modules 14 and 15. These instructions match the Canvas assignments. Canvas has the due dates and the rubrics.*

## Sprint 1 (Module 14)

### What you will do

The final project brings the whole course together. You take an application that has no automation at all and design and build its complete pipeline: from a push, through tests and a container image, to a versioned release, an automated deployment with rollback, and monitoring. Sprint 1 (this week) is the design and the continuous integration half. Sprint 2 (next week) is delivery, deployment, and operations.

### Choose an application

**Applications to choose from**

| Application | Description |
|---|---|
| Quote API | `final-project/apps/quote-api`: stores quotes and serves a random one, with a small accessible web page. |
| Link Shortener | `final-project/apps/link-shortener`: turns long URLs into short codes, redirects visitors, and counts visits. |
| Your own app | A small Python web app from another course (such as SDEV 1200 or INET 2010) that has tests. Message me by Tuesday of Module 14 for approval. |

Copy your chosen app into its own folder, for example `cp -r final-project/apps/quote-api final-project/quote-api`, and do all of your work there. Each app already has tests; run them first.

### Sprint 1 deliverables

1. **design.md**, your automation design, with these sections:
    - **Overview:** the app, who uses it, and what "working" means for it.
    - **Pipeline:** every stage from push to production, what triggers it, what it checks, and what happens when it fails. Draw it as a numbered list or a table, so it reads well as text; a diagram is optional, and if you add one, include a text description of it.
    - **Tools:** the tools you will use for each stage, and why. Compare GitHub Actions with one other CI tool from Paper 1 for this specific app.
    - **Environments and configuration:** which settings change between development and production, and how secrets are kept safe.
    - **Release and rollback plan:** how versions are numbered, how a release is triggered, and how a bad release is detected and rolled back.
    - **Monitoring:** which signals you will watch (at least error rate and response time) and the limits that will raise an alert.
2. **CI workflow** in `.github/workflows/final-ci.yml`, limited to your folder with a paths filter: lint, tests on at least two Python versions, and saved test results.
3. **Container:** a `Dockerfile` and `.dockerignore` that follow the Project 7 practices (non-root user, health check, cached dependencies), and a workflow job that builds the image, runs it, and smoke tests it with a script you adapt from Project 7.
4. **Configuration:** the app's database path and any secrets come from environment variables, with a `.env.example`.
5. **sprint-1.md:** what you finished, what you did not, and your plan for Sprint 2.

### Client feedback

After the Sprint 1 deadline I will review your design as your client and leave feedback in a GitHub Issue on your repository. Sprint 2 must respond to it.

### What to submit

Submit the URL of your project folder on GitHub and the URL of a passing CI run.

## Sprint 2 (Module 15)

### What you will do

Sprint 2 finishes the pipeline you designed. By the end, a single tag push takes your application from source code to a healthy, monitored deployment, and a bad release is rolled back without anyone touching the server.

### Sprint 2 deliverables

1. **Respond to feedback:** for each item in my feedback issue, make the change or explain in the issue why not, and link the commit. Update design.md if your design changed.
2. **Release workflow:** a tag such as `final-v1.0.0` tests the code, checks the version, publishes the image to GitHub Container Registry, and creates a GitHub release with notes from a `CHANGELOG.md` (adapt Project 9).
3. **Deployment with rollback:** a deploy script (adapt Project 10) and a workflow that deploys your release to a staging server, then proves that a deliberately broken release is rolled back.
4. **Monitoring:** your app writes one JSON log line per request with its status and duration, and the deployment workflow runs a log check (adapt Project 11) after deploying.
5. **RUNBOOK.md:** how to release, deploy, verify, roll back, and read the logs, as numbered steps with real commands.
6. **README.md** for your app: what it does, how to run it locally and with Docker, how the pipeline works, and a status badge with alt text.
7. **Demonstration.** Choose one:
    - a screen recording of 5 minutes or less, with accurate captions or a transcript, that walks through a full release: the tag push, each pipeline stage, the deployment, the rollback of a bad release, and the monitoring check; or
    - a written walkthrough, `DEMO.md`, covering the same steps with links to the actual workflow runs and the key log lines copied as text.
8. **sprint-2.md:** a retrospective on the whole project: what worked, what you would design differently, and what you would automate next.

### What to submit

Submit the URL of your project folder, the URL of your Releases page, the URL of a passing deployment run, and a link to your demonstration (or the DEMO.md file).
