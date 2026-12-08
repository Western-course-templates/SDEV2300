# Changelog

All notable changes to Mustang Events are recorded in this file.
The format follows Keep a Changelog, and the project uses Semantic Versioning.

## [Unreleased]

## [1.1.0] - 2027-03-29

### Added

- Settings come from environment variables: APP_ENV, PORT, DATABASE_PATH, LOG_LEVEL, and SECRET_KEY.
- A Docker Compose file with a named volume, so the database survives restarts.
- The health endpoint reports which environment the app is running in.

### Security

- The secret key is never written to the logs.

## [1.0.0] - 2027-02-15

### Added

- A web page and JSON API for campus events.
- A health check endpoint at /health.
