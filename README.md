# Flask Docker App

A simple beginner-friendly Python Flask web application packaged with Docker and managed with Git and GitHub.

## Application Overview

The app (`app.py`) runs a Flask web server on port `5000` with two endpoints:
- `GET /` — Returns a welcome message.
- `GET /health` — Returns a JSON health status (`{"status": "ok", "message": "Flask app is running"}`).

## Prerequisites

- Python 3.x
- Git & GitHub account (with GitHub CLI `gh` or browser access)
- Docker Desktop

## Git & GitHub Commands Used

```bash
git init -b main
git config user.name "subhadeepcodes886"
git config user.email "jamuna.jujusharma@gmail.com"
git status
git add .
git commit -m "Initial commit: add Flask application and requirements.txt"

git remote add origin https://github.com/subhadeepcodes886/flask-docker-app.git
git push -u origin main

git checkout -b feature/add-health-route
git add app.py
git commit -m "Add /health endpoint on feature branch"
git push -u origin feature/add-health-route
# Merged into main via Pull Request on GitHub
git checkout main
git pull origin main
```

## Docker Build & Run Commands

```bash
# Build the Docker image
docker build -t flask-docker-app:v1 .

# Verify the image
docker images

# Run the container (host port 5000 -> container port 5000)
docker run -d -p 5000:5000 --name my-flask-app flask-docker-app:v1

# Check running containers and logs
docker ps
docker logs my-flask-app

# Stop, restart, and remove the container
docker stop my-flask-app
docker start my-flask-app
docker rm -f my-flask-app
```

## How to Test the Application

Once the container is running, test it in a browser or terminal:

```bash
curl http://localhost:5000
curl http://localhost:5000/health
```
