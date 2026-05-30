from __future__ import annotations

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "Dockerfile",
    "Dockerfile.dashboard",
    "docker-compose.yml",
    ".dockerignore",
    "requirements.txt",
    "app/main.py",
    "app/rag_service.py",
    "dashboard/streamlit_app.py",
    "scripts/validate_kb.py",
    "scripts/inspect_chunks.py",
    "scripts/build_local_index.py",
]


def main() -> int:
    print("Docker readiness check")
    print("======================")

    missing = []
    for rel_path in REQUIRED_FILES:
        path = ROOT / rel_path
        if path.exists():
            print(f"OK: {rel_path}")
        else:
            print(f"MISSING: {rel_path}")
            missing.append(rel_path)

    if missing:
        print("\nERROR: missing required Docker files.")
        return 1

    print("\nRunning core project checks...")

    checks = [
        [sys.executable, str(ROOT / "scripts" / "validate_kb.py")],
        [sys.executable, str(ROOT / "scripts" / "inspect_chunks.py")],
        [sys.executable, str(ROOT / "scripts" / "build_local_index.py")],
        [sys.executable, str(ROOT / "scripts" / "test_api_direct.py")],
    ]

    for cmd in checks:
        print(f"\nRunning: {' '.join(cmd)}")
        result = subprocess.run(cmd, cwd=str(ROOT))
        if result.returncode != 0:
            print("ERROR: check failed.")
            return result.returncode

    print("\nDocker readiness check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
