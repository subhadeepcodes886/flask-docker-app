(function () {
  const HEALTH_REFRESH_INTERVAL_MS = 10000;
  let healthTimer = null;

  const globalStatusPill = document.getElementById("global-status-pill");
  const globalStatusText = document.getElementById("global-status-text");
  const overviewTimestamp = document.getElementById("overview-timestamp");
  const overviewStatus = document.getElementById("overview-status");
  const overviewUptime = document.getElementById("overview-uptime");
  const overviewEndpointCount = document.getElementById("overview-endpoint-count");

  const healthBadge = document.getElementById("health-status-badge");
  const healthStatusLabel = document.getElementById("health-status-label");
  const healthLastChecked = document.getElementById("health-last-checked");
  const healthJsonOutput = document.getElementById("health-json-output");
  const checkFlaskServer = document.getElementById("check-flask-server");
  const checkTemplate = document.getElementById("check-template");
  const refreshHealthBtn = document.getElementById("refresh-health-btn");
  const autoRefreshToggle = document.getElementById("auto-refresh-toggle");

  const apiRespMethod = document.getElementById("api-resp-method");
  const apiRespUrl = document.getElementById("api-resp-url");
  const apiRespStatus = document.getElementById("api-resp-status");
  const apiRespTime = document.getElementById("api-resp-time");
  const apiRespBody = document.getElementById("api-resp-body");
  const endpointButtons = document.querySelectorAll(".test-endpoint-btn");

  function setStatusPillState(element, isHealthy) {
    if (!element) return;
    element.classList.toggle("status-healthy", isHealthy);
    element.classList.toggle("status-unhealthy", !isHealthy);
  }

  async function refreshOverviewStatus() {
    try {
      const response = await fetch("/api/status");
      if (!response.ok) return;
      const data = await response.json();

      if (overviewTimestamp) overviewTimestamp.textContent = data.timestamp;
      if (overviewUptime) overviewUptime.textContent = data.uptime_seconds;
      if (overviewEndpointCount) overviewEndpointCount.textContent = data.endpoint_count;
      if (overviewStatus) {
        overviewStatus.textContent = data.status;
        overviewStatus.className = "kpi-value " + (data.status_code === "ok" ? "text-green" : "text-red");
      }
      if (globalStatusText) globalStatusText.textContent = data.status;
      setStatusPillState(globalStatusPill, data.status_code === "ok");
    } catch (_err) {
      if (globalStatusText) globalStatusText.textContent = "Unreachable";
      setStatusPillState(globalStatusPill, false);
    }
  }

  async function refreshHealth() {
    if (refreshHealthBtn) {
      refreshHealthBtn.disabled = true;
      refreshHealthBtn.textContent = "Checking...";
    }

    try {
      const response = await fetch("/health");
      const data = await response.json();
      const isHealthy = response.ok && data.status === "ok";

      setStatusPillState(healthBadge, isHealthy);
      if (healthStatusLabel) {
        healthStatusLabel.textContent = isHealthy
          ? `Healthy (HTTP ${response.status})`
          : `Unhealthy (HTTP ${response.status})`;
      }
      if (healthLastChecked) healthLastChecked.textContent = data.timestamp || new Date().toISOString();
      if (healthJsonOutput) healthJsonOutput.textContent = JSON.stringify(data, null, 2);

      if (data.checks) {
        if (checkFlaskServer) checkFlaskServer.textContent = data.checks.flask_server || "unknown";
        if (checkTemplate) checkTemplate.textContent = data.checks.dashboard_template || "unknown";
      }
    } catch (error) {
      setStatusPillState(healthBadge, false);
      if (healthStatusLabel) healthStatusLabel.textContent = "Unreachable (Network Error)";
      if (healthJsonOutput) {
        healthJsonOutput.textContent = JSON.stringify({ status: "error", message: String(error) }, null, 2);
      }
    } finally {
      if (refreshHealthBtn) {
        refreshHealthBtn.disabled = false;
        refreshHealthBtn.textContent = "Refresh Health";
      }
    }
  }

  async function executeApiRequest(endpointPath, clickedBtn) {
    document.querySelectorAll(".endpoint-item").forEach((item) => item.classList.remove("active"));
    if (clickedBtn) {
      const parentItem = clickedBtn.closest(".endpoint-item");
      if (parentItem) parentItem.classList.add("active");
    }

    if (apiRespMethod) apiRespMethod.textContent = "GET";
    if (apiRespUrl) apiRespUrl.textContent = endpointPath;
    if (apiRespStatus) {
      apiRespStatus.textContent = "Loading...";
      apiRespStatus.className = "http-badge";
    }

    const startTime = performance.now();
    try {
      const response = await fetch(endpointPath);
      const elapsedMs = Math.round(performance.now() - startTime);
      const contentType = response.headers.get("content-type") || "";
      const rawText = await response.text();

      if (apiRespTime) apiRespTime.textContent = `${elapsedMs} ms`;
      if (apiRespStatus) {
        apiRespStatus.textContent = `${response.status} ${response.statusText || ""}`.trim();
        apiRespStatus.className = "http-badge " + (response.ok ? "ok" : "err");
      }

      if (contentType.includes("application/json")) {
        const parsed = JSON.parse(rawText);
        apiRespBody.textContent = JSON.stringify(parsed, null, 2);
      } else {
        const preview = rawText.slice(0, 600);
        apiRespBody.textContent =
          `Content-Type: ${contentType || "text/html"}\n` +
          `Response Size: ${rawText.length} characters\n\n` +
          `--- HTML Preview (first 600 chars) ---\n${preview}`;
      }
    } catch (error) {
      const elapsedMs = Math.round(performance.now() - startTime);
      if (apiRespTime) apiRespTime.textContent = `${elapsedMs} ms`;
      if (apiRespStatus) {
        apiRespStatus.textContent = "Request Failed";
        apiRespStatus.className = "http-badge err";
      }
      if (apiRespBody) apiRespBody.textContent = String(error);
    }
  }

  function startAutoRefresh() {
    stopAutoRefresh();
    if (autoRefreshToggle && autoRefreshToggle.checked) {
      healthTimer = setInterval(() => {
        refreshHealth();
        refreshOverviewStatus();
      }, HEALTH_REFRESH_INTERVAL_MS);
    }
  }

  function stopAutoRefresh() {
    if (healthTimer !== null) {
      clearInterval(healthTimer);
      healthTimer = null;
    }
  }

  if (refreshHealthBtn) {
    refreshHealthBtn.addEventListener("click", () => {
      refreshHealth();
      refreshOverviewStatus();
    });
  }

  if (autoRefreshToggle) {
    autoRefreshToggle.addEventListener("change", startAutoRefresh);
  }

  endpointButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const path = btn.getAttribute("data-endpoint");
      if (path) executeApiRequest(path, btn);
    });
  });

  // Load initial API Explorer preview with /api/status from live Flask backend
  executeApiRequest("/api/status", document.querySelector('[data-endpoint="/api/status"]'));
  startAutoRefresh();
})();
