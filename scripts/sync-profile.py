"""Validate the GitHub organization profile README assets and internal references."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE_DIR = ROOT / "profile"
PROFILE = PROFILE_DIR / "README.md"
REPO_BLOB = "https://github.com/GDC-Parul-University/.github/blob/main/"


def validate_profile() -> list[str]:
    errors: list[str] = []
    if not PROFILE.exists():
        return [f"Missing profile README: {PROFILE}"]
    text = PROFILE.read_text(encoding="utf-8")

    # Verify all relative ./assets/... references inside profile/README.md
    for rel in re.findall(r'\./(assets/[^\s"\'>]+)', text):
        if not (PROFILE_DIR / rel).exists():
            errors.append(f"Missing profile asset: profile/{rel}")

    # Verify all links pointing to this repository's main branch resolve locally
    for rel in re.findall(re.escape(REPO_BLOB) + r'([^\s"\')>]+)', text):
        target = ROOT / rel.split("#", 1)[0]
        if not target.exists():
            errors.append(f"Broken repository link in profile/README.md: {rel}")

    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate profile/README.md assets and repository links",
    )
    parser.parse_args()
    errors = validate_profile()
    if errors:
        raise SystemExit("\n".join(errors))
    print("profile/README.md assets and links are valid.")


if __name__ == "__main__":
    main()
