<a href="https://matthummel.com/"><img src="./assets/ui/hero.svg?v=2026-10-26" width="900" alt="Matt Hummel — WordPress developer. Fast, accessible WordPress sites, themes, and plugins on the Roots stack (Bedrock, Sage 11, Trellis). Gettysburg, PA, remote anywhere." /></a>

<a href="https://matthummel.com/hire/"><img src="./assets/ui/btn-hire.svg?v=2026-10-26b" height="38" alt="Hire me" /></a>&nbsp;
<a href="https://matthummel.com/contact/"><img src="./assets/ui/btn-note.svg?v=2026-10-26b" height="38" alt="Write a note" /></a>&nbsp;
<a href="https://matthummel.com/projects/"><img src="./assets/ui/btn-projects.svg?v=2026-10-26b" height="38" alt="Projects" /></a>&nbsp;
<a href="https://matthummel.com/code/"><img src="./assets/ui/btn-code.svg?v=2026-10-26b" height="38" alt="Code and repos" /></a>&nbsp;
<a href="https://www.linkedin.com/in/matt-hummel-pa"><img src="./assets/ui/btn-linkedin.svg?v=2026-10-26b" height="38" alt="LinkedIn" /></a>

<sub><a href="#build">What I build</a> · <a href="#stack">Stack</a> · <a href="#projects">Latest projects</a> · <a href="#writing">Journal</a> · <a href="#oss">Themes</a> · <a href="#activity">Activity</a> · <a href="#devs">How I work</a> · <a href="#hire">Hire</a> · <a href="#connect">Connect</a> &nbsp;·&nbsp; <img src="https://visitor-badge.laobi.icu/badge?page_id=matthummel-pa.matthummel-pa&left_text=Profile%20views&left_color=%230a1a33&right_color=%231d6fe0" alt="Profile views" align="absmiddle" /></sub>

---

<a id="build"></a>
## What I build

<table>
  <tr>
    <td width="33%" valign="top">
      <strong>Custom WordPress on the Roots stack</strong><br />
      <sub>Bedrock · Sage 11 · Trellis · Acorn · Blade · Tailwind CSS · Vite</sub><br /><br />
      Themes and platforms that shop owners edit themselves, including <a href="#oss">three product themes</a> with live demos and public source. Core Gutenberg blocks, no page builder. Composer-managed WordPress, environment config in <code>.env</code>, Docker or Trellis for local and staging.
    </td>
    <td width="33%" valign="top">
      <strong>Plugins &amp; integrations</strong><br />
      <sub>PHP 8.3 · REST · WP-CLI · WooCommerce · GitHub Actions</sub><br /><br />
      Small plugins that do one job: bookings, SEO head output, table of contents, newsletter. Standard hooks, PHPDoc, an uninstall that uninstalls. CI builds the release zip; the site pulls it.
    </td>
    <td width="33%" valign="top">
      <strong>Web apps &amp; automation</strong><br />
      <sub>n8n · REST APIs · Supabase · Netlify · GitHub Actions</sub><br /><br />
      Small web apps and automations that sit beside WordPress: n8n workflows that post, sync, and notify; REST integrations; a Supabase-backed tool when a site needs an app. One admin for the shop, not five.
    </td>
  </tr>
</table>

<a id="stack"></a>
## Stack

<p align="center">
  <a href="https://matthummel.com/code/#skills">
    <img src="./assets/skills.svg?v=2026-10-26" width="880" alt="Animated banner of the stack: Roots (WordPress, Sage, Bedrock, Trellis, Gutenberg, WooCommerce), languages and UI (PHP, JavaScript, TypeScript, HTML, CSS, Tailwind CSS, Sass, React, Next.js, Vite), tooling (Composer, Node.js, Docker, Git, GitHub Actions, VS Code, Laravel), automation and apps (n8n, Supabase, Netlify)" />
  </a>
</p>

| Core | Why it is in the kit |
| --- | --- |
| **PHP 8.3** | Themes, plugins, and the APIs around them. Typed, Pint-formatted, WordPress coding standards. |
| **JavaScript / TypeScript** | Small, server-first UI behavior; React where an app really needs it. |
| **Tailwind CSS v4** | Design tokens in CSS, utilities in Blade, no bloat shipped. |
| **Docker** | Reproducible local WordPress and CI; the same containers for every project. |
| **Composer** | Bedrock-style WordPress: core, plugins, and the theme are dependencies, not uploads. |
| **n8n · Supabase · Netlify** | Automations and small apps around the site: workflows that post and sync, a database and auth when a site needs an app, static hosting for demos. |

<sub>Groups mirror <a href="https://matthummel.com/code/">matthummel.com/code</a>. The banner is an SVG this repo rebuilds on a schedule — glyphs from simple-icons, animation off when your OS asks for reduced motion.</sub>

---

<a id="projects"></a>
## Latest projects

The four newest on [matthummel.com/projects](https://matthummel.com/projects/), refreshed by this repo's Actions. Sample work I built in public — not client sites. Each one has a live demo and a repo.

<!--START_SECTION:projects-->
<table>
  <tr>
    <td width="300" valign="top"><a href="https://matthummel.com/projects/cobbleandcandle/"><img src="https://matthummel.com/wp-content/themes/matthummel/resources/images/products/cobbleandcandle/new/01-home-lampwright.webp" alt="Cobble &amp; Candle screenshot" width="280" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/projects/cobbleandcandle/">Cobble &amp; Candle</a></strong><br />
      WordPress block theme for restaurants, taverns, and inns: live hours, diet-filtered menus, table and room bookings with Airbnb sync, and a setup wizard.<br />
      <a href="https://matthummel.com/projects/cobbleandcandle/">Project page</a> · <a href="https://cobbleandcandle.matthummel.com/">Live demo</a> · <a href="https://github.com/matthummel-pa/wp-cobbleandcandle">GitHub</a>
    </td>
  </tr>
  <tr>
    <td width="300" valign="top"><a href="https://matthummel.com/projects/tocguide/"><img src="https://matthummel.com/wp-content/themes/matthummel/resources/images/products/tocguide/featured.webp" alt="TOCguide block: outline from post headings" width="280" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/projects/tocguide/">TOCguide</a></strong><br />
      <sub>WordPress plugin · The table of contents that reads with your… · v1.6.15</sub><br />
      TOCguide is a WordPress plugin that builds a table of contents from the headings in a post. The outline is in the first HTML. An optional Reading Guide adds section previews, read time, and study tools. No accounts, no…<br />
      <sub>Free download &nbsp;·&nbsp; 1.6.15 Current release &nbsp;·&nbsp; Server rendered</sub><br />
      <a href="https://matthummel.com/projects/tocguide/">Project page</a> · <a href="https://matthummel-pa.github.io/tocguide/">Live demo</a> · <a href="https://github.com/matthummel-pa/tocguide">GitHub</a>
    </td>
  </tr>
  <tr>
    <td width="300" valign="top"><a href="https://matthummel.com/projects/walkridge/"><img src="https://matthummel.com/wp-content/themes/matthummel/resources/images/products/walkridge/01-homepage.webp" alt="WalkRidge homepage: compass mark hero, featured tour cards, and guide bios" width="280" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/projects/walkridge/">WalkRidge</a></strong><br />
      <sub>WordPress theme · Tours · guides · WooCommerce · v1.7.2</sub><br />
      WalkRidge is a WordPress theme for licensed-guide tour shops. Visitors browse tours, meet guides, and book online. Operators change brand, phone, and hours in Theme Settings. No code.<br />
      <sub>10 Gutenberg blocks &nbsp;·&nbsp; WooCommerce tour shop &nbsp;·&nbsp; GPL theme pack</sub><br />
      <a href="https://matthummel.com/projects/walkridge/">Project page</a> · <a href="https://walkridge.matthummel.com/">Live demo</a> · <a href="https://github.com/matthummel-pa/wp-walkridge">GitHub</a>
    </td>
  </tr>
  <tr>
    <td width="300" valign="top"><a href="https://matthummel.com/projects/acreline/"><img src="https://matthummel.com/wp-content/themes/matthummel/resources/images/products/acreline/02-listings.webp" alt="Listings grid with acreage and price filters" width="280" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/projects/acreline/">Acreline</a></strong><br />
      <sub>WordPress theme · Homes · neighborhoods · local agents · v1.5.9</sub><br />
      Acreline is a WordPress theme for solo agents and small teams. Featured homes, agent bios, and showing requests sit on Gutenberg marketing pages. I built it so an office can set it up in WordPress without a page builder.<br />
      <sub>21 Gutenberg blocks &nbsp;·&nbsp; 5 setup wizard steps &nbsp;·&nbsp; 8 color styles</sub><br />
      <a href="https://matthummel.com/projects/acreline/">Project page</a> · <a href="https://acreline.matthummel.com/">Live demo</a> · <a href="https://github.com/matthummel-pa/wp-acreline">GitHub</a>
    </td>
  </tr>
</table>
<!--END_SECTION:projects-->

<p align="center"><sub><a href="https://matthummel.com/projects/">All projects</a> · <a href="https://matthummel.com/hire/">Hire me to adapt one</a></sub></p>

<a id="writing"></a>
## Latest from the journal

Five newest posts from [matthummel.com/blog](https://matthummel.com/blog/) — WordPress, the Roots stack, web development, and how I actually work.

<!--START_SECTION:posts-->
<table>
  <tr>
    <td width="240" valign="top"><a href="https://matthummel.com/wordpress-abilities-api-7-2/"><img src="https://matthummel.com/wp-content/uploads/2026/12/WordPress-Abilities-API-7.2-featured-image-768x439.png" alt="Code window showing the required_capabilities argument in a WordPress Abilities API registration, with a Permission checked badge on a navy background" width="220" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/wordpress-abilities-api-7-2/">WordPress Abilities API: What Changed in 7.2</a></strong><br />
      <sub>Dec 14, 2026</sub><br />
      What changed in the WordPress Abilities API in 7.2, and what to fix before you update: required_capabilities, stricter input, and three new core abilities.<br />
      <a href="https://matthummel.com/wordpress-abilities-api-7-2/">Read the post →</a>
    </td>
  </tr>
  <tr>
    <td width="240" valign="top"><a href="https://matthummel.com/claude-vs-gemini-wordpress-ai/"><img src="https://matthummel.com/wp-content/uploads/2026/12/claude-vs-gemini-wordpress-ai-featured-768x403.webp" alt="Claude vs Gemini for WordPress AI. Small jobs: Haiku 5.5 or 3.5 Flash-Lite. Mid jobs: Sonnet 5.5 or 4 Hydrogen. Editorial Updates: Opus 5.5 or 4 Neon. Images and speech: Google only." width="220" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/claude-vs-gemini-wordpress-ai/">Claude vs Gemini for WordPress AI: Best Model per Setting</a></strong><br />
      <sub>Dec 13, 2026</sub><br />
      Claude vs Gemini for each WordPress AI setting: my picks, current prices, a comparison chart and a five-step test you can run on your own site.<br />
      <a href="https://matthummel.com/claude-vs-gemini-wordpress-ai/">Read the post →</a>
    </td>
  </tr>
  <tr>
    <td width="240" valign="top"><a href="https://matthummel.com/wordpress-7-2-vince-whats-new/"><img src="https://matthummel.com/wp-content/uploads/2026/12/wordpress-7-2-vince-whats-new-featured-1-768x403.webp" alt="WordPress 7.2 Vince new features: the Ipsum theme, Notes reactions, new admin icons, and more design tools" width="220" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/wordpress-7-2-vince-whats-new/">WordPress 7.2 Vince: What’s New, With Screenshots</a></strong><br />
      <sub>Dec 13, 2026</sub><br />
      WordPress 7.2 Vince brings the Ipsum theme, Notes reactions, new admin icons, and more design tools. See each change with screenshots and docs.<br />
      <a href="https://matthummel.com/wordpress-7-2-vince-whats-new/">Read the post →</a>
    </td>
  </tr>
  <tr>
    <td width="240" valign="top"><a href="https://matthummel.com/wordpress-secrets-api/"><img src="https://matthummel.com/wp-content/uploads/2026/12/wordpress-secrets-api-featured-1-768x403.webp" alt="The WordPress Secrets API was cut from 7.2. Keep API keys in wp-config.php, give each key least access, and do not build on wp_set_secret() yet" width="220" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/wordpress-secrets-api/">WordPress Secrets API: Cut From 7.2, What to Do Now</a></strong><br />
      <sub>Dec 12, 2026</sub><br />
      The WordPress Secrets API didn’t ship in 7.2. Here’s what was planned, and how I’d protect your API keys until it arrives.<br />
      <a href="https://matthummel.com/wordpress-secrets-api/">Read the post →</a>
    </td>
  </tr>
  <tr>
    <td width="240" valign="top"><a href="https://matthummel.com/should-you-update-to-wordpress-7-2/"><img src="https://matthummel.com/wp-content/uploads/2026/12/should-you-update-to-wordpress-7-2-featured-1-768x403.webp" alt="Should you update to WordPress 7.2 today? Yes after a backup on a simple site, test first for bookings or a store, and fix your backup first if you have none" width="220" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/should-you-update-to-wordpress-7-2/">WordPress 7.2 Is Out: Should You Update Today?</a></strong><br />
      <sub>Dec 10, 2026</sub><br />
      Should you update to WordPress 7.2 today? Yes, if you have a fresh backup and a simple site. Here’s when to wait and how to update safely.<br />
      <a href="https://matthummel.com/should-you-update-to-wordpress-7-2/">Read the post →</a>
    </td>
  </tr>
</table>
<!--END_SECTION:posts-->

<p align="center"><sub><a href="https://matthummel.com/blog/">All posts</a> · <a href="https://matthummel.com/feed/">RSS</a> · <a href="https://dev.to/matthummeldev">DEV.to</a></sub></p>

---

<a id="oss"></a>
## Themes and open source

I build WordPress themes as products, not one-off client sites. Each product theme has a live demo you can click through, owner docs, and the full source here, so you can judge the code before you buy, fork, or hire me to adapt it. They are all GPLv2 or later. Shop: [matthummel.com/shop](https://matthummel.com/shop/).

### WordPress themes

| Theme | Who it is for | Try it |
| --- | --- | --- |
| **[Cobble & Candle](https://matthummel.com/wordpress/restaurants/cobble-candle/)**<br /><sub>Sage 11 · Gutenberg · Site Editor · Tailwind v4 · Vite</sub> | Restaurants, taverns, and inns. Live "open now" hours per location, diet-filtered menus, table and room bookings with iCal sync, events and galleries, all edited in the Site Editor. No page builder, no ACF. | [Demo](https://cobbleandcandle.matthummel.com/) · [Docs](https://github.com/matthummel-pa/wp-cobbleandcandle-docs) · [Source](https://github.com/matthummel-pa/wp-cobbleandcandle) |
| **[Acreline](https://matthummel.com/product/acreline/)**<br /><sub>Sage 11 · Gutenberg · Customizer · Tailwind v4</sub> | Real estate agents and small teams. Searchable listings, agent profiles, showing requests, and neighborhood guides, with a setup wizard and eight color styles. | [Demo](https://acreline.matthummel.com/) · [Docs](https://github.com/matthummel-pa/wp-acreline-docs) · [Source](https://github.com/matthummel-pa/wp-acreline) |
| **[Walkridge](https://github.com/matthummel-pa/wp-walkridge)**<br /><sub>Sage 11 · WooCommerce · Gutenberg · PHP 8.3</sub> | Tour operators and licensed guides. Walking, bus, hike, and evening tours sold as WooCommerce products, with guide rosters, area pages, refund windows, and FAQs built from blocks. | [Demo](https://walkridge.matthummel.com/) · [Support](https://github.com/matthummel-pa/wp-walkridge/blob/main/SUPPORT.md) · [Source](https://github.com/matthummel-pa/wp-walkridge) |
| **[matthummel-theme](https://github.com/matthummel-pa/matthummel-theme)**<br /><sub>Sage 11 · Blade · Tailwind v4 · Vite</sub> | The theme behind matthummel.com, including the live GitHub board and the social-share editor box. Not for sale; it is my own site. | [Live site](https://matthummel.com/) · [Source](https://github.com/matthummel-pa/matthummel-theme) |

<sub>Want one of these with your brand, your menus, your listings, or your tours loaded? <a href="https://matthummel.com/hire/">Hire me to adapt it</a>.</sub>

### WordPress plugins

| Plugin | What it is | Stack |
| --- | --- | --- |
| [TOCguide](https://github.com/matthummel-pa/tocguide) | Free table of contents block, server-rendered, with an optional Reading Guide. Nothing phones home. GPLv2+. [Demo](https://matthummel-pa.github.io/tocguide/) | PHP · Gutenberg |
| [repofolio](https://github.com/matthummel-pa/repofolio) | Turn GitHub repos and site projects into a living portfolio for WordPress. | PHP · GitHub API · Gutenberg |

<sub>Every repo follows the same rules: a one-sentence description, topics like <code>wordpress</code> · <code>roots-sage</code> · <code>php</code> · <code>gutenberg</code>, a README with setup, stack, usage, and a visual overview, conventional commits that say <em>why</em>, and a <code>.gitignore</code> that keeps <code>.env</code>, <code>wp-config.php</code>, dumps, and build output out.</sub>

---

<a id="activity"></a>
## Public GitHub activity

Same idea as the live board on [matthummel.com/code](https://matthummel.com/code/): a custom 90-day heat map (newest week first, navy cells) plus the latest public pushes. Refreshed hourly from this repo's Actions — not a third-party stats card.

<!--START_SECTION:heatmap-->
<p align="center">
  <a href="https://matthummel.com/code/#gh-contributions">
    <img src="./assets/activity-heatmap.svg" width="680" alt="1460 public contributions in the last 90 days" />
  </a>
</p>

<sub>Custom calendar (not the GitHub default card). Newest week on the left, navy scale from [matthummel.com/code](https://matthummel.com/code/). 1,460 contributions in 90 days · 2,489 in the last year.</sub>
<!--END_SECTION:heatmap-->

### Feed

<!--START_SECTION:activity-->
| | Shipped | Repo | When |
| --- | --- | --- | --- |
| | 🔀 [Opened PR #574](https://github.com/matthummel-pa/matthummel-theme/pull/574) — fix: social box buttons, and add Bluesky post options (3.81.0) | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | just now |
| | ✅ [Merged PR #573](https://github.com/matthummel-pa/matthummel-theme/pull/573) — feat(social): save drafts as you write and regenerate Bluesky t… | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 48m |
| | ✅ [Merged PR #572](https://github.com/matthummel-pa/matthummel-theme/pull/572) — fix(ai): give Claude enough room to finish long assistant repli… | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 1h |
| | ✅ [Merged PR #571](https://github.com/matthummel-pa/matthummel-theme/pull/571) — fix(ai): use the connector Anthropic key before the theme field… | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 1h |
| | ✅ [Merged PR #570](https://github.com/matthummel-pa/matthummel-theme/pull/570) — feat(social): pick several readers and open drafts with who it … | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 1h |
| | ✅ [Merged PR #569](https://github.com/matthummel-pa/matthummel-theme/pull/569) — feat(editor): content assistant on the post editor (3.78.0) | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 2h |
| | 🚀 [Commit](https://github.com/matthummel-pa/matthummel-theme/commit/63e9e80f01a16307c4745ed4ea877a9e97646f39) — feat(social): save drafts as you write and regenerate Bluesky t… | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 48m |
| | 🚀 [Commit](https://github.com/matthummel-pa/matthummel-theme/commit/821afd0a69e1e6eb8005775f187fea9f0f293052) — fix(ai): give Claude enough room to finish long assistant repli… | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 1h |
| | 🚀 [Commit](https://github.com/matthummel-pa/matthummel-theme/commit/ba8b89efdb5f8d7e85937e8a6b95fa45a17ff790) — fix(ai): use the connector Anthropic key before the theme field… | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 1h |
| | 🚀 [Commit](https://github.com/matthummel-pa/matthummel-theme/commit/e962d33d55b6fdfdfaf0e2994ec61d5f6087308e) — feat(social): pick several readers and open drafts with who it … | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 1h |
| | 🚀 [Commit](https://github.com/matthummel-pa/matthummel-theme/commit/1075b4d1b93b00daa031614f6b0d536e05b8e78c) — feat(social): filters, preview and revisions for post drafts (3… | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 2h |
<!--END_SECTION:activity-->

### Recently pushed

<!--START_SECTION:pushed-->
| Repo | Stack | Last push |
| --- | --- | --- |
| **[matthummel-theme](https://github.com/matthummel-pa/matthummel-theme)** — Sage 11 WordPress theme for matthummel.com — Blade, Tailwind v4, Vite. Portfolio and se… | PHP · ★2 | 2m |
| **[wp-cobbleandcandle](https://github.com/matthummel-pa/wp-cobbleandcandle)** — Cobble & Candle is a WordPress block theme for restaurants, taverns, and inns: live "op… | PHP · ★0 | 25h |
| **[ai-dev-standards-playbook](https://github.com/matthummel-pa/ai-dev-standards-playbook)** — Rules, skills, slash commands and a deploy kit that teach Claude Code how to build Word… | Shell · ★0 | 1d |
| **[wp-acreline](https://github.com/matthummel-pa/wp-acreline)** — Acreline is a WordPress theme for real estate agents and small teams: searchable listin… | PHP · ★0 | 7d |
<!--END_SECTION:pushed-->

<p align="center"><sub>Full calendar, badges, and repo cards: <a href="https://matthummel.com/code/">matthummel.com/code</a></sub></p>

---

<a id="devs"></a>
## How I work

Seventeen years of in-house web work (higher-ed marketing sites, then internal web apps and workflow tools for large teams). Now WordPress full-time. Public GitHub is the trail I started in 2025 — most earlier production code still lives behind employer walls.

| | The useful version |
| --- | --- |
| **Day job shape** | I write PHP, Blade, and just enough JS/TS. I am not a designer — I will refer one. |
| **Happy path** | Bedrock + Sage 11 + Trellis, Acorn, Blade, Tailwind v4, Vite, PHP 8.3, WordPress 6.6+, Core Gutenberg (no page builder). |
| **Plugins** | One job each. PHPDoc, standard hooks, uninstall that actually uninstalls. |
| **Automation** | n8n for the glue: publish, sync, notify. Every workflow has an error branch and a log the client can read. |
| **AI** | Claude Code scaffolds. I still read, click, and test every line that ships. |
| **PRs I like** | Small, named after the change, conventional commits (`feat`, `fix`, `docs`). Tell me how you tried it. |
| **PRs I bounce** | Drive-by refactors, page-builder add-ons, and "while I was here" diffs. |
| **Handoff** | Domain, hosting, repo, and database in the client's name. Short admin notes in plain English. |
| **Agency mode** | Silent sub is fine. You keep the client. I stay off their Slack unless you ask. |
| **Hours** | America/New_York. Async first. Overlap afternoons ET for pairing. |
| **A11y** | Keyboard paths, contrast, semantic HTML. If a shop owner cannot tab it, it is not done. |

<details>
  <summary><strong>How to drop me into a repo</strong></summary>

```text
1. Node + Composer + a local WordPress (Docker, Trellis, Studio, or wp-env). PHP 8.3.
2. Theme: composer install && npm install && npm run build
3. Do not install Elementor / ACF "because the last theme had it".
4. Open a draft PR early. I review staged URLs, not zip files in Drive.
5. If it is agency overflow: send brand, IA, and who owns hosting first.
```

</details>

<details>
  <summary><strong>package.json vibes</strong></summary>

```json
{
  "name": "matt-hummel",
  "version": "17.0.0",
  "private": false,
  "description": "WordPress developer · Roots stack · themes, plugins, and web apps · open for work",
  "homepage": "https://matthummel.com",
  "main": "WordPress + Roots (Bedrock · Sage 11 · Trellis)",
  "scripts": {
    "dev": "code . && coffee --watch",
    "build": "ship accessible WordPress platforms",
    "test": "a11y + Core Web Vitals + 'can the shop edit it?'",
    "deploy": "you own the keys"
  },
  "dependencies": {
    "wordpress": "specialty",
    "roots/bedrock": "*",
    "roots/sage": "^11",
    "roots/trellis": "*",
    "php": "8.3",
    "tailwindcss": "^4",
    "docker": "*",
    "n8n": "glue",
    "curiosity": "*",
    "patience": "^∞"
  },
  "devDependencies": {
    "claude": "coworker",
    "claude-code": "pair-programmer",
    "bad-pun-generator": "optional"
  },
  "engines": {
    "node": ">=human",
    "coffee": "required",
    "timezone": "America/New_York"
  },
  "keywords": ["wordpress", "roots-sage", "php", "gutenberg", "gettysburg", "a11y", "open-for-work"],
  "license": "MIT-and-kindness"
}
```

</details>

<a id="hire"></a>
## Open for work

**Freelance · contract · full-time · agency overflow.** Custom WordPress on the Roots stack, plugins and integrations, and the web apps and automations around them. Based in Gettysburg, PA. Remote anywhere. I usually reply within one business day (ET).

**[Hire me](https://matthummel.com/hire/)** · **[Write a note](https://matthummel.com/contact/)** · **[LinkedIn](https://www.linkedin.com/in/matt-hummel-pa)**

<a id="stats"></a>
## GitHub stats

<p align="center">
  <img src="https://streak-stats.demolab.com?user=matthummel-pa&theme=default&hide_border=true&ring=2C5A95&fire=2C5A95&currStreakLabel=2C5A95&sideLabels=334155&dates=64748b" alt="GitHub streak" />
</p>

<table align="center">
  <tr>
    <td valign="top" width="50%">
      <img src="https://github-readme-stats.shion.dev/api?username=matthummel-pa&show_icons=true&hide_border=true&title_color=2C5A95&icon_color=2C5A95&text_color=334155&include_all_commits=true" alt="Matt Hummel's GitHub stats" />
    </td>
    <td valign="top" width="50%">
      <img src="https://github-readme-stats.shion.dev/api/top-langs/?username=matthummel-pa&layout=compact&hide_border=true&title_color=2C5A95&text_color=334155&langs_count=8" alt="Top languages" />
    </td>
  </tr>
</table>

<a id="connect"></a>
## Connect

- 🌐 **Website:** [matthummel.com](https://matthummel.com)
- 🧪 **Live demos:** [cobbleandcandle.matthummel.com](https://cobbleandcandle.matthummel.com/) · [acreline.matthummel.com](https://acreline.matthummel.com/) · [walkridge.matthummel.com](https://walkridge.matthummel.com/)
- 📬 **Hire / contact:** [matthummel.com/hire](https://matthummel.com/hire/) · [matthummel.com/contact](https://matthummel.com/contact/)
- 🧩 **Projects + code:** [matthummel.com/projects](https://matthummel.com/projects/) · [matthummel.com/code](https://matthummel.com/code/)
- 💼 **LinkedIn:** [linkedin.com/in/matt-hummel-pa](https://www.linkedin.com/in/matt-hummel-pa)
- ✍️ **Dev.to:** [dev.to/matthummeldev](https://dev.to/matthummeldev)
- 🦋 **Bluesky:** [@matthummel](https://bsky.app/profile/matthummel.bsky.social)
- 👽 **Reddit:** [u/matt-hummel](https://www.reddit.com/user/matt-hummel)
- 📡 **RSS:** [matthummel.com/feed](https://matthummel.com/feed/)

<sub>WordPress developer · Roots stack · themes, plugins, and web apps — open for work. PRs welcome; puns tolerated.</sub>
