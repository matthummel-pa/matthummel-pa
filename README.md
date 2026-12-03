<a href="https://matthummel.com/"><img src="./assets/ui/hero.svg?v=2026-10-26" width="900" alt="Matt Hummel — WordPress developer. Fast, accessible WordPress sites, themes, and plugins on the Roots stack (Bedrock, Sage 11, Trellis). Gettysburg, PA, remote anywhere." /></a>

<a href="https://matthummel.com/hire/"><img src="./assets/ui/btn-hire.svg?v=2026-10-26b" height="38" alt="Hire me" /></a>&nbsp;
<a href="https://matthummel.com/contact/"><img src="./assets/ui/btn-note.svg?v=2026-10-26b" height="38" alt="Write a note" /></a>&nbsp;
<a href="https://matthummel.com/projects/"><img src="./assets/ui/btn-projects.svg?v=2026-10-26b" height="38" alt="Projects" /></a>&nbsp;
<a href="https://matthummel.com/code/"><img src="./assets/ui/btn-code.svg?v=2026-10-26b" height="38" alt="Code and repos" /></a>&nbsp;
<a href="https://www.linkedin.com/in/matt-hummel-pa"><img src="./assets/ui/btn-linkedin.svg?v=2026-10-26b" height="38" alt="LinkedIn" /></a>

<sub><a href="#build">What I build</a> · <a href="#stack">Stack</a> · <a href="#updates">Recent updates</a> · <a href="#projects">Latest projects</a> · <a href="#writing">Journal</a> · <a href="#oss">Open source</a> · <a href="#play">Branchborne</a> · <a href="#activity">Activity</a> · <a href="#devs">How I work</a> · <a href="#hire">Hire</a> · <a href="#connect">Connect</a> &nbsp;·&nbsp; <img src="https://visitor-badge.laobi.icu/badge?page_id=matthummel-pa.matthummel-pa&left_text=Profile%20views&left_color=%230a1a33&right_color=%231d6fe0" alt="Profile views" align="absmiddle" /></sub>

---

<a id="build"></a>
## What I build

<table>
  <tr>
    <td width="33%" valign="top">
      <strong>Custom WordPress on the Roots stack</strong><br />
      <sub>Bedrock · Sage 11 · Trellis · Acorn · Blade · Tailwind CSS · Vite</sub><br /><br />
      Themes and platforms that shop owners edit themselves. Core Gutenberg blocks, no page builder. Composer-managed WordPress, environment config in <code>.env</code>, Docker or Trellis for local and staging.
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

<a id="updates"></a>
## Top 5 recent updates

What changed most recently across my public work: one row per repo, plus the newest journal post, so one busy repo cannot fill the list. Each row leads with the latest feature or fix. Refreshed hourly by this repo's Actions.

<!--START_SECTION:updates-->
| Update | Where | When |
| --- | --- | --- |
| ✍️ **[Can ChatGPT Find Your Business? A 20-Minute AI Search Check](https://matthummel.com/can-chatgpt-find-my-business/)** | [Journal](https://matthummel.com/blog/) | 9m |
| ✅ **[Brand-colour code blocks, inline code and Markdown snippets](https://github.com/matthummel-pa/matthummel-theme/pull/538)** <sub>+30 more in 45 days</sub> | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 25m |
| ✅ **[Mockup pages, imagery, funnel tracking and AI abilities](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw/pull/2)** <sub>+4 more in 45 days</sub> | [`wp-bradleygoldsmithlaw`](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw) | 33h |
| ✅ **[Remove Cursor support, back to Claude Code only](https://github.com/matthummel-pa/ai-dev-standards-playbook/pull/15)** <sub>+7 more in 45 days</sub> | [`ai-dev-standards-playbook`](https://github.com/matthummel-pa/ai-dev-standards-playbook) | 10d |
| 🚀 **[Add the third part of the ticket screen.](https://github.com/matthummel-pa/wp-theme-desk/commit/effd6beba4b47798ec89cf9feaa049de11758777)** <sub>+4 more in 45 days</sub> | [`wp-theme-desk`](https://github.com/matthummel-pa/wp-theme-desk) | 2w |
<!--END_SECTION:updates-->

<p align="center"><sub>Every commit and pull request: <a href="#activity">activity feed</a> · <a href="https://matthummel.com/code/">matthummel.com/code</a></sub></p>

<a id="projects"></a>
## Latest projects

The four newest on [matthummel.com/projects](https://matthummel.com/projects/), refreshed by this repo's Actions. Sample work I built in public — not client sites. Each one has a live demo; the open ones link a repo.

<!--START_SECTION:projects-->
<table>
  <tr>
    <td width="300" valign="top"><a href="https://matthummel.com/projects/cobbleandcandle/"><img src="https://matthummel.com/wp-content/themes/matthummel/resources/images/products/cobbleandcandle/new/01-home-lampwright.webp" alt="Home page with a candlelit tavern hero, headline and tonight’s hours" width="280" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/projects/cobbleandcandle/">Cobble &amp; Candle</a></strong><br />
      <sub>WordPress theme · Restaurant · tavern · inn · v1.6.0</sub><br />
      Cobble &amp; Candle is a WordPress block theme for restaurants, taverns, and inns. Guests see live “open now” hours, menus they can filter by diet, and book a table or a room. It is also built for AI search: it publishes…<br />
      <sub>33 custom blocks &nbsp;·&nbsp; 4 style directions &nbsp;·&nbsp; WCAG 2.2 AA tested</sub><br />
      <a href="https://matthummel.com/projects/cobbleandcandle/">Project page</a> · <a href="https://cobbleandcandle.matthummel.com/">Live demo</a>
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
    <td width="240" valign="top"><a href="https://matthummel.com/website-handoff-checklist/"><img src="https://matthummel.com/wp-content/uploads/2026/11/Website-handoff-checklist-768x403.webp" alt="Website handoff checklist, 12 checks before launch, with access, everyday edits, and backups checked off." width="220" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/website-handoff-checklist/">Website Handoff Checklist: 12 Checks Before Launch</a></strong><br />
      <sub>Nov 24, 2026</sub><br />
      Before your website goes live, check that you can sign in, make a routine edit, and recover from a problem. Use these 12 checks during your handoff call.<br />
      <a href="https://matthummel.com/website-handoff-checklist/">Read the post →</a>
    </td>
  </tr>
  <tr>
    <td width="240" valign="top"><a href="https://matthummel.com/how-to-review-ai-generated-wordpress-code-before-it-goes-live/"><img src="https://matthummel.com/wp-content/uploads/2026/11/Review-AI-generated-WordPress-code-768x403.webp" alt="Review AI-generated WordPress code, 6 checks before it goes live, with permissions, data handling, and staging tests checked off." width="220" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/how-to-review-ai-generated-wordpress-code-before-it-goes-live/">How to Review AI-Generated WordPress Code Before It Goes Live</a></strong><br />
      <sub>Nov 21, 2026</sub><br />
      Review AI-generated WordPress code with practical checks for permissions, data handling, accessibility and staging tests.<br />
      <a href="https://matthummel.com/how-to-review-ai-generated-wordpress-code-before-it-goes-live/">Read the post →</a>
    </td>
  </tr>
  <tr>
    <td width="240" valign="top"><a href="https://matthummel.com/wordpress-block-themes-vs-page-builders-which-fits-your-business/"><img src="https://matthummel.com/wp-content/uploads/2026/11/block-themes-vs-page-builders-editorial-illustration-showing-768x512.jpg" alt="Block Themes vs. Page Builders. Editorial illustration showing two distinct editor panels, native content blocks and visual layout controls." width="220" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/wordpress-block-themes-vs-page-builders-which-fits-your-business/">WordPress Block Themes vs. Page Builders: Which Fits Your Business?</a></strong><br />
      <sub>Nov 20, 2026</sub><br />
      Compare WordPress block themes and page builders, then test the edits your team will make after launch.<br />
      <a href="https://matthummel.com/wordpress-block-themes-vs-page-builders-which-fits-your-business/">Read the post →</a>
    </td>
  </tr>
  <tr>
    <td width="240" valign="top"><a href="https://matthummel.com/why-is-my-wordpress-site-slow-seven-problems-to-check-first/"><img src="https://matthummel.com/wp-content/uploads/2026/11/wordpress-speed-checks-153c7e29-768x403.png" alt="Find the slowdown. Seven checks for a slow WordPress site." width="220" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/why-is-my-wordpress-site-slow-seven-problems-to-check-first/">Why Is My WordPress Site Slow? Seven Problems to Check First</a></strong><br />
      <sub>Nov 19, 2026</sub><br />
      Find what’s slowing down your WordPress site with seven checks and a repeatable mobile test.<br />
      <a href="https://matthummel.com/why-is-my-wordpress-site-slow-seven-problems-to-check-first/">Read the post →</a>
    </td>
  </tr>
  <tr>
    <td width="240" valign="top"><a href="https://matthummel.com/restaurant-website-seo-10-fixes-to-make-before-buying-ads/"><img src="https://matthummel.com/wp-content/uploads/2026/11/illustration-of-a-restaurant-website-showing-a-readable-menu-768x512.jpg" alt="Illustration of a restaurant website showing a readable menu, opening hours and reservation button beside the words Restaurant Website SEO" width="220" /></a></td>
    <td valign="top">
      <strong><a href="https://matthummel.com/restaurant-website-seo-10-fixes-to-make-before-buying-ads/">Restaurant Website SEO: 10 Fixes to Make Before Buying Ads</a></strong><br />
      <sub>Nov 17, 2026</sub><br />
      Before paying for restaurant ads, fix these ten website SEO basics: menus, locations, mobile usability, structured data and booking links.<br />
      <a href="https://matthummel.com/restaurant-website-seo-10-fixes-to-make-before-buying-ads/">Read the post →</a>
    </td>
  </tr>
</table>
<!--END_SECTION:posts-->

<p align="center"><sub><a href="https://matthummel.com/blog/">All posts</a> · <a href="https://matthummel.com/feed/">RSS</a> · <a href="https://dev.to/matthummeldev">DEV.to</a></sub></p>

---

<a id="oss"></a>
## Open source

| Repo | What it is | Stack |
| --- | --- | --- |
| [wp-cobbleandcandle-docs](https://github.com/matthummel-pa/wp-cobbleandcandle-docs) | Owner guides for [Cobble &amp; Candle](https://matthummel.com/projects/cobbleandcandle/), the block theme for restaurants, taverns, and inns: setup wizard, Theme Settings field by field, blocks, fonts, webhooks. The theme source is not in a public repo. | Markdown · screenshots |
| [wp-acreline-docs](https://github.com/matthummel-pa/wp-acreline-docs) | Documentation and support guides for [Acreline](https://matthummel.com/projects/acreline/), the real estate theme. The theme source is not in a public repo. | Markdown |
| [wp-walkridge](https://github.com/matthummel-pa/wp-walkridge) | Tour-shop theme: tours, guides, and checkout through WooCommerce. | Sage 11 · WooCommerce · Gutenberg |
| [tocguide](https://github.com/matthummel-pa/tocguide) | Server-rendered Table of Contents block with an optional Reading Guide. Free, GPLv2+. | PHP · Gutenberg |
| [repofolio](https://github.com/matthummel-pa/repofolio) | Turn GitHub repos and site projects into a living portfolio for WordPress. | PHP · GitHub API · Gutenberg |
| [matthummel-theme](https://github.com/matthummel-pa/matthummel-theme) | The theme behind matthummel.com, including the live GitHub board and the social-share editor box. | Sage 11 · Blade · Tailwind v4 · Vite |
| [ai-dev-standards-playbook](https://github.com/matthummel-pa/ai-dev-standards-playbook) | Rules, skills, slash commands, and a deploy kit that teach Claude Code how I build WordPress (Sage, Bedrock, Tailwind v4) and front-end projects. | Shell · Markdown · Claude Code |
| [wp-theme-desk](https://github.com/matthummel-pa/wp-theme-desk) | Support desk for WordPress themes: tickets, a saved reference, a changelog, and a support note. Update once, sync into every theme. | PHP · CSS |
| [branchborne-gem-quest-game](https://github.com/matthummel-pa/branchborne-gem-quest-game) | Match-3 with a web-dev twist (below). | Vanilla JS canvas · Supabase · Netlify |

<sub>Every repo follows the same rules: a one-sentence description, topics like <code>wordpress</code> · <code>roots-sage</code> · <code>php</code> · <code>gutenberg</code>, a README with setup, stack, usage, and a visual overview, conventional commits that say <em>why</em>, and a <code>.gitignore</code> that keeps <code>.env</code>, <code>wp-config.php</code>, dumps, and build output out.</sub>

<a id="play"></a>
## Branchborne Gem Quest

Bejeweled-style match-3 with a web-dev twist — tech gems, pathway heroes (Frontend Mage, Backend Sentinel, WordPress Artisan, Full-Stack Ranger), live side quests, and a trophy case. Open source and looking for collaborators.

<table>
  <tr>
    <td width="300" valign="top">
      <a href="https://gregarious-custard-70cf58.netlify.app/"><img src="./assets/branchborne-gem-quest.jpg" alt="Branchborne Gem Quest — fantasy match-3 board of glowing tech gems in an enchanted forest" width="280" /></a>
    </td>
    <td valign="top">
      Continuous cascades (HTML, CSS, JS, React, Git, Node, and more), Intern → Senior → Expert endgame, Dev tips on the quest rail, cloud saves via Supabase. Vanilla JS canvas engine plus a WordPress shortcode embed.<br /><br />
      <a href="https://gregarious-custard-70cf58.netlify.app/"><img src="https://img.shields.io/badge/▶_Play_live-0D2E57?style=for-the-badge" alt="Play Branchborne Gem Quest" /></a>
      <a href="https://github.com/matthummel-pa/branchborne-gem-quest-game"><img src="https://img.shields.io/badge/Game_repo-181717?style=for-the-badge&logo=github" alt="branchborne-gem-quest-game on GitHub" /></a><br />
      <sub><a href="https://matthummel-pa.github.io/matthummel-pa/">Pages mirror</a></sub>
    </td>
  </tr>
</table>

---

<a id="activity"></a>
## Public GitHub activity

Same idea as the live board on [matthummel.com/code](https://matthummel.com/code/): a custom 90-day heat map (newest week first, navy cells) plus the latest public pushes. Refreshed hourly from this repo's Actions — not a third-party stats card.

<!--START_SECTION:heatmap-->
<p align="center">
  <a href="https://matthummel.com/code/#gh-contributions">
    <img src="./assets/activity-heatmap.svg" width="680" alt="1285 public contributions in the last 90 days" />
  </a>
</p>

<sub>Custom calendar (not the GitHub default card). Newest week on the left, navy scale from [matthummel.com/code](https://matthummel.com/code/). 1,285 contributions in 90 days · 1,878 in the last year.</sub>
<!--END_SECTION:heatmap-->

### Feed

<!--START_SECTION:activity-->
| | Shipped | Repo | When |
| --- | --- | --- | --- |
| | ✅ [Merged PR #537](https://github.com/matthummel-pa/matthummel-theme/pull/537) — feat(blocks): live site check block (AI search + security score… | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 19m |
| | ✅ [Merged PR #536](https://github.com/matthummel-pa/matthummel-theme/pull/536) — Footer: link the AI search checklist page | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 1h |
| | ✅ [Merged PR #535](https://github.com/matthummel-pa/matthummel-theme/pull/535) — Show all project features by default | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 2h |
| | 🚀 [Commit](https://github.com/matthummel-pa/matthummel-theme/commit/6de9db9f185f141d53fabdc8f1577269ff2b0dbe) — feat(blocks): live site check block (AI search + security score… | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 19m |
| | 🔀 [Opened PR #6](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw/pull/6) — fix: deploy cleanup of theme.zip is not fatal | [`wp-bradleygoldsmithlaw`](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw) | 32h |
| | ✅ [Merged PR #5](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw/pull/5) — fix: deploy skips host key check (Hostinger has several host ke… | [`wp-bradleygoldsmithlaw`](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw) | 32h |
| | ✅ [Merged PR #4](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw/pull/4) — ci: run build and wp-review checks on pull requests | [`wp-bradleygoldsmithlaw`](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw) | 32h |
| | 🚀 [Commit](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw/commit/c79d1d51843f2593a56fc91b43c92a8b165afd45) — fix: deploy does not check the host key while the server addres… | [`wp-bradleygoldsmithlaw`](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw) | 32h |
| | 🚀 [Commit](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw/commit/f3d025295744d4da5fcfae6df1e12d73b9afa860) — fix: deploy pins the server's host keys from a repository varia… | [`wp-bradleygoldsmithlaw`](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw) | 32h |
| | 🚀 [Commit](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw/commit/1e323c4a05d315d2f32f5c8cd117c175062a4550) — Theme build: blocks, settings, content import and site chrome (… | [`wp-bradleygoldsmithlaw`](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw) | 33h |
| | 🚀 [Commit](https://github.com/matthummel-pa/matthummel-theme/commit/d7b1733b5b041c439d930a2e3dca710966d60890) — fix(legal): add Freemius Merchant of Record wording to privacy … | [`matthummel-theme`](https://github.com/matthummel-pa/matthummel-theme) | 2d |
| | 🌍 [Published](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw) — matthummel-pa/wp-bradleygoldsmithlaw | [`wp-bradleygoldsmithlaw`](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw) | 2w |
<!--END_SECTION:activity-->

### Recently pushed

<!--START_SECTION:pushed-->
| Repo | Stack | Last push |
| --- | --- | --- |
| **[matthummel-theme](https://github.com/matthummel-pa/matthummel-theme)** — Sage 11 WordPress theme for matthummel.com — Blade, Tailwind v4, Vite. Portfolio and se… | PHP · ★2 | 19m |
| **[wp-bradleygoldsmithlaw](https://github.com/matthummel-pa/wp-bradleygoldsmithlaw)** — Public work from Gettysburg. | PHP · ★0 | 32h |
| **[ai-dev-standards-playbook](https://github.com/matthummel-pa/ai-dev-standards-playbook)** — Rules, skills, slash commands and a deploy kit that teach Claude Code how to build Word… | Shell · ★0 | 10d |
| **[wp-theme-desk](https://github.com/matthummel-pa/wp-theme-desk)** — Support desk for WordPress themes. Tickets, a saved reference, a changelog, and a suppo… | CSS · ★0 | 2w |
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
    "play": "open https://gregarious-custard-70cf58.netlify.app/",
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
- 🎮 **Branchborne Gem Quest:** [Play live](https://gregarious-custard-70cf58.netlify.app/) · [Game repo](https://github.com/matthummel-pa/branchborne-gem-quest-game)

<sub>WordPress developer · Roots stack · themes, plugins, and web apps — open for work. PRs welcome; puns tolerated.</sub>
