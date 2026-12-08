# Mustang Events container image
#
# Replace each TODO with one or more Dockerfile instructions. README.md explains each step,
# and the Dockerfile reference is linked in the Module 9 Overview.

# TODO 1: start FROM the official python:3.12-slim image

# TODO 2: set PYTHONDONTWRITEBYTECODE=1 and PYTHONUNBUFFERED=1 with ENV

# TODO 3: set the working directory to /app

# TODO 4: COPY requirements.txt first, then RUN pip install --no-cache-dir -r requirements.txt
#         (why first? answer question 5 in virtualization.md)

# TODO 5: COPY app.py and db.py

# TODO 6: create a user named appuser and a /data folder it owns, switch to that USER,
#         and set DATABASE_PATH=/data/events.db

# TODO 7: EXPOSE port 8000

# TODO 8: add a HEALTHCHECK that requests http://localhost:8000/health using Python
#         (the slim image does not include curl)

# TODO 9: start the app with gunicorn on 0.0.0.0:8000, logging requests to standard output:
#         CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--access-logfile", "-", "app:create_app()"]
