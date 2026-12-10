# Flask Docker Control Center (v2)

## 1. Project Overview
**Flask Docker Control Center** is an Introduction to DevOps (ITD) academic project demonstrating end-to-end Python Flask application development, Git & GitHub version control (feature branches + Pull Requests), automated testing, and Docker containerization.

Version 2 upgrades the original beginner Flask service into an interactive developer dashboard while keeping all original v1 routes (`/` and `/health`) backwards-compatible.

## 2. Application Features
- **Overview Dashboard:** Displays application name, live backend health status, Python + Flask stack, version (`2.0.0`), port (`5000`), server timestamp, and dynamic endpoint count.
- **Application Health Monitoring:** Live `/health` checks with manual refresh and automatic 10-second polling, showing the raw JSON payload and last check time.
- **API Explorer:** Interactive tester using `fetch()` to call `GET /`, `GET /health`, `GET /api/status`, and `GET /api/info` with status code, response time (`ms`), and formatted output.
- **System Information:** Safe runtime details retrieved from Python (`python_version`, `flask_version`, OS, architecture, container detection).
- **Project & DevOps Architecture:** Summarizes the purpose and roles of Python/Flask, Git/GitHub, and Docker.

## 3. Technologies Used
- **Backend:** Python 3, Flask (`3.1.0` / `3.x`), Jinja2 templates, built-in `unittest`
- **Frontend:** HTML5, CSS3, vanilla JavaScript (`fetch()`)
- **DevOps:** Git, GitHub, Docker (`Dockerfile`, `requirements.txt`)

## 4. Project Structure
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
- Git & GitHub account (with `gh` CLI or browser)
- Docker Desktop

## 6. Installation Instructions
```bash
git clone https://github.com/subhadeepcodes886/flask-docker-app.git
cd flask-docker-app
pip install -r requirements.txt
```

## 7. How to Run Locally
```bash
python app.py
```
Then open `http://localhost:5000` in your browser.

## 8. Git & GitHub Workflow Used
Original v1 assignment workflow (preserved on `main`):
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
# Merged via Pull Request #1 on GitHub
```

Version 2 upgrade workflow:
```bash
git checkout -b feature/dashboard-upgrade
git status
git add .
git commit -m "Upgrade app to Flask Docker Control Center v2 with tests and UI"
git push -u origin feature/dashboard-upgrade
# Open Pull Request to merge feature/dashboard-upgrade -> main
```

## 9. Docker Build Commands
Original v1 build:
```bash
docker build -t flask-docker-app:v1 .
```
Upgraded v2 build:
```bash
docker build -t flask-docker-app:v2 .
docker images flask-docker-app
```

## 10. Docker Run Commands
Original v1 run:
```bash
docker run -d -p 5000:5000 --name my-flask-app flask-docker-app:v1
```
Upgraded v2 run:
```bash
docker run -d -p 5000:5000 --name my-flask-app flask-docker-app:v2
```
Open `http://localhost:5000` in your browser.

## 11. Container Management Commands
```bash
docker ps
docker logs my-flask-app
docker stop my-flask-app
docker start my-flask-app
docker rm -f my-flask-app
```

## 12. Available Flask API Endpoints
| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Renders the Flask Docker Control Center dashboard (`index.html`). |
| `GET` | `/health` | Returns v1-compatible JSON health status (`status: "ok"`, `message: "Flask app is running"`). |
| `GET` | `/api/status` | Returns live overview status, uptime, server timestamp, and endpoint count. |
| `GET` | `/api/info` | Returns Python/Flask runtime metadata, endpoints list, and project details. |

## 13. How to Test the Application
Run the automated unit tests:
```bash
python -m unittest discover -s tests -v
```
Test live HTTP endpoints (in PowerShell use `curl.exe`, or `curl` on Linux/macOS):
```bash
curl.exe http://localhost:5000/health
curl.exe http://localhost:5000/api/status
curl.exe http://localhost:5000/api/info
```

## 14. Expected Outputs
- `python -m unittest discover -s tests -v` -> All 5 tests pass (`OK`).
- `GET /` -> HTTP `200` with the Flask Docker Control Center HTML dashboard.
- `GET /health` -> HTTP `200` JSON:
  ```json
  {
    "status": "ok",
    "healthy": true,
    "message": "Flask app is running",
    "app_name": "Flask Docker Control Center",
    "version": "2.0.0"
  }
  ```
- `GET /api/status` -> HTTP `200` JSON with `app_name`, `backend`, `version`, `port`, `timestamp`, and `endpoint_count`.
- `GET /api/info` -> HTTP `200` JSON with `system`, `endpoints`, and `project` objects.
