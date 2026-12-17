# BAMSI-website
Source code for the website of BAMSI (BAloxavir Meta-analysis in Severe Influenza), a prospective meta-analysis of randomised trials of baloxavir in people hospitalised with influenza, with an embedded Study Within A Review (SWAR) comparing aggregate-data and individual participant data approaches.

The site is built with [Quarto](https://quarto.org) and follows the design of the [ADHD-HIV-PrEP website](https://github.com/alainamstutz/adhd-hiv-prep).

## Structure
- `index.qmd` – home page (brief summary)
- `Project.qmd` – the project
- `Team.qmd` – the BAMSI collaboration, grouped by Core Team, PPIE Panel, Collaborating Trialists, International Advisory Group and stakeholders
- `News.qmd` – news
- `people/<name>/index.qmd` – one profile per person; `people_group` sets the group on the Team page and `order` the position within it
- `_ejs/people-grid.ejs` – template for the team cards
- `styles.css` – theme and page styles

## Build
Run `quarto render` in the repository root. The site is written to `docs/` (for GitHub Pages).
