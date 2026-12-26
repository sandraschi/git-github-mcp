# Build log

## 0.6.6 - 2026-12-26

The first installer would not start on a clean Windows: the window needed VCRUNTIME140.dll (fleet BUG-139).
Fixed with `native/.cargo/config.toml`; `build.ps1` checks the exe.

Built with `native/build.ps1` (installer) and `scripts/mcpb-pack.ps1` (Claude Desktop bundle).

| Problem | Fix |
|---------|-----|
| The packaged backend passed `--mode http` to a parser that has no such option, so it ended at once. `build.ps1` had no check that would show it | `run_server.py` serves `web_app` when `MCP_PORT` is set. `build.ps1` starts the exe on a free port and needs answers from `/health` and `/api/capabilities` |
| Every `gh` call from the packaged backend failed with `[WinError 5] Access is denied`; from source it worked. PyInstaller's launcher puts the server in a job, and `gh` was started with `CREATE_BREAKAWAY_FROM_JOB` | Flag removed; `build.ps1` makes one `gh` call through the packaged exe |
| HTTP mode of the MCP server has no `/api` routes, which the window needs | Same: `web_app` has the REST routes and MCP at `/mcp` |
| Shell, CSP, webapp and test config used the dev port 10713 | Own port 11342 in `backend.rs`; `build.ps1` reads it from there, bakes it into the webapp and compares the test config |
| `/api/capabilities` was requested without the server address, so it failed in the installed window | Uses `API_BASE` |
| `build.ps1` rewrote a file of the installed fastmcp package. With uv's hard links that also changes the shared uv cache | Removed; the spec includes the package metadata |
| The spec dropped every binary whose name contains words like `google` or `grpc` | Whole packages are excluded instead |
| `console=False`: `sys.stderr` can be `None` and uvicorn crashes (BUG-108) | `console=True`; the shell starts it with `CREATE_NO_WINDOW` |
| The bundle failed its clean start check: `uv run` also installed the dev group, longer than the 90 s limit | `--no-dev` in `mcpb/manifest.json` |
| The message about a running server used `blocking_show` on the main thread | `show` |
| `cua-nsis-config.json` had the wrong product name and a route that does not exist | Name, install folder and routes of the real installer |
| `test_git_env_hijack_present_flags_vars` failed when the shell has a `GIT_*` variable set | The test clears those variables first |
