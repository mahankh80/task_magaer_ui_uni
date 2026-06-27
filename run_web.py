"""Entry point for Phase 2 web UI: python run_web.py"""

from __future__ import annotations

import sys
from pathlib import Path

import uvicorn

from todo_manager.api import create_app
from todo_manager.main import get_project_root


def main() -> int:
    root = get_project_root()
    dist = root / "web" / "dist"
    serve_static = dist if dist.is_dir() else None

    if serve_static:
        print(f"Serving UI from {dist}")
    else:
        print("UI build not found. API only — run: cd web && npm install && npm run build")
        print("For development: cd web && npm run dev  (proxies /api to :8000)")

    app = create_app(serve_static=serve_static)
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
