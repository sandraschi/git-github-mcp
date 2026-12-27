# git-github-mcp

Local git and GitHub operations for your AI agent - 12 MCP tools, maintainer suite and React dashboard.

No PATH surgery, no auth wrestling.

## Install (Windows)

1. Download `git-github-mcp-0.6.6-setup.exe` from
   [Releases](https://github.com/sandraschi/git-github-mcp/releases/latest) and run it.
   The installer is unsigned, so Windows SmartScreen warns: choose **More info > Run anyway**.
2. Install git and the GitHub CLI if you do not have them: `winget install Git.Git GitHub.cli`
3. Run `gh auth login` once (see [docs/ONBOARDING.md](docs/ONBOARDING.md)).
4. Start **git-github-mcp** from the Start menu.

For Claude Desktop, download `git-github-mcp-0.6.6.mcpb` from the same page and drag it onto
the Claude Desktop window (needs [uv](https://docs.astral.sh/uv/)).
All methods: [INSTALL.md](INSTALL.md).

## What this wraps

[git](https://git-scm.com/doc) (local version control) and
[GitHub](https://docs.github.com) via the [`gh` CLI](https://cli.github.com/manual)
— history, branches, PRs, issues, releases, Actions, stars, search. Full
story, usage patterns, and the Gitee alternative: [docs/WRAPPEE.md](docs/WRAPPEE.md).

## Preview

| Dashboard | Activity |
|-----------|----------|
| ![Dashboard](docs/screenshots/dashboard.png) | ![Activity](docs/screenshots/activity.png) |
*Repo hero with KPIs and stars glance (left); recent changes and cloud fleet (right). From source: backend `:10713`, frontend `:10714`. Installed app: `:11342`.*

## What You Can Do

- **Everyday git**: status, log, diff, clone (shallow `depth=1`), commit, push/pull — `git_core`
- **Branches & surgery**: merge, rebase, stash, tags, reset/revert, bisect, worktrees — `git_branch`, `git_admin`
- **GitHub**: issues, PRs (with triage-ready comments metadata), releases, workflows, secrets, code search, discussions (GraphQL via `gh api`) - `github_ops` (73 ops)
- **Stars intelligence**: received-vs-given, per-repo boards, stargazer trajectory — `/stars`
- **CI monitor**: success/failed tiles, log tails, rerun + AI diagnose — `/ci`
- **Maintainer autopilot**: morning digest, stale flags, 15 fleet ops + full suite — `/breakfast`
- **Agentic workflows**: natural-language plans executed as tool steps (needs a sampling-capable client)
- **Learn inside the app**: git/GitHub/fleet lectures (`/lectures`) + guided help (`/help`)

Full reference: [docs/TOOLS.md](docs/TOOLS.md).


## Example Prompts

> "What is the git status of my current repo?"

> "List open PRs across my repos that went stale this week."

> "Find repos tagged mcp with low maintenance activity."

## Documentation

| Doc | Contents |
|-----|----------|
| [Installation](INSTALL.md) | All install methods, prerequisites |
| [Onboarding](docs/ONBOARDING.md) | `gh` install/auth, PAT, sanity check |
| [Wrapped app](docs/WRAPPEE.md) | git/GitHub history, patterns, Gitee |
| [Architecture](docs/ARCHITECTURE.md) | Transports, ports, request flow |
| [Configuration](docs/CONFIGURATION.md) | Env vars, config options |
| [Tool Reference](docs/TOOLS.md) | All 12 tools, resources, prompts |
| [Development](docs/DEVELOPMENT.md) | Contributing, local setup, gates |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | Common issues, fixes |

## Requirements

Windows 10/11 for the desktop app; macOS works with the Claude Desktop bundle.
`git` + `gh` CLI (`winget install Git.Git GitHub.cli`). The desktop app needs no Python;
the bundle needs `uv`. No API keys - the MCP server never calls an LLM itself.

## Bugs

Bug reports and feature requests go to [GitHub Issues](../../issues) using the
issue forms (a bug report needs version + reproducer, no exceptions).
GitHub is also where PRs happen; questions belong in
[Discussions](../../discussions). Never post tokens or credentials - redact and
rotate first; security-sensitive reports go through a
[private advisory](../../security/advisories/new).

## License

MIT
