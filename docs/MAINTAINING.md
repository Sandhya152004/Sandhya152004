# Maintaining this profile

| To change | Edit | Then |
| --- | --- | --- |
| Text, links, case files | `README.md` | commit |
| A card, the hero or another designed panel | `scripts/build_static.py` | `python3 scripts/build_static.py`, commit `assets/` |
| Which repositories the dashboard may name | `SHOWN` in `scripts/build_live.py` | commit, the workflow redraws |
| The focus line, or what "active" means | `FOCUS` and `ACTIVE_DAYS` in `scripts/build_live.py` | commit, the workflow redraws |
| When a planned project gets a repository | its `card(...)` in `scripts/build_static.py`, and a link in `README.md` | rebuild, commit |

Python 3.9 or newer is enough. There is nothing to install.

## What belongs here

Personal, public work only. Nothing from an employer, a client or a private repository. The dashboard
names only the repositories listed in `SHOWN`, so a new repository never appears by accident.

## How it works

- GitHub removes CSS and JavaScript from READMEs, so each panel is an SVG image. Motion is CSS inside
  the SVG and stops for visitors who prefer reduced motion.
- Fonts do not load inside README images, so text is drawn from the outlines in `scripts/glyphs.json`
  (Spectral, IBM Plex Mono, IBM Plex Sans, all under the SIL Open Font License 1.1).
- Wide panels have a `-mobile` version for screens up to 600 px. Cards use one size and wrap.
- `.github/workflows/lab.yml` runs daily. It uses GitHub's own short-lived token and no stored secret, and
  writes the live panels to the single-commit `live` branch. If GitHub's data is incomplete, the
  run fails and the previous panels stay.
- GitHub can pause scheduled workflows in a public repository after 60 days without activity. If the
  date on the dashboard stops moving, re-enable the workflow in the Actions tab.

Tests: `python3 -m unittest discover -s tests`

## Moving the lab to its own repository

`engineering-lab/` is self-contained. To give it its own repository, create `engineering-lab` on GitHub, copy the
folder's contents there, change the lab panel's link in `README.md`, and remove the folder here.
