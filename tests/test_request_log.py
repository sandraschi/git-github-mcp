"""Request log that the installer test reads, and gh calls from the packaged backend."""

from fastapi.testclient import TestClient

from git_github_mcp.server import web_app
from git_github_mcp.utils import gh_cli


def test_request_log_counts_requests_without_query_or_health() -> None:
    client = TestClient(web_app)
    before = client.get("/api/v1/request-log").json()["count"]
    client.get("/health")
    client.get("/api/v1/health")
    client.get("/api/tools?secret=abc")
    data = client.get("/api/v1/request-log").json()
    assert data["count"] == before + 1
    assert data["requests"][-1] == {"method": "GET", "path": "/api/tools", "status": 200}


def test_gh_does_not_try_to_leave_the_job_of_the_packaged_backend() -> None:
    """CREATE_BREAKAWAY_FROM_JOB made every gh call fail there with "Access is denied"."""
    assert not gh_cli._NO_WINDOW & 0x01000000
