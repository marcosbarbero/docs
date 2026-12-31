# marcosbarbero/docs

Multi-app documentation site for the apps I ship as an independent developer. Served via GitHub Pages at <https://marcosbarbero.github.io/docs/>.

One folder per app. Today:

- [`panoply/`](./panoply/) — Panoply (iOS panorama / profile-grid slicer; code name PanoSlice). Its landing page copy lives in `_data/panoply/<locale>.yml`, one file per language with the same keys, and its layout in `_layouts/panoply.html`.

Future apps land under their own folder. Per-app docs are the canonical user-facing source for App Store **Privacy Policy URL**, **Support URL**, and **Marketing URL** values.

Pages of Panoply must not read as if an AI wrote them. `tools/plain_text_check.py` checks that for all six languages, and GitHub runs it on every pull request.
