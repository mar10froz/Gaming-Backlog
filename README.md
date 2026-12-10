# My Games

A personal tracker for my gaming history (2018 onward) and backlog: hours per year, one multi-select filter for year and platform, a drag-to-reorder backlog, and cover art for every game.

## Use it on Android

1. Open the GitHub Pages site in Chrome on your phone.
2. Tap the ⋮ menu, then **Add to Home screen** (or **Install app**).
3. It now opens full screen like any app, and works offline after the first visit.

Your edits are saved in the browser on that device. Use **Download backup** at the bottom of the page now and then, and **Restore backup** to move your data to another device.

## Hosting

GitHub Pages serves the `docs/` folder from `main` (Settings → Pages → Deploy from a branch → `main` / `docs`).

## Editing the seed data

`scripts/template.html` and `scripts/seed-state.json` produce `docs/index.html`: run `python3 scripts/build_web.py`. The seed only loads on a device that has no saved data yet.
