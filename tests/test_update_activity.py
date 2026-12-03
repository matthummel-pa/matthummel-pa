#!/usr/bin/env python3
"""Tests for the profile README activity generator and link rules."""

from __future__ import annotations

import datetime as dt
import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".github" / "scripts" / "update-activity.py"


def load_mod():
    spec = importlib.util.spec_from_file_location("update_activity", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class ContributionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.mod = load_mod()

    def test_parse_weekday_row_calendar(self) -> None:
        html = """
        <td data-date="2026-09-20" data-level="2"></td>
        <tool-tip>2 contributions on September 20th.</tool-tip>
        <td data-date="2026-09-21" data-level="0"></td>
        <tool-tip>No contributions on September 21st.</tool-tip>
        """
        days = self.mod.parse_contribution_html(html)
        self.assertEqual(days[0]["date"], "2026-09-20")
        self.assertEqual(days[0]["count"], 2)
        self.assertEqual(days[1]["count"], 0)

    def test_weeks_pad_from_sunday(self) -> None:
        days = [
            {"date": "2026-09-22", "count": 1, "level": 1},  # Tuesday
            {"date": "2026-09-23", "count": 0, "level": 0},
        ]
        weeks = self.mod.weeks_from_days(days)
        self.assertEqual(len(weeks[0]), 7)
        self.assertEqual(weeks[0][2]["date"], "2026-09-22")

    def test_heatmap_uses_navy_scale(self) -> None:
        weeks = [[{"date": "2026-09-22", "count": 4, "level": 4}] + [{"date": "", "count": 0, "level": 0}] * 6]
        svg = self.mod.heatmap_svg(weeks, total=4, year_total=1214)
        self.assertIn("#0d2e57", svg)
        self.assertIn("newest week left", svg)
        self.assertGreaterEqual(int(re.search(r'width="(\d+)"', svg).group(1)), 420)


class ActivityRenderTests(unittest.TestCase):
    def setUp(self) -> None:
        self.mod = load_mod()
        self.now = dt.datetime(2026, 9, 22, 12, 0, tzinfo=dt.timezone.utc)

    def test_relative_time(self) -> None:
        iso = "2026-09-22T10:00:00Z"
        self.assertEqual(self.mod.relative_time(iso, self.now), "2h")

    def test_activity_table_markdown(self) -> None:
        md = self.mod.render_activity_table(
            [
                {
                    "icon": "✅",
                    "verb": "Merged PR #78",
                    "title": "restore the Gutenberg color picker",
                    "url": "https://github.com/matthummel-pa/wp-acreline/pull/78",
                    "repo": "matthummel-pa/wp-acreline",
                    "date": "2026-09-22T08:00:00Z",
                }
            ],
            now=self.now,
        )
        self.assertIn("wp-acreline", md)
        self.assertIn("Merged PR #78", md)
        self.assertIn("4h", md)
        self.assertNotIn("hummelwp", md)

    def test_replace_section(self) -> None:
        text = "A\n<!--START_SECTION:activity-->\nold\n<!--END_SECTION:activity-->\nB"
        out = self.mod.replace_section(text, "<!--START_SECTION:activity-->", "<!--END_SECTION:activity-->", "new")
        self.assertIn("new", out)
        self.assertNotIn("old", out)


class TopUpdatesTests(unittest.TestCase):
    """One row per repo plus the newest journal post, newest first, five at most."""

    def setUp(self) -> None:
        self.mod = load_mod()
        self.now = dt.datetime(2026, 12, 3, 7, 0, tzinfo=dt.timezone.utc)

    @staticmethod
    def pr(repo: str, num: int, title: str, merged: str | None) -> dict:
        return {
            "title": title,
            "number": num,
            "state": "closed",
            "html_url": f"https://github.com/{repo}/pull/{num}",
            "repository_url": f"https://api.github.com/repos/{repo}",
            "updated_at": merged or "2026-12-01T00:00:00Z",
            "pull_request": {"merged_at": merged} if merged else {},
        }

    @staticmethod
    def commit(repo: str, sha: str, message: str, date: str) -> dict:
        return {
            "sha": sha,
            "html_url": f"https://github.com/{repo}/commit/{sha}",
            "repository": {"full_name": repo},
            "commit": {"message": message, "author": {"date": date}},
        }

    def fetcher(self, prs: list[dict], commits: list[dict], journal: str | None = None, repos=None, repo_commits=None):
        def fetch(url: str):
            if "/users/matthummel-pa/repos" in url:
                return repos or []
            if "/commits?per_page=5" in url:
                name = url.split("/repos/")[1].split("/commits")[0]
                return (repo_commits or {})[name]
            if "search/issues" in url:
                self.assertIn("is%3Amerged", url)
                return {"items": prs}
            if "search/commits" in url:
                return {"items": commits}
            if "/wp-json/wp/v2/posts" in url:
                if journal is None:
                    raise OSError("site unreachable")
                return journal
            raise AssertionError(url)

        return fetch

    def test_headline_rank_puts_features_first(self) -> None:
        rank = self.mod.headline_rank
        self.assertLess(rank("feat(blocks): live site check"), rank("fix: deploy host key"))
        self.assertLess(rank("Footer: link the checklist page"), rank("docs: update guides"))
        self.assertLess(rank("docs: update guides"), rank("chore(ci): add PHPStan"))

    def test_clean_headline(self) -> None:
        clean = self.mod.clean_headline
        self.assertEqual(clean("feat(journal): newsletter box on the post editor (3.60.0)"), "Newsletter box on the post editor")
        self.assertEqual(clean("chore: load rules via .claude/rules (#40)"), "Load rules via .claude/rules")
        self.assertEqual(clean("feat!: remove Cursor support (1.7.0)"), "Remove Cursor support")
        self.assertEqual(clean("Show all project features by default"), "Show all project features by default")
        self.assertEqual(clean("Footer: link the AI search checklist page"), "Footer: link the AI search checklist page")

    def test_one_row_per_repo_and_feature_leads(self) -> None:
        theme = "matthummel-pa/matthummel-theme"
        prs = [
            self.pr(theme, 536, "Footer: link the AI search checklist page", "2026-12-03T04:50:21Z"),
            self.pr(theme, 537, "feat(blocks): live site check block", "2026-12-03T06:08:52Z"),
            self.pr(theme, 530, "fix(legal): Merchant of Record wording", "2026-11-30T18:17:36Z"),
            self.pr("matthummel-pa/wp-walkridge", 20, "docs: owner guide", "2026-11-28T10:00:00Z"),
            self.pr("matthummel-pa/tocguide", 41, "feat: old news", "2026-08-01T10:00:00Z"),
            self.pr("matthummel-pa/tocguide", 42, "feat: still open", None),
            self.pr("someone-else/upstream", 7, "fix: typo", "2026-12-02T10:00:00Z"),
        ]
        commits = [
            self.commit(theme, "aaa", "feat(blocks): live site check block (#537)", "2026-12-03T06:08:51Z"),
            self.commit("matthummel-pa/wp-theme-desk", "bbb", "Add the ticket screen.", "2026-11-19T01:19:35Z"),
            self.commit("matthummel-pa/matthummel-pa", "ccc", "docs: profile tweak", "2026-12-03T05:00:00Z"),
        ]
        rows = self.mod.collect_updates(self.fetcher(prs, commits), now=self.now)
        self.assertEqual([r["where"] for r in rows], ["matthummel-theme", "wp-walkridge", "wp-theme-desk"])
        lead = rows[0]
        self.assertEqual(lead["title"], "Live site check block")
        self.assertTrue(lead["url"].endswith("/pull/537"))
        self.assertEqual(lead["more"], 2)  # the squash commit for #537 is not counted twice
        self.assertEqual(rows[2]["title"], "Add the ticket screen.")

    def test_journal_row_and_limit(self) -> None:
        prs = [
            self.pr(f"matthummel-pa/repo-{n}", 1, f"feat: change {n}", f"2026-11-{20 + n:02d}T10:00:00Z")
            for n in range(1, 8)
        ]
        journal = (
            '[{"link":"https://matthummel.com/can-chatgpt-find-my-business/",'
            '"title":{"rendered":"Can ChatGPT Find Your Business? A 20-Minute AI Search Check"},'
            '"date_gmt":"2026-12-03T06:00:00"}]'
        )
        rows = self.mod.collect_updates(self.fetcher(prs, [], journal), now=self.now)
        self.assertEqual(len(rows), 5)
        self.assertEqual(rows[0]["where"], "Journal")
        self.assertEqual(rows[1]["where"], "repo-7")
        md = self.mod.render_updates(rows, now=self.now)
        self.assertIn("| Update | Where | When |", md)
        self.assertIn("[Journal](https://matthummel.com/blog/)", md)
        self.assertIn("https://matthummel.com/can-chatgpt-find-my-business/", md)
        self.assertEqual(md.count("\n"), 6)  # header, rule, five rows

    def test_journal_fails_soft_and_rejects_other_hosts(self) -> None:
        prs = [self.pr("matthummel-pa/tocguide", 50, "fix: outline", "2026-12-01T10:00:00Z")]
        rows = self.mod.collect_updates(self.fetcher(prs, [], None), now=self.now)
        self.assertEqual([r["where"] for r in rows], ["tocguide"])
        spoofed = '[{"link":"https://example.com/x","title":{"rendered":"X"},"date_gmt":"2026-12-03T06:00:00"}]'
        rows = self.mod.collect_updates(self.fetcher(prs, [], spoofed), now=self.now)
        self.assertEqual([r["where"] for r in rows], ["tocguide"])

    def test_direct_push_repos_get_a_row(self) -> None:
        prs = [self.pr("matthummel-pa/matthummel-theme", 538, "feat: code blocks", "2026-12-03T06:54:33Z")]
        repos = [
            {"name": "matthummel-theme", "full_name": "matthummel-pa/matthummel-theme", "pushed_at": "2026-12-03T06:54:32Z"},
            {"name": "wp-theme-desk", "full_name": "matthummel-pa/wp-theme-desk", "pushed_at": "2026-11-19T01:27:06Z"},
            {"name": "matthummel-pa", "full_name": "matthummel-pa/matthummel-pa", "pushed_at": "2026-12-03T06:28:21Z"},
            {"name": "old-thing", "full_name": "matthummel-pa/old-thing", "pushed_at": "2026-03-01T00:00:00Z"},
            {"name": "broken", "full_name": "matthummel-pa/broken", "pushed_at": "2026-12-01T00:00:00Z"},
        ]
        repo_commits = {
            "matthummel-pa/wp-theme-desk": [
                {
                    "html_url": "https://github.com/matthummel-pa/wp-theme-desk/commit/e1",
                    "commit": {"message": "chore: refresh", "author": {"name": "github-actions[bot]", "date": "2026-11-19T02:00:00Z"}},
                },
                {
                    "html_url": "https://github.com/matthummel-pa/wp-theme-desk/commit/e2",
                    "commit": {"message": "Add the ticket screen.", "author": {"name": "Matt Hummel", "date": "2026-11-19T01:19:35Z"}},
                },
            ]
        }  # "broken" is missing on purpose: its lookup fails and the list still renders
        rows = self.mod.collect_updates(self.fetcher(prs, [], None, repos, repo_commits), now=self.now)
        self.assertEqual([r["where"] for r in rows], ["matthummel-theme", "wp-theme-desk"])
        self.assertEqual(rows[1]["title"], "Add the ticket screen.")
        self.assertEqual(rows[1]["more"], 0)

    def test_render_escapes_table_pipes(self) -> None:
        md = self.mod.render_updates(
            [
                {
                    "date": "2026-12-03T06:00:00Z",
                    "icon": "✅",
                    "title": "Hours | menus [beta]",
                    "url": "https://github.com/matthummel-pa/x/pull/1",
                    "where": "x",
                    "where_url": "https://github.com/matthummel-pa/x",
                    "more": 1,
                }
            ],
            now=self.now,
        )
        self.assertIn("Hours \\| menus (beta)", md)
        self.assertIn("+1 more in 45 days<", md)

    def test_empty_updates_message(self) -> None:
        self.assertIn("No public updates", self.mod.render_updates([]))

    def test_token_only_goes_to_the_github_api(self) -> None:
        import urllib.request

        seen: list[urllib.request.Request] = []

        class Resp:
            headers = {"Content-Type": "application/json"}

            def read(self) -> bytes:
                return b"[]"

            def __enter__(self):
                return self

            def __exit__(self, *exc) -> bool:
                return False

        def fake_urlopen(req, timeout=0):
            seen.append(req)
            return Resp()

        original, token = urllib.request.urlopen, self.mod.TOKEN
        urllib.request.urlopen = fake_urlopen
        self.mod.TOKEN = "secret-token"
        try:
            self.mod.default_fetch("https://api.github.com/users/matthummel-pa/repos")
            self.mod.default_fetch(self.mod.JOURNAL_API)
            self.mod.default_fetch("https://github.com/users/matthummel-pa/contributions")
        finally:
            urllib.request.urlopen = original
            self.mod.TOKEN = token
        self.assertEqual(seen[0].get_header("Authorization"), "Bearer secret-token")
        self.assertIsNone(seen[1].get_header("Authorization"))
        self.assertIsNone(seen[2].get_header("Authorization"))


class ReadmeContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.text = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_no_hummelwp_hosts(self) -> None:
        self.assertNotRegex(self.text, r"https?://[^\s)]*hummelwp", msg="Live links must not use hummelwp")

    def test_demo_subdomains(self) -> None:
        self.assertIn("https://acreline.matthummel.com/", self.text)
        self.assertIn("https://walkridge.matthummel.com/", self.text)
        self.assertIn("https://matthummel.com/projects/acreline/", self.text)
        self.assertIn("https://matthummel.com/projects/walkridge/", self.text)

    def test_activity_markers(self) -> None:
        for marker in (
            "<!--START_SECTION:updates-->",
            "<!--END_SECTION:updates-->",
            "<!--START_SECTION:heatmap-->",
            "<!--START_SECTION:activity-->",
            "<!--START_SECTION:pushed-->",
        ):
            self.assertIn(marker, self.text)

    def test_updates_sit_between_stack_and_projects(self) -> None:
        stack = self.text.index('<a id="stack"></a>')
        updates = self.text.index('<a id="updates"></a>')
        projects = self.text.index('<a id="projects"></a>')
        self.assertLess(stack, updates)
        self.assertLess(updates, projects)
        self.assertIn('<a href="#updates">', self.text)

    def test_open_source_table_links_public_repos_only(self) -> None:
        # The Acreline and Cobble & Candle theme repos are not public; link their docs repos.
        table = self.text.split('<a id="oss"></a>')[1].split('<a id="play"></a>')[0]
        self.assertNotIn("github.com/matthummel-pa/wp-acreline)", table)
        self.assertNotIn("github.com/matthummel-pa/wp-cobbleandcandle)", table)
        self.assertIn("github.com/matthummel-pa/wp-acreline-docs)", table)
        self.assertIn("github.com/matthummel-pa/wp-cobbleandcandle-docs)", table)

    def test_game_player_present(self) -> None:
        self.assertIn("Branchborne Gem Quest", self.text)
        self.assertIn("gregarious-custard-70cf58.netlify.app", self.text)
        self.assertIn("branchborne-gem-quest-game", self.text)
        self.assertIn("branchborne-gem-quest.jpg", self.text)

    def test_dev_to_handle(self) -> None:
        self.assertIn("dev.to/matthummeldev", self.text)
        self.assertNotIn("mattbuildsapps", self.text)


class EndToEndUpdateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.mod = load_mod()

    def test_update_with_stub_fetch(self) -> None:
        html = """
        <h2>12 contributions in the last year</h2>
        <td data-date="2026-09-20" data-level="3"></td>
        <tool-tip>3 contributions on September 20th.</tool-tip>
        <td data-date="2026-09-21" data-level="1"></td>
        <tool-tip>1 contribution on September 21st.</tool-tip>
        """

        def fetch(url: str):
            if "/contributions" in url:
                return html
            if "search/commits" in url:
                return {
                    "items": [
                        {
                            "sha": "abc",
                            "html_url": "https://github.com/matthummel-pa/wp-acreline/commit/abc",
                            "repository": {"full_name": "matthummel-pa/wp-acreline"},
                            "commit": {
                                "message": "Update theme purchase and demo links",
                                "author": {"date": "2026-09-22T01:00:00Z"},
                            },
                        }
                    ]
                }
            if "search/issues" in url:
                return {
                    "items": [
                        {
                            "title": "mobile menu",
                            "number": 81,
                            "state": "open",
                            "html_url": "https://github.com/matthummel-pa/wp-acreline/pull/81",
                            "repository_url": "https://api.github.com/repos/matthummel-pa/wp-acreline",
                            "updated_at": "2026-09-22T00:25:00Z",
                            "pull_request": {},
                        }
                    ]
                }
            if "/events/public" in url:
                return [
                    {
                        "id": "1",
                        "type": "WatchEvent",
                        "created_at": "2026-09-21T12:00:00Z",
                        "repo": {"name": "matthummel-pa/wp-walkridge"},
                        "payload": {},
                    }
                ]
            if "/wp-json/wp/v2/posts" in url:
                return (
                    '[{"link":"https://matthummel.com/website-handoff-checklist/",'
                    '"title":{"rendered":"Website Handoff Checklist"},'
                    '"date_gmt":"2026-09-22T00:00:00"}]'
                )
            if "/users/matthummel-pa/repos" in url:
                return [
                    {
                        "name": "wp-acreline",
                        "html_url": "https://github.com/matthummel-pa/wp-acreline",
                        "description": "Real estate Sage theme",
                        "language": "PHP",
                        "stargazers_count": 0,
                        "pushed_at": "2026-09-22T00:00:00Z",
                        "fork": False,
                    }
                ]
            raise AssertionError(url)

        original = (ROOT / "README.md").read_text(encoding="utf-8")
        heatmap = ROOT / "assets" / "activity-heatmap.svg"
        previous_svg = heatmap.read_text(encoding="utf-8") if heatmap.exists() else None
        try:
            result = self.mod.update(fetch)
            self.assertGreaterEqual(result["activity"], 1)
            self.assertIn("updates", result)
            readme = (ROOT / "README.md").read_text(encoding="utf-8")
            self.assertIn("wp-acreline", readme)
            self.assertIn("activity-heatmap.svg", readme)
            self.assertTrue(heatmap.exists())
            self.assertIn("#0d2e57", heatmap.read_text(encoding="utf-8"))
            self.assertIsNone(
                __import__("re").search(r"https?://[^\s)]*hummelwp", readme),
                "Live links must not use hummelwp",
            )
            self.assertNotIn("hummelwp", readme.lower())
        finally:
            (ROOT / "README.md").write_text(original, encoding="utf-8")
            if previous_svg is None:
                if heatmap.exists():
                    heatmap.unlink()
            else:
                heatmap.write_text(previous_svg, encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
