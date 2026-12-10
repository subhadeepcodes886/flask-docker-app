# Flask Docker Control Center (v2.0)

## 1. Project Overview
**Flask Docker Control Center** is an Introduction to DevOps (ITD) project-level assignment demonstrating Python + Flask application development, Git & GitHub version control, automated testing, and Docker containerization.

- **Original Assignment (v1):** Minimal Flask service on port `5000` (`/` welcome message and `/health` JSON check), built as `flask-docker-app:v1` and merged via Pull Request #1.
- **Dashboard Upgrade (v2.0):** Upgrades the backend and UI into a full developer control dashboard while preserving `GET /` and `GET /health` compatibility.

## 2. Application Features
- **Sidebar & Top Navigation:** Working navigation between **Overview**, **Health Monitor**, **API Explorer**, **System Information**, and **About Project**.
- **Application Overview:** Displays application name, version (`2.0`), live status, Python + Flask backend, port (`5000`), Python version, Flask version, and live server timestamp.
- **Health Monitor:** Polls `GET /health` with manual refresh, 10-second auto-refresh, latest timestamp, raw JSON payload, and unreachable error handling.
- **API Explorer:** Select or click `GET /`, `GET /health`, `GET /api/status`, or `GET /api/info` to execute live `fetch()` requests, view status/response time/JSON, and copy the response.
- **System Information:** Displays Python version, Flask version, OS, app version, port, and current server time without exposing secrets.
- **About Project:** Explains project purpose, tech stack, Flask, Docker packaging, and Git/GitHub workflow.

## 3. Technologies Used
- **Backend:** Python 3, Flask, Jinja2, `unittest`
- **Frontend:** HTML5, CSS3, JavaScript (`fetch()` API)
- **DevOps:** Git, GitHub, Docker

## 4. Directory Structure
```text
flask-docker-app/
├── app.py
├── requirements.txt
├── Dockerfile
├── README.md
├── .gitignore
├── .dockerignore
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
└── tests/
    └── test_app.py
```

## 5. Prerequisites
- Python 3.10+ and `pip`
- Git & GitHub account
- Docker Desktop

## 6. Installation
```bash
git clone https://github.com/subhadeepcodes886/flask-docker-app.git
cd flask-docker-app
pip install -r requirements.txt
```

## 7. Local Execution
Run Flask directly on your computer (outside Docker):
```bash
python app.py
```
This local Flask run uses port `5000` and runs in the foreground. Open
[http://localhost:5000](http://localhost:5000). For local API testing, use
[http://localhost:5000/health](http://localhost:5000/health),
[http://localhost:5000/api/status](http://localhost:5000/api/status), and
[http://localhost:5000/api/info](http://localhost:5000/api/info).
Stop this local process with `Ctrl+C`. The local Flask process and the V1 Docker container
both use host port `5000`; do not run both on that port at the same time.

## 8. Git Workflow
The repository is already initialized and connected to the GitHub remote. The commands below
show the original workflow; do not re-run `git init` or `git remote add` in this existing clone.

**Initial repository setup (historical commands):**
```bash
git init -b main
git config user.name "subhadeepcodes886"
git config user.email "jamuna.jujusharma@gmail.com"
git add .
git commit -m "Initial commit: add Flask application and requirements.txt"
git remote add origin https://github.com/subhadeepcodes886/flask-docker-app.git
git push -u origin main

git checkout -b feature/add-health-route
git add app.py
git commit -m "Add /health endpoint on feature branch"
git push -u origin feature/add-health-route
# Create a Pull Request from feature/add-health-route into main.
# This original Pull Request (#1) was merged into main.
```

**Version 2 Dashboard Upgrade (`feature/dashboard-upgrade`):**
```bash
git checkout -b feature/dashboard-upgrade
git status
git add .
git commit -m "Upgrade Flask app with interactive developer dashboard"
git push -u origin feature/dashboard-upgrade
```

**Feature branch and Pull Request workflow for future changes:**
```bash
git switch main
git pull origin main
git switch -c feature/short-description
# Make and verify the change, then:
git status
git add <files>
git commit -m "Describe the change"
git push -u origin feature/short-description
gh pr create --base main --head feature/short-description
```
Review and merge the Pull Request through GitHub only after approval. The original health-route
Pull Request #1 was merged. The separate dashboard-upgrade Pull Request #2 is currently open.

## 9. Dockerfile and Image Build
The Dockerfile starts from `python:3.12-slim`, sets `/app` as the working directory, installs
the pinned Python dependency from `requirements.txt`, copies the application into the image,
documents container port `5000`, and starts the Flask application with `python app.py`.

Build the original and upgraded images from the project directory:
```bash
# Original V1 image (preserved)
docker build -t flask-docker-app:v1 .

# Upgraded V2 image
docker build -t flask-docker-app:v2 .
docker images flask-docker-app
```

Check the image listing after the builds. The V2 image `flask-docker-app:v2` was present during
the latest audit; image existence alone does not demonstrate when or how it was built.

## 10. Docker Run Commands and Port Mapping
```bash
# Original V1 container: host port 5000 -> container port 5000
docker run -d -p 5000:5000 --name my-flask-app flask-docker-app:v1

# Upgraded V2: host port 5001 maps to container port 5000
docker run -d -p 5001:5000 --name my-flask-app-v2 flask-docker-app:v2
```
The V2 port mapping is `5001:5000`: **host port `5001`** forwards to **container port `5000`**.
Open [http://localhost:5001](http://localhost:5001) for the Docker V2 dashboard. The original
V1 container uses host port `5000` when it is running; it was stopped during the latest audit.
Local Flask execution also uses port `5000`, so only one of these services can bind that host
port at a time.

## 11. Container Management Commands
Use these commands to capture the container lifecycle evidence. Capture logs and confirm the
container has stopped and restarted before removing it:
```bash
docker ps
docker logs my-flask-app-v2
docker stop my-flask-app-v2
docker start my-flask-app-v2
docker ps -a
```
Only after retaining the required evidence, remove the V2 container if cleanup is required:
```bash
docker stop my-flask-app-v2
docker rm my-flask-app-v2
```
Removing a container does not remove its image. Keep `flask-docker-app:v1` and
`flask-docker-app:v2` intact. Do not remove the original V1 container as part of this cleanup.

## 12. API Endpoints
| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Renders the Flask Docker Control Center HTML dashboard. |
| `GET` | `/health` | Returns v1-compatible JSON (`status: "ok"`, `message: "Flask app is running"`). |
| `GET` | `/api/status` | Returns overview status, Python/Flask versions, port, uptime, and endpoint count. |
| `GET` | `/api/info` | Returns system info, endpoint catalog, and project DevOps metadata. |

## 13. Testing Instructions
Run the automated Flask test suite from the project directory:
```bash
python -m unittest discover -s tests -v
```
Expected result: all tests pass, including the homepage, health response, status/info APIs,
static assets, and JSON 404 handling.

**Local Flask testing (outside Docker):** Start the application as described in Section 7 and
use host port `5000`. In PowerShell:
```bash
curl.exe http://localhost:5000
curl.exe http://localhost:5000/health
curl.exe http://localhost:5000/api/status
curl.exe http://localhost:5000/api/info
```

**Docker V2 testing:** Run `my-flask-app-v2` as described in Section 10. Its host port is
`5001`, mapped to container port `5000`. In PowerShell:
```bash
curl.exe http://localhost:5001
curl.exe http://localhost:5001/health
curl.exe http://localhost:5001/api/status
curl.exe http://localhost:5001/api/info
```
Docker V2 URLs: [http://localhost:5001](http://localhost:5001),
[http://localhost:5001/health](http://localhost:5001/health),
[http://localhost:5001/api/status](http://localhost:5001/api/status), and
[http://localhost:5001/api/info](http://localhost:5001/api/info).

Expected HTTP responses:
- `GET /` returns the HTML dashboard with status `200`.
- `GET /health` returns JSON with status `200`, `"status": "ok"`, `"healthy": true`, and
  health-check details.
- `GET /api/status` returns JSON containing application status, versions, uptime, and endpoint
  count.
- `GET /api/info` returns JSON containing system metadata, the endpoint list, and project
  information.
