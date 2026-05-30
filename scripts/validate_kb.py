from pathlib import Path
import re
import json

ROOT = Path(__file__).resolve().parents[1]
KB_DIR = ROOT / "knowledge_base"
GUIDES_DIR = KB_DIR / "guides"
CASES_DIR = KB_DIR / "cases"

REQUIRED_GUIDES = [
    "01_kpi_dictionary.md",
    "02_troubleshooting_playbook.md",
    "03_oran_policy_guardrails.md",
    "04_capacity_bound_guide.md",
    "05_rf_coverage_interference_guide.md",
    "06_mobility_handover_guide.md",
    "07_rach_accessibility_guide.md",
    "08_pucch_ul_control_guide.md",
    "09_agent_response_templates.md",
]

REQUIRED_CASE_FIELDS = [
    "title:", "domain:", "technology:", "scenario:",
    "issue_type:", "confidence_label:", "primary_kpis:"
]

def has_front_matter(text: str) -> bool:
    return text.startswith("---") and "---" in text[3:]

def extract_front_matter(text: str) -> str:
    if not has_front_matter(text):
        return ""
    return text.split("---", 2)[1]

def extract_headings(text: str) -> list[str]:
    return re.findall(r"^#{1,4}\s+(.+)$", text, flags=re.MULTILINE)

def validate_markdown_file(path: Path, min_headings: int, min_chars: int) -> list[str]:
    errors = []
    text = path.read_text(encoding="utf-8")
    if not has_front_matter(text):
        errors.append("missing YAML-style front matter")
    if len(extract_headings(text)) < min_headings:
        errors.append("too few Markdown headings")
    if len(text.strip()) < min_chars:
        errors.append("document looks too short")
    return errors

def main() -> int:
    print(f"Project root: {ROOT}")
    print(f"Knowledge base: {KB_DIR}")

    invalid = []

    if not GUIDES_DIR.exists():
        print("ERROR: knowledge_base/guides folder not found.")
        return 1
    if not CASES_DIR.exists():
        print("ERROR: knowledge_base/cases folder not found.")
        return 1

    missing_guides = [f for f in REQUIRED_GUIDES if not (GUIDES_DIR / f).exists()]
    if missing_guides:
        print("\nMissing required guide files:")
        for f in missing_guides:
            print(f" - {f}")
        return 1

    for filename in REQUIRED_GUIDES:
        for err in validate_markdown_file(GUIDES_DIR / filename, min_headings=3, min_chars=500):
            invalid.append((filename, err))

    case_files = sorted(CASES_DIR.glob("case_*.md"))
    if len(case_files) < 10:
        print(f"ERROR: expected at least 10 case files, found {len(case_files)}.")
        return 1

    for path in case_files:
        text = path.read_text(encoding="utf-8")
        front_matter = extract_front_matter(text)
        for field in REQUIRED_CASE_FIELDS:
            if field not in front_matter:
                invalid.append((path.name, f"missing metadata field: {field}"))
        for err in validate_markdown_file(path, min_headings=6, min_chars=800):
            invalid.append((path.name, err))

    if invalid:
        print("\nInvalid files:")
        for filename, reason in invalid:
            print(f" - {filename}: {reason}")
        return 1

    guide_manifest = KB_DIR / "00_manifest.json"
    if guide_manifest.exists():
        json.loads(guide_manifest.read_text(encoding="utf-8"))
        print("Guide manifest found and valid JSON.")

    cases_manifest = CASES_DIR / "00_cases_manifest.json"
    if not cases_manifest.exists():
        print("ERROR: cases manifest not found.")
        return 1
    data = json.loads(cases_manifest.read_text(encoding="utf-8"))
    print(f"Cases manifest found and valid JSON. Case count: {data.get('case_count')}")

    print("\nKnowledge base validation passed.")
    print(f"Validated {len(REQUIRED_GUIDES)} guide documents.")
    print(f"Validated {len(case_files)} synthetic RCA case documents.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
