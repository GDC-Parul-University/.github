# Maintaining the community profile

Edit the root `README.md`, then run `python scripts/sync-profile.py` to update
`profile/README.md`, which GitHub uses for the organization profile. The
profile uses absolute image URLs so the assets resolve on the organization page.

Run `python scripts/generate-identity.py` to regenerate the current SVG artwork.
This script uses only the Python standard library. The SVGs are included in the
repository so readers do not need Python.

Run `python scripts/sync-profile.py --check` to check the profile for drift.

The earlier raster artwork remains in `assets/` for reference. Its generator,
`scripts/generate-assets.py`, requires Pillow.
