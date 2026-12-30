# Maintaining the community profile

The organization profile lives in `profile/README.md`, with its artwork in
`profile/assets/`. The root `README.md` documents this `.github` repository
itself.

Run `python scripts/sync-profile.py --check` to verify that every `./assets/...`
image reference and repository link in `profile/README.md` resolves cleanly.

Run `python scripts/generate-assets.py` to regenerate raster and animated assets
in `profile/assets/` from the master illustrations in `profile/assets/sources/`.
Requires `Pillow` and `numpy`.
