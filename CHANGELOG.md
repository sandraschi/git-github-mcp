
## [Unreleased]

- Security: `/api/apps/ensure` refuses app ids that lead out of the repos folder (`..`, a drive or a network path), so it can no longer start scripts from elsewhere.

## [0.6.6] - 2026-12-26

### Fixed
- In the installed app, Home and the top bar kept saying that git, `gh` and the server are missing when the window opened
  before the server was ready. They load again as soon as it answers.
- In a small window the whole app scrolled instead of the page, so pages could open out of view.
- The desktop app did not start on a PC without the Microsoft Visual C++ runtime. The runtime is now built in.
- The server in the installed desktop app did not start: the packaged program passed an option that does not
  exist. It also would have had only the MCP endpoint, none of the `/api` routes that the window calls. It now
  serves the full web bridge.
- Every GitHub operation in the packaged app failed with "Access is denied", because of the way `gh` was started.
- The installed app uses its own port, 11342, so it runs next to a development server on 10713.
- The version in the top bar was missing in the installed app, because that request went to the wrong address.
- "Restart Backend" in the sidebar did nothing in the desktop app. It starts the server now.
- Home, Repos and Commits opened with a folder that exists only on the author's PC. The installed app now asks
  for a path, and Commits shows the reason when git reports an error.
- A second window of the app could hang on the message that the server already runs.
- The Claude Desktop bundle also installed developer tools at its first start. That made the start slow enough
  to time out; it installs only what the server needs now.
- Helper programs started by the app no longer flash a terminal window.
- Answers such as "not signed in to GitHub" are logged as warnings without an empty traceback.
- Documentation said that the Claude Desktop bundle needs no `uv`, and that the web bridge has a login. It
  needs `uv`, and there is no login; keep the port on `127.0.0.1`.
- Closing the desktop app left its backend server running, and the next start used that old server, also after
  an update (fleet BUG-136). The app now stops the whole backend on exit, and at startup removes a server that an
  earlier run left behind. A working dev server or service on the port is not touched.

### Added
- `GET /api/v1/request-log`: the last answered requests (method, path, status), used by the installer test.

### Changed
- Claude Desktop bundles are built by the shared fleet script; `mcpb/pack.ps1` is gone.

## [0.6.5] — 2026-09-11

### Added
- **Morning digest local workspace hygiene**: `op_local_dirty` now scans for uncommitted/untracked files and sync drift across fleet worktrees, reporting findings in the daily morning digest and pushing alerts to aiwatcher.
- **Just automation recipes**: Added `just morning-digest` and `just install-morning-task` recipes.
- **Scheduled task automation**: Background task `GitHub-Fleet-Morning-Digest` scheduled to run daily at 07:00 via Task Scheduler.

### Fixed
- **Fleet start standalone mode**: Added fallback launcher logic for standalone clones when `mcp-central-docs` is absent.
- **MCPB packaging retrofit**: Added `scripts/mcpb-pack.ps1` for Claude Desktop packaging.
- **Destructive operations safety**: Destructive operations gated behind red shelf mechanism and `repo_delete` removed from MCP exposure.
- **Git credential manager & identity**: Fixed commit identity fallbacks and wincredman integration.

## [0.6.3] — 2026-09-04

### Fixed
- `apps` depot-mcp 404 → games: `fleet-registry.json` `depot-mcp` had `port:10726` (frontend) but backend was `10727` `/api/capabilities`; fixed to `port:10727` + `frontend_port:10726` + `backend_port:10727` and `starts/depot-mcp-start.bat` alias (depot→depot-mcp). `server.py: _check_port_health_sync` now probes `/api/capabilities` + `/api/v1/health` and `api_apps_ensure` falls back to backend port when frontend not alive — depot card now opens `http://127.0.0.1:10726` correctly instead of games (10987).

## [0.6.2] — 2026-09-04

### Fixed
- **Chat borked revert — NO, you did not imagine it:** `web/src/pages/chat.tsx` had regressed to the old two-column `lg:flex-row` + embedded Discovery aside (22rem) we had killed in 0.6.0. Restored single-column `max-w-4xl mx-auto` with `Examples` dropdown and removed the `DISCOVERY_PRESETS` + aside from Chat. `web/src/pages/discovery.tsx` standalone page was present but unwired — now wired.
- **Discovery workflow page missing:** `web/src/App.tsx` lacked `import { DiscoveryPage }` + `Route /discovery` and `web/src/components/layout/app-layout.tsx` had no `Compass` + `DOMAIN_NAV /discovery` entry. Added — nav now `Repos · Stars · Commits · Inbox · Breakfast · Issues · PRs · **Discovery** · Chat · Lectures`.

## [0.6.1] — 2026-09-04

### Fixed
- `apps` virtualization-mcp 404: `_find_starts_for_id` now tries `*-mcp` stripped id for `mcd/starts/*-start.bat` + `repo/start.ps1|bat` (fixes ~108 fleet ids: `virtualization-mcp→virtualization`, `kyutai-mcp→kyutai` …) and alias `mcp-central-docs/starts/virtualization-mcp-start.bat`
- `apps` headless Tauri handling: `brought_to_foreground` with `alive:false` (e.g. virtualization-mcp `:10700` no Vite web UI) now shows toast `Tauri window brought to front — no web UI` instead of `window.open` to dead port → 404; `else`/`catch` headless branches show `No web UI — headless MCP/Tauri app. Use its winapp via Starts or: uv run <id>` instead of blind open

## [0.6.0] — 2026-09-04

### Added
- `github_ops` 58→61: `stars_summary`, `stars_per_repo`, `stars_history` (bucket trajectory via `starred_at` header, 591 received vs 183 given fix)
- Web `/stars` page: KPIs, distribution, per-repo lookup, leaderboard + amber/sky SVG trajectory
- Web `/ci` now shows success **and** failed stats: 5 tiles (Success/Failed/Cancelled/In progress/Total) + success rate, `Failed only` filter, help text for fixing broken CI (emails stop when green)
- Web `/apps` health-first: card/list toggle, sort (port/name/recent), category filter, Tauri badge, GH link, enriched pyproject descriptions
- Web `/chat` single-column, dropdown examples; `/discovery` with 5 presets; `/breakfast` beforeunload + depot; `/help` expanded
- Dashboard densified: 6 KPIs, stars glance, quick actions; layout fixes (w-56 sidebar, min-h-screen, scrollbar)
- Fleet collision warnings: Tauri `native/src/backend.rs` health reuse + `Invoke-FleetWebappStart.ps1` / `FleetStartMode.ps1` R7 warnings

### Fixed
- `native/src/backend.rs` `BACKEND_PORT 10702→10713`, `is_port_in_use` / `is_backend_healthy`, Tauri reuses healthy dev backend with dialog
- `web/src/index.css` dark theme bg + scrollbar visibility, removed light-mode invert
- `start.ps1` instacrash when `git-github-mcp.exe` holds 10713 — now warns + taskkill guidance

## [Unreleased] — 2026-07-29

### Fixed
- @tauri-apps/api added to web/package.json dependencies (Tauri event listener was silently failing)
- transport.py run_http_async() replaced with uvicorn.Server + CORS middleware (was dropping CORS in CLI --http mode)
- use-zoom.ts dev-browser fallback now uses CSS zoom instead of silent no-op
- Settings page stale hardcoded values replaced with dynamic API data (version, op counts)
- utils/response.py error_response() now auto-logs with logger.exception()
- .bak files untracked from git index
- .gitignore covers reports/, *.bak-*

### Added
- .github/workflows/ci.yml ruff/pytest CI workflow
- .github/copilot-instructions.md session context injection for GitHub Copilot

# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added
- **`depth` parameter on `git_core`** — Shallow clone support via `--depth N`. Pass `depth=1`
  for large repos (linux kernel, vscode etc.) to fetch only the current tree, completing in
  seconds rather than timing out.
- **Context-aware clone timeout error** — When clone times out, returns a specific message
  explaining the cause and suggesting `depth=1` with a ready-to-run PowerShell fallback.

### Fixed
- **Clone/push/pull/fetch killed by 25s MCP wrapper** — `server.py` had a blanket
  `asyncio.wait_for(timeout=25)` around all git operations. Network ops now get 180s;
  local ops retain 25s. The inner `_run_git_async` subprocess timeout for clone (120s)
  now actually gets a chance to fire.

### Files Changed
- `src/git_github_mcp/server.py`
- `src/git_github_mcp/tools/git_ops.py`

 `git_ops` (43 ops → 1 huge tool) replaced with 4 focused tools:
  - `git_core` (11 ops): status, log, diff, show, init, clone, add, commit, push, pull, fetch
  - `git_branch` (14 ops): branch lifecycle, merge, rebase, stash, tag
  - `git_admin` (16 ops): remote, reset, revert, cherry-pick, clean, submodule, bisect, worktree
  - `git_blame` (1 op): file blame with optional commit ref
- **Dual transport**: Server runs stdio AND HTTP bridge (port 10713) simultaneously
- **REST API**: `/health`, `/api/git`, `/api/github`, `/api/tools`, `/api/status`
- **Conversational error returns**: All tool handlers use `success_response`/`error_response` with `recovery_options` and `suggested_fixes`
- **MCP HTTP mount**: `mcp.http_app()` mounted at `/mcp` for streamable HTTP clients

### Fixed
- **Git subprocess hang on Windows**: `_run_git` now uses `shell=True` + `cmd.exe` wrapper to bypass potential Windows Job Object limits imposed by Electron/Node.js MCP hosts
- **Server-side timeout**: `_run_git_tool` wraps `asyncio.to_thread` with `asyncio.wait_for(timeout=25)` to catch hangs before the MCP client timeout fires
- **Hardcoded git path**: `_GIT_EXE` hardcoded to `C:\Program Files\Git\bin\git.exe` — avoids PATH resolution issues in MCP child processes
- **Entry point**: `__init__.py` exports `main` from `server.py`; `__main__.py` delegates to `server.main()`

### Changed
- **Environment cleanup**: `_git_env()` stripped `GIT_CONFIG_NOSYSTEM` and hardcoded config paths — uses same `_no_prompt_env()` as `github_ops`
- **`-C` flag**: Git working directory set via `git -C <path>` instead of `subprocess.run(cwd=...)` to avoid `lpCurrentDirectory` issues
- **Removed `CREATE_NO_WINDOW`**: Swapped for `shell=True` in `_run_git` to escape job object constraints
- **Ruff clean**: 0 lint errors across all source files

## [0.4.0] - 2026-04-06

### Added
- **Automatic gh Discovery**: Hardened Windows path discovery for `gh.exe` in `C:\Program Files\GitHub CLI` and `scoop` shims.
- **Environment Resilience**: Server now functions correctly even if the system `PATH` is missing key CLI tools (gh, just, winget).

### Changed
- **FastMCP 3.2.0**: Upgraded core framework to latest SOTA for improved tool registry performance and tool-calling reliability.
- **Dependency Refresh**: Updated project metadata and core dependencies.

## [0.3.0] - 2025-03-19
- Initial FastMCP 3.1 implementation.
- Support for 100+ Git and GitHub operations.
