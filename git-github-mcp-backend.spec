# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import copy_metadata

datas = [('src/git_github_mcp', 'git_github_mcp')]
# Packages that read their own version at runtime
for pkg in ('fastmcp', 'mcp', 'prefab_ui', 'opentelemetry-api', 'email-validator'):
    datas += copy_metadata(pkg)

a = Analysis(
    ['run_server.py'],
    pathex=['src'],
    datas=datas,
    hiddenimports=[
        'uvicorn.logging',
        'uvicorn.loops',
        'uvicorn.loops.asyncio',
        'uvicorn.protocols',
        'uvicorn.protocols.http',
        'uvicorn.protocols.http.httptools_impl',
        'uvicorn.protocols.http.h11_impl',
        'uvicorn.lifespan',
        'uvicorn.lifespan.on',
        'prefab_ui.app',
        'prefab_ui.components',
        '_strptime',
    ],
    # Whole packages, not a filter on name parts of binaries: that one also drops files of
    # packages that are needed (TAURI_PRODUCTION_PITFALLS.md row 16).
    excludes=[
        'tkinter',
        'setuptools',
        'pip',
        'wheel',
        'test',
        'tests',
        '_distutils_hack',
        'torch',
        'playwright',
        'matplotlib',
        'pandas',
        'scipy',
        'sklearn',
        'pyarrow',
        'numba',
    ],
    noarchive=True,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    name='git-github-mcp-backend',
    debug=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    # With console=False sys.stderr can be None and uvicorn crashes (BUG-108). backend.rs
    # starts the exe with CREATE_NO_WINDOW, so no terminal shows.
    console=True,
)
