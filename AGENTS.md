# AGENTS.md — matthummel-pa profile

This repository is the GitHub profile for **matthummel-pa** (Matt Hummel). The README is the
landing page; two scripts keep it current from GitHub Actions.

## Profile overview (apply to every edit)

- **Role focus:** WordPress developer. Custom WordPress on the Roots stack (Bedrock, Sage 11,
  Trellis): themes, plugins, and the web apps and automations around them.
- **Core stack:** PHP 8.3, JavaScript/TypeScript, Tailwind CSS v4, Vite, Docker, Composer, n8n.
- **Retired:** Microsoft Power Platform (Power Apps, Power Automate, SharePoint, Dataverse). Do
  not add it back anywhere in this profile — not in copy, alt text, topics, or the skills banner.
- Voice: plain, direct, first person. No fake metrics, testimonials, or hype.
- Work shown is sample work built in public unless it says otherwise. Client and employer work
  stays private.

## What is generated (do not hand-edit between the markers)

| Marker pair | Source | Script |
| --- | --- | --- |
| `START_SECTION:projects` | newest 4 on matthummel.com/projects/ (listing order; title, lead, first screenshot, demo, repo) | `.github/scripts/update-site.py` |
| `START_SECTION:posts` | latest 5 journal posts via `wp-json/wp/v2/posts` (title, date, excerpt, featured image) | `.github/scripts/update-site.py` |
| `assets/skills.svg` | `SKILL_GROUPS` in the script; glyphs from simple-icons at build time | `.github/scripts/update-site.py` |
| `START_SECTION:updates` | Top 5 recent updates: one row per public repo (merged PRs, then commits) plus the newest journal post | `.github/scripts/update-activity.py` |
| `START_SECTION:heatmap` / `activity` / `pushed` | GitHub contributions, events, repos | `.github/scripts/update-activity.py` |

`update-readme-activity.yml` runs both scripts hourly and on push to `main`. Each block fails
soft: an unreachable source leaves the existing README text in place.

Run locally: `python3 .github/scripts/update-site.py` and `python3 -m unittest discover -s tests`.

### Top 5 recent updates

The block answers "what changed lately across all the work" without one busy repo filling it.

- **One row per repo.** A repo's row leads with its newest feature from the week before its last
  change (then fix, then docs, then upkeep) and counts what else shipped: `+12 more in 45 days`.
- **Sources:** merged pull requests and commits by `matthummel-pa`, the latest commits of the
  most recently pushed repos (for repos that take direct pushes), and the newest journal post
  from `wp-json/wp/v2/posts`. Only repos owned by the account count. The Actions token reads
  public data only, so private repos never appear.
- **Titles** drop the conventional prefix, the squash `(#12)`, and a trailing `(1.2.3)`. Write PR
  titles a visitor can read; they are the copy.
- **Settings** (env on the "Update activity heatmap and feed" step): `UPDATES_MAX` (default 5),
  `UPDATES_DAYS` (default 45), `UPDATES_SKIP_REPOS` (comma-separated repo names to leave out,
  for example a client build that is public for deploy reasons). The profile repo is always skipped.
- The GitHub token is sent to `api.github.com` only, never to matthummel.com.

## Public repos the README links (check before editing the Open source table)

Link a repo only if it is public. The Acreline and Cobble & Candle theme sources are not public;
the table links their docs repos (`wp-acreline-docs`, `wp-cobbleandcandle-docs`) and the project
pages on matthummel.com. `tests/test_update_activity.py` fails if the private theme repos are
linked from that table again.

## Repository documentation standards (every matthummel-pa repo)

- **Short description:** one crisp sentence that says what it is and who it is for.
- **Topics:** use `wordpress`, `roots-sage`, `php` where they apply, plus the
  product kind (`wordpress-theme`, `wordpress-plugin`, `gutenberg`, `tailwindcss`).
- **README:** setup instructions, stack components, usage, and a visual or architectural
  overview (screenshot, diagram, or a short structure tree).
- **Commits:** conventional prefixes (`feat`, `fix`, `docs`, `chore`); the body says *why*.
- **.gitignore:** never commit `.env*`, `wp-config.php`, database dumps, `vendor/`,
  `node_modules/`, build output, or tokens. Secrets live in CI secrets or wp-config constants.

## Editing the README

- Keep section order: intro → what I build → stack → top 5 recent updates → latest projects → journal → open source →
  Branchborne → GitHub activity → how I work → open for work → connect.
- Images in tables sit **left**, copy **right** (`<td width>` + `valign="top"`). GitHub strips
  CSS, so layout is tables and widths only.
- Links go to matthummel.com pages first, GitHub second.
