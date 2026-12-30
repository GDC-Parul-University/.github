"""Keep the GitHub organization profile in sync with the repository README."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "profile" / "README.md"


def render_profile() -> str:
    content = (ROOT / "README.md").read_text(encoding="utf-8")
    # Root README points to ./profile/assets/...; profile/README.md sits inside profile/
    content = content.replace("./profile/assets/", "./assets/")
    # Ensure relative repo file links inside profile/README.md resolve on the org profile page
    repo_blob = "https://github.com/GDC-Parul-University/.github/blob/main/"
    for target in ("CODE_OF_CONDUCT.md", "CONTRIBUTING.md", "SUPPORT.md", "SECURITY.md", "docs/"):
        content = content.replace(f"]({target}", f"]({repo_blob}{target}")
        content = content.replace(f'href="{target}', f'href="{repo_blob}{target}')
    return content


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check without writing")
    args = parser.parse_args()
    content = render_profile()
    if args.check:
        if not PROFILE.exists() or PROFILE.read_text(encoding="utf-8") != content:
            raise SystemExit("Profile is out of date. Run python scripts/sync-profile.py.")
        return
    PROFILE.parent.mkdir(parents=True, exist_ok=True)
    PROFILE.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
