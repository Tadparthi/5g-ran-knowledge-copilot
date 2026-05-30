from __future__ import annotations

from pathlib import Path
import sys
import importlib.util

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

def main() -> int:
    dashboard_path = ROOT / "dashboard" / "streamlit_app.py"

    if not dashboard_path.exists():
        print("ERROR: dashboard/streamlit_app.py not found.")
        return 1

    print("Dashboard file exists.")
    print("Note: Streamlit apps are tested by running:")
    print("python scripts/run_dashboard.py")

    # Avoid importing the Streamlit app if streamlit is not installed in environment.
    try:
        import streamlit  # noqa: F401
    except ImportError:
        print("Streamlit is not installed in this environment. Install with: pip install -r requirements.txt")
        return 0

    spec = importlib.util.spec_from_file_location("streamlit_app", dashboard_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    assert hasattr(module, "main")
    print("Dashboard import passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
