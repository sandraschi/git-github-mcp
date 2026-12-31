"""The app id of the "open app" route must not lead out of the repos folder."""

from pathlib import Path

import pytest

from git_github_mcp import server

BAD_IDS = [
    "../evil",
    "..",
    "..-mcp",
    "a/../../evil",
    "a/-mcp.-mcp.-mcp/evil-mcp",
    "C:/evil",
    "C:evil",
    r"\\host\share",
    "/evil",
    "",
]


@pytest.fixture(autouse=True)
def every_file_exists(monkeypatch):
    monkeypatch.setattr(Path, "exists", lambda self: True)
    monkeypatch.setattr(Path, "is_file", lambda self: True)


@pytest.mark.parametrize("app_id", BAD_IDS)
def test_id_that_leaves_the_repos_folder_finds_nothing(app_id):
    assert server._find_starts_for_id(app_id) == []


@pytest.mark.parametrize("app_id", ["qcad-mcp", "myai/calibre_plus", "a.b"])
def test_registry_ids_still_find_their_start_script(app_id):
    assert any(app_id in Path(c).as_posix() for c in server._find_starts_for_id(app_id))
