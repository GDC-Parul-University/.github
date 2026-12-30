"""Keep the GitHub organization profile in sync with the repository README."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "profile" / "README.md"
ASSET_BASE = "https://raw.githubusercontent.com/GDC-Parul-University/.github/main/assets/"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check without writing")
    args = parser.parse_args()
    content = (ROOT / "README.md").read_text(encoding="utf-8").replace("./assets/", ASSET_BASE)
    if args.check:
        if not PROFILE.exists() or PROFILE.read_text(encoding="utf-8") != content:
            raise SystemExit("Profile is out of date. Run python scripts/sync-profile.py.")
        return
    PROFILE.parent.mkdir(parents=True, exist_ok=True)
    PROFILE.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
