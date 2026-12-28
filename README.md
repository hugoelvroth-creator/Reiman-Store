# Reiman Store

Online catalog for Reiman PRO (hugoelvroth-creator/reiman-store). The Reiman Store app reads `catalog.json` from this repository.

- `updates/` holds system updates (`reiman-update-<version>.sh`). They appear in Reiman Store > System updates.
- `get-update.py` downloads the newest update into Downloads: `curl -sL https://raw.githubusercontent.com/hugoelvroth-creator/reiman-store/main/get-update.py | python3`
- `apps/<id>/` holds Linux apps: a package (`.tar.gz`, `.zip` or `.AppImage`) and an icon. They appear in the Store and install with one tap.

Every file in `catalog.json` has a SHA-256 checksum (big files can also be listed as `parts`); the Store refuses a download that doesn't match.

## Adding an app

1. Put the app in `apps/<id>/` as `<id>-<version>.tar.gz` (one folder inside, with a start script) and `icon.png` (256×256).
2. Add an entry to `apps` in `catalog.json`:

```json
{ "id": "flightsim", "name": "Flight Simulator", "tagline": "Fly anywhere", "desc": "…", "category": "Games",
  "dev": "Hugo", "version": "1.0", "url": "apps/flightsim/flightsim-1.0.tar.gz", "sha256": "…", "size": 12345,
  "exec": "run.sh", "appId": "the-window-app-id", "icon": "apps/flightsim/icon.png" }
```

`exec` is the program to start, relative to the package's folder. `appId` is the program's window name, so the taskbar can match its window.
