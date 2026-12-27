# git-github-mcp — Agent Guide

## Overview
FastMCP 3.2.0+ hardened substrate for Git (local) and GitHub (gh CLI)

## Entry Points
- `uv run git-github-mcp` → `git_github_mcp.__main__:main`

## Standards
- FastMCP 3.2+ portmanteau tool pattern — tools use `operation` enum param
- Responses: structured dicts with `success`, `message`, domain-specific fields
- Dual transport: stdio (Claude Desktop) + HTTP (`MCP_TRANSPORT=http`)
- See [mcp-central-docs](https://github.com/sandraschi/mcp-central-docs) for fleet-wide coding standards

## Key Files
- `README.md` — full documentation
- `pyproject.toml` — build config and entry points
- `CLAUDE.md` — Claude Code context (if present)

Install docs: follow mcp-central-docs/standards/AGENT_INSTALL_REFERENCE.md

## Breakfast runner

```powershell
copy config\fleet-repos.example.txt config\fleet-repos.txt
uv run python scripts/run_morning_digest.py --deliver file,aiwatcher
.\scripts\install_morning_task.ps1
```

MCP: `fleet_morning_digest` · `fleet_ops(operation="full_suite")` · HTTP: `POST /api/fleet-suite` · Web: `http://127.0.0.1:10714/breakfast`

Fleet ops: `registry_load`, `port_audit`, `docs_gate`, `quarantine_report`, `ci_pulse`, `dependabot_digest`, `mention_inbox`, `ack_drafts`, `local_dirty`, `release_drift`, `grade_snapshot`, `gitingest_bundle`, `runner_status`, `weekly_retro`, `council_payload`, `full_suite`.


## Fleet rules: line endings and branches

- Line endings are LF only (UTF-8, no BOM); only `.bat` and `.cmd` keep CRLF. The repo's
  `.gitattributes` (`* text=auto eol=lf`) and `.editorconfig` enforce this; do not remove or
  loosen them. If a tool wrote CRLF, convert your own files back to LF before committing, and
  never commit a whole-file line-ending diff.
- One trunk: work on the default branch. Do not leave `agent/*`, feature or WIP branches behind.
  If a risky change needs isolation, use a short-lived branch or worktree, rebase it onto the
  trunk, merge it and delete it before you finish.
- Before pushing, `git fetch` and rebase onto the remote trunk. Never force-push the trunk.
- Full rules: `mcp-central-docs/templates/agent_kit/AGENTS.md` and
  `mcp-central-docs/standards/GIT_AND_GITHUB.md`.
