# Maintaining the community profile

Edit the root `README.md` (which references assets via `./profile/assets/...`),
then run `python scripts/sync-profile.py` to update `profile/README.md`.

`profile/README.md` lives inside `profile/` alongside `profile/assets/`, so the
sync script rewrites `./profile/assets/...` to `./assets/...` and resolves links
to root community health files (`CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`,
`SUPPORT.md`, `SECURITY.md`, and `docs/`) for the GitHub organization profile.

Run `python scripts/sync-profile.py --check` to verify that `profile/README.md`
is in sync with `README.md`.

Run `python scripts/generate-assets.py` to regenerate all raster and animated
brand assets in `profile/assets/` from the master illustrations in
`profile/assets/sources/`. Requires `Pillow` and `numpy`.
