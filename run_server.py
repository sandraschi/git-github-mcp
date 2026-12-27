"""PyInstaller entry point: HTTP for the desktop app, stdio for MCP clients.

With MCP_PORT set (the desktop app does that) it serves the web bridge: the /api
routes that the window calls, /health, and MCP at /mcp. Without it, MCP over stdio.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

port = os.environ.get("MCP_PORT") or os.environ.get("PORT")
host = os.environ.get("MCP_HOST", "127.0.0.1")

if port:
    os.environ["WEB_PORT"] = port  # reported by /health

    import uvicorn

    from git_github_mcp.server import web_app

    uvicorn.run(web_app, host=host, port=int(port), log_level="info")
else:
    from git_github_mcp.server import main

    main()
