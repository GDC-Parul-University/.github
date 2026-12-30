# Maintaining the community profile

Edit the root `README.md`, then run `python scripts/sync-profile.py` to update
`profile/README.md`, which GitHub displays on the organization profile page.
The sync script converts relative `./assets/` paths to absolute raw GitHub URLs
so all artwork renders properly on the organization profile.

Run `python scripts/sync-profile.py --check` to verify that `profile/README.md`
is in sync with `README.md`.

Run `python scripts/generate-assets.py` to regenerate all raster and animated
brand assets in `assets/` from the master illustrations in `assets/sources/`.
Requires `Pillow` and `numpy`.
