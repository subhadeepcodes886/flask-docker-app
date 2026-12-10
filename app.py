"""Flask Docker Control Center — Version 2.0.

Python/Flask backend providing the interactive developer control dashboard,
health monitoring, system runtime metadata, and API explorer endpoints while
preserving original v1 `/` and `/health` compatibility.
"""

from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version as get_package_version
import os
import platform
import time

from flask import Flask, jsonify, render_template, request

APP_NAME = "Flask Docker Control Center"
APP_VERSION = "2.0"
APP_HOST = "0.0.0.0"
APP_PORT = int(os.environ.get("PORT", 5000))
WELCOME_MESSAGE = "Hello! Welcome to the Python Flask Docker App."
APP_START_TIME = time.monotonic()


def get_server_timestamp() -> str:
    """Return the current UTC server timestamp."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def get_flask_version() -> str:
    """Retrieve the installed Flask package version safely."""
    try:
        return get_package_version("flask")
    except PackageNotFoundError:
        return "unknown"


def is_running_in_docker() -> bool:
    """Detect whether the application is executing inside a Docker container."""
    return os.path.exists("/.dockerenv")


def get_registered_endpoints(flask_app: Flask) -> list[dict]:
    """Inspect Flask URL rules and return public application endpoints."""
    descriptions = {
        "/": "Renders the Flask Docker Control Center dashboard.",
        "/health": "Returns v1-compatible application health status JSON.",
        "/api/status": "Returns live overview status, versions, uptime, and endpoints.",
        "/api/info": "Returns Python/Flask system metadata and project information.",
    }
    endpoints = []
    for rule in sorted(flask_app.url_map.iter_rules(), key=lambda r: r.rule):
        if rule.endpoint == "static":
            continue
        methods = sorted(m for m in rule.methods if m in {"GET", "POST", "PUT", "DELETE"})
        endpoints.append(
            {
                "path": rule.rule,
                "methods": methods,
                "endpoint": rule.endpoint,
                "description": descriptions.get(rule.rule, "Application route."),
            }
        )
    return endpoints


def perform_health_check(flask_app: Flask) -> dict:
    """Run backend health checks and return a v1-compatible JSON payload."""
    uptime_seconds = round(time.monotonic() - APP_START_TIME, 2)
    template_path = os.path.join(
        flask_app.root_path,
        flask_app.template_folder or "templates",
        "index.html",
    )
    template_ready = os.path.isfile(template_path)

    return {
        "status": "ok" if template_ready else "degraded",
        "message": "Flask app is running" if template_ready else "Dashboard template missing",
        "healthy": template_ready,
        "app_name": APP_NAME,
        "version": APP_VERSION,
        "uptime_seconds": uptime_seconds,
        "checks": {
            "flask_server": "pass",
            "dashboard_template": "pass" if template_ready else "fail",
        },
        "timestamp": get_server_timestamp(),
    }


def get_application_status(flask_app: Flask) -> dict:
    """Return overview status metrics for the control center dashboard."""
    endpoints = get_registered_endpoints(flask_app)
    health_data = perform_health_check(flask_app)
    return {
        "app_name": APP_NAME,
        "welcome_message": WELCOME_MESSAGE,
        "version": APP_VERSION,
        "status": "Healthy" if health_data["healthy"] else "Unhealthy",
        "status_code": health_data["status"],
        "backend": "Python + Flask",
        "port": APP_PORT,
        "python_version": platform.python_version(),
        "flask_version": get_flask_version(),
        "timestamp": get_server_timestamp(),
        "uptime_seconds": health_data["uptime_seconds"],
        "endpoint_count": len(endpoints),
        "endpoints": endpoints,
    }


def get_system_info(flask_app: Flask) -> dict:
    """Collect safe Python, Flask, OS, and container runtime details."""
    return {
        "app_name": APP_NAME,
        "version": APP_VERSION,
        "python_version": platform.python_version(),
        "flask_version": get_flask_version(),
        "operating_system": f"{platform.system()} {platform.release()}",
        "architecture": platform.machine(),
        "server_host": APP_HOST,
        "server_port": APP_PORT,
        "timestamp": get_server_timestamp(),
        "environment": {
            "containerized": is_running_in_docker(),
            "runtime_mode": "Docker Container" if is_running_in_docker() else "Local Host",
            "debug_mode": flask_app.debug,
        },
    }


def get_project_info() -> dict:
    """Return structured educational details for the DevOps academic project."""
    return {
        "description": (
            "Flask Docker Control Center is a lightweight Python and Flask web dashboard "
            "built for the Introduction to DevOps (ITD) academic assignment."
        ),
        "purpose": (
            "Demonstrate end-to-end Python web development, automated testing, Git and GitHub "
            "collaboration via feature branches and Pull Requests, and portable Docker packaging."
        ),
        "technologies": [
            "Python 3",
            "Flask",
            "Jinja2",
            "HTML5",
            "CSS3",
            "JavaScript (fetch API)",
            "Git & GitHub",
            "Docker",
        ],
        "roles": [
            {
                "title": "How Flask Works",
                "summary": (
                    "Flask handles HTTP routing, renders dynamic Jinja2 HTML templates via "
                    "render_template(), executes Python system and health checks, and returns "
                    "structured JSON API responses through jsonify()."
                ),
            },
            {
                "title": "How Docker Packages the Application",
                "summary": (
                    "The Dockerfile uses python:3.12-slim, installs dependencies from "
                    "requirements.txt, copies the app source into /app, exposes port 5000, "
                    "and runs app.py inside an isolated, reproducible container."
                ),
            },
            {
                "title": "How Git & GitHub Are Used",
                "summary": (
                    "Git tracks every commit locally while GitHub hosts the remote repository. "
                    "Changes are developed on feature branches and merged into main cleanly "
                    "through Pull Requests."
                ),
            },
        ],
    }


def create_app() -> Flask:
    """Create and configure the Flask application instance."""
    flask_app = Flask(__name__)

    @flask_app.route("/")
    def home():
        """Render the Flask Docker Control Center dashboard."""
        status_data = get_application_status(flask_app)
        health_data = perform_health_check(flask_app)
        system_info = get_system_info(flask_app)
        project_info = get_project_info()
        return render_template(
            "index.html",
            status=status_data,
            health=health_data,
            system=system_info,
            project=project_info,
        )

    @flask_app.route("/health")
    def health():
        """Return v1-compatible JSON health status."""
        health_data = perform_health_check(flask_app)
        http_code = 200 if health_data["healthy"] else 503
        return jsonify(health_data), http_code

    @flask_app.route("/api/status")
    def api_status():
        """Return live application overview status as JSON."""
        return jsonify(get_application_status(flask_app)), 200

    @flask_app.route("/api/info")
    def api_info():
        """Return system metadata, available endpoints, and project details as JSON."""
        payload = {
            "system": get_system_info(flask_app),
            "endpoints": get_registered_endpoints(flask_app),
            "project": get_project_info(),
            "timestamp": get_server_timestamp(),
        }
        return jsonify(payload), 200

    @flask_app.errorhandler(404)
    def handle_not_found(_error):
        """Return JSON for missing API paths and standard 404 otherwise."""
        if request.path.startswith("/api/"):
            return jsonify({"error": "Endpoint not found", "path": request.path}), 404
        return jsonify({"error": "Not found", "path": request.path}), 404

    return flask_app


app = create_app()


if __name__ == "__main__":
    app.run(host=APP_HOST, port=APP_PORT)
