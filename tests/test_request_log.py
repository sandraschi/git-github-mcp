"""Request log that the installer test reads."""

from fastapi.testclient import TestClient

from git_github_mcp.server import web_app


def test_request_log_counts_requests_without_query_or_health() -> None:
    client = TestClient(web_app)
    before = client.get("/api/v1/request-log").json()["count"]
    client.get("/health")
    client.get("/api/v1/health")
    client.get("/api/tools?secret=abc")
    data = client.get("/api/v1/request-log").json()
    assert data["count"] == before + 1
    assert data["requests"][-1] == {"method": "GET", "path": "/api/tools", "status": 200}
