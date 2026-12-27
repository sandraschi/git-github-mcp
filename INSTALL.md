# Installing git-github-mcp

Git (local) and GitHub operations as a desktop app, and for Claude Desktop and Claude Code.

---

## Windows desktop app

1. Download `git-github-mcp-0.6.6-setup.exe` from
   [Releases](https://github.com/sandraschi/git-github-mcp/releases/latest) and run it.
   It installs for your user only and needs no administrator rights.
2. The installer is unsigned, so Windows SmartScreen warns: choose **More info > Run anyway**.
3. Install git and the GitHub CLI (table below) and run `gh auth login` once.
4. Start **git-github-mcp** from the Start menu. On Home, Repos and Commits, enter the path of a
   local git repository to see its state.

The app starts its own server on `127.0.0.1:11342` and stops it when you close the window. It does
not add itself to Claude Desktop; use one of the options below for that.

---

## Prerequisites

Install these if you don't have them already. Windows commands use
[winget](https://learn.microsoft.com/en-us/windows/package-manager/winget/)
(built into Windows 10 1809+ / Windows 11):

| Tool | Required for | Windows | macOS |
|------|-------------|---------|-------|
| **Claude Desktop** | Options A to C | [claude.ai/download](https://claude.ai/download) | same |
| **git** | local git operations (all options) | `winget install Git.Git` | `brew install git` |
| **gh CLI** | GitHub operations (all options) | `winget install GitHub.cli` | `brew install gh` |
| **uv** | Options A to D | `winget install astral-sh.uv` | `brew install uv` |
| **Node.js** | Option B only | `winget install OpenJS.NodeJS` | `brew install node` |

> **Windows:** After any winget install, **close and reopen PowerShell** so PATH updates apply.
> **macOS:** use `brew install git gh uv node` equivalents.

After installing gh CLI, authenticate once:

```powershell
gh auth login
```

---

## Option A - Claude Desktop bundle: drag and drop

Needs [uv](https://docs.astral.sh/uv/) (table above), which also gets Python and the packages
at the first start.

1. Go to [Releases](https://github.com/sandraschi/git-github-mcp/releases/latest)
2. Download `git-github-mcp-*.mcpb`
3. Open Claude Desktop
4. Drag the `.mcpb` file onto the Claude Desktop window and accept the install prompt

**Pass criteria:** server appears in the MCP list with no terminal steps.

---

## Option B — mcpb CLI

`mcpb` is **not** on PyPI — `uvx mcpb` will fail. Requires Node.js:

```powershell
winget install OpenJS.NodeJS --accept-source-agreements --accept-package-agreements
# Close and reopen terminal, then:
npx @anthropic-ai/mcpb install https://github.com/sandraschi/git-github-mcp
```

Restart Claude Desktop after install completes.

---

## Option C — Manual Configuration

```powershell
winget install astral-sh.uv --accept-source-agreements --accept-package-agreements
winget install Git.Git --accept-source-agreements --accept-package-agreements
# Close and reopen terminal

git clone https://github.com/sandraschi/git-github-mcp
cd git-github-mcp
uv sync --all-extras
```

Edit Claude Desktop config:

- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "git-github-mcp": {
      "command": "uv",
      "args": [
        "--directory",
        "C:\\path\\to\\git-github-mcp",
        "run",
        "git-github-mcp",
        "--stdio"
      ],
      "env": {
        "PYTHONUNBUFFERED": "1"
      }
    }
  }
}
```

Replace `C:\\path\\to\\git-github-mcp` with your actual clone path. Restart Claude Desktop.

> With `GIT_GITHUB_WEB=1` the server also starts a FastAPI HTTP bridge on port 10713. See
> [HTTP bridge endpoints](#http-bridge-endpoints) below.

---

## Option D — Developer Mode

For contributing or running from source with live reload.
See [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) for the full toolchain
(uv, just, pre-commit) and the `just ci` gate.

```powershell
winget install Casey.Just --accept-source-agreements --accept-package-agreements
git clone https://github.com/sandraschi/git-github-mcp
cd git-github-mcp
just bootstrap
.\start.ps1
```

This starts the React frontend (Vite, port 10714) + FastAPI backend
(port 10713).

| Switch | Effect |
|--------|--------|
| `-BackendOnly` | Skip Vite frontend |
| `-NoBrowser` | Don't auto-open browser |

---

## Verify Installation

In Claude Desktop, try:

> "What is the git status of my current repo?"

You should see a structured response from `git_core`. If you get "tool not found", restart
Claude Desktop and check that the server appears in Settings → MCP Servers.

---

## GitHub Token

`github_ops` uses gh CLI auth by default. To use a PAT instead, add to the `env` block:

```json
"env": {
  "PYTHONUNBUFFERED": "1",
  "GH_TOKEN": "ghp_your_token_here"
}
```

---

## Environment Variables

`GH_TOKEN` above is the only variable most installs need. Full reference
(transport, web bridge, fleet suite, digest sinks):
[docs/CONFIGURATION.md](docs/CONFIGURATION.md).

> **No LLM keys required.** The server never calls a model itself. The two
> agentic workflows plan via client-side sampling (Claude Desktop,
> Antigravity); the web `/chat` page optionally uses a local Ollama model.

---

## HTTP Bridge Endpoints

REST mirror of the tools on port 10713 (installed app: 11342) (`/health`, `/api/status`,
`/api/tools`, `/api/git`, `/api/github`, …). Full route table:
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

---

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| `github_ops` — "gh CLI not found" | `winget install GitHub.cli` then `gh auth login` |
| `github_ops` — "not logged in" | `gh auth login` or set `GH_TOKEN` |
| `git_core` times out after 25 s | Windows Job Object issue under Electron — use `/api/git` REST fallback |
| Server not in Claude Desktop | Run `uv run git-github-mcp --stdio` directly to see error; check config path |
| Port 10713 already in use | `Get-NetTCPConnection -LocalPort 10713` then kill the owner |
| `uv` not found | `winget install astral-sh.uv`; reopen terminal |
| `uvx mcpb` fails | Expected — use Option A or `npx @anthropic-ai/mcpb` |

Full diagnostics: [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) · [open an issue](https://github.com/sandraschi/git-github-mcp/issues)

---

*Feature overview: [README.md](README.md)*
