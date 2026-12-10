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
```bash
python app.py
```
Open `http://localhost:5000` in your browser.

## 8. Git Workflow
**Original Assignment (preserved on `main`):**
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
# Merged into main via Pull Request #1
```

**Version 2 Dashboard Upgrade (`feature/dashboard-upgrade`):**
```bash
git checkout -b feature/dashboard-upgrade
git status
git add .
git commit -m "Upgrade Flask app with interactive developer dashboard"
git push -u origin feature/dashboard-upgrade
```

## 9. Docker Build Commands
```bash
# Original V1 image (preserved)
docker build -t flask-docker-app:v1 .

# Upgraded V2 image
docker build -t flask-docker-app:v2 .
docker images flask-docker-app
```

## 10. Docker Run Commands
```bash
# Original V1 container on port 5000
docker run -d -p 5000:5000 --name my-flask-app flask-docker-app:v1

# Upgraded V2 container on host port 5001 (keeps V1 running on 5000)
docker run -d -p 5001:5000 --name my-flask-app-v2 flask-docker-app:v2
```
Open `http://localhost:5001` for V2 (and `http://localhost:5000` for V1).

## 11. Container Management Commands
```bash
docker ps
docker logs my-flask-app-v2
docker stop my-flask-app-v2
docker start my-flask-app-v2
docker rm -f my-flask-app-v2
```

## 12. API Endpoints
| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Renders the Flask Docker Control Center HTML dashboard. |
| `GET` | `/health` | Returns v1-compatible JSON (`status: "ok"`, `message: "Flask app is running"`). |
| `GET` | `/api/status` | Returns overview status, Python/Flask versions, port, uptime, and endpoint count. |
| `GET` | `/api/info` | Returns system info, endpoint catalog, and project DevOps metadata. |

## 13. Testing Instructions
Run the automated Flask test suite:
```bash
python -m unittest discover -s tests -v
```
Verify live Docker V2 endpoints (in PowerShell use `curl.exe`):
```bash
curl.exe http://localhost:5001
curl.exe http://localhost:5001/health
curl.exe http://localhost:5001/api/status
curl.exe http://localhost:5001/api/info
```
