from __future__ import annotations

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "ARCHITECTURE.md",
    "DEPLOYMENT_GUIDE.md",
    "PORTFOLIO_SUMMARY.md",
    "INTERVIEW_STORY.md",
    "RESUME_BULLETS.md",
    "PROJECT_COMPLETION_CHECKLIST.md",
    "GITHUB_PUSH_GUIDE.md",
    "Dockerfile",
    "Dockerfile.dashboard",
    "docker-compose.yml",
    "render.yaml",
    "app/main.py",
    "app/rag_service.py",
    "dashboard/streamlit_app.py",
    "evals/rag_eval_dataset.json",
]

def main() -> int:
    print("Final Smoke Test")
    print("================")

    missing = [rel for rel in REQUIRED_FILES if not (ROOT / rel).exists()]
    if missing:
        print("Missing files:")
        for rel in missing:
            print(f"- {rel}")
        return 1

    checks = [
        [sys.executable, str(ROOT / "scripts" / "validate_kb.py")],
        [sys.executable, str(ROOT / "scripts" / "build_local_index.py")],
        [sys.executable, str(ROOT / "scripts" / "test_api_direct.py")],
        [sys.executable, str(ROOT / "scripts" / "run_rag_evals.py"), "--fail-under", "0.30"],
        [sys.executable, str(ROOT / "scripts" / "check_docker_readiness.py")],
    ]

    for cmd in checks:
        print(f"Running: {' '.join(cmd)}")
        result = subprocess.run(cmd, cwd=str(ROOT))
        if result.returncode != 0:
            return result.returncode

    print("Final smoke test passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
