# BAMSI-website
Source code for the website of BAMSI (BAloxavir Meta-analysis in Severe Influenza), a prospective meta-analysis of randomised trials of baloxavir in people hospitalised with influenza, with an embedded Study Within A Review (SWAR) comparing aggregate-data and individual participant data approaches.

The site is built with [Quarto](https://quarto.org) and follows the design of the [ADHD-HIV-PrEP website](https://github.com/alainamstutz/adhd-hiv-prep).

## Structure
- `index.qmd` – home page (brief summary)
- `Project.qmd` – the project
- `Team.qmd` – the BAMSI collaboration, grouped by Core Team, PPIE Panel, Collaborating Trialists, International Advisory Group and stakeholders
- `News.qmd` – news (pictures in `images/news/`)
- `people.yml` – all team members; `people_group` sets the group on the Team page and `order` the position within it
- `_ejs/people-grid.ejs` – template for the team cards
- `styles.css` – theme and page styles

## Logo
The logo is an influenza virion whose core is a forest plot pooling into a diamond. Files are in `images/logo/`:
- `bamsi_logo_dark.svg` / `bamsi_logo_light.svg` – full logo with tagline, for light / dark backgrounds
- `bamsi_logo_compact_*.svg` – logo without tagline (the navbar uses the light version)
- `bamsi_icon_*.svg` – mark only; `bamsi_favicon.svg` – simplified mark for the browser tab

The text is converted to outlines (font: [Figtree](https://github.com/erikdkennedy/figtree), SIL Open Font License 1.1), so the SVGs need no fonts installed. To regenerate them: `python tools/make_logo.py <path/to/Figtree[wght].ttf> images/logo` (requires `fonttools`).

## Build
Run `quarto render` in the repository root. The site is written to `docs/` (for GitHub Pages).
