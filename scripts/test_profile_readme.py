"""Regression checks for the public GitHub profile README and its local visual assets.

Only Python's standard library is used; no access token or network calls required.
"""
from base64 import b64decode
from hashlib import sha256
from pathlib import Path
import re
import unittest
from urllib.parse import urlparse
from xml.etree import ElementTree as ET

if __package__:
    from .enhance_activity_cards import SUMMARY_END, SUMMARY_START, update_readme_activity
else:
    from enhance_activity_cards import SUMMARY_END, SUMMARY_START, update_readme_activity

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
BRAND_ASSETS = ("assets/engineering-hero.svg", "assets/engineering-pulse.svg")
CHARTS = (
    "0-profile-details.svg",
    "1-repos-per-language.svg",
    "2-most-commit-language.svg",
    "3-stats.svg",
    "4-productive-time.svg",
)
RAW = "https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/"


class ProfileReadmeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = README.read_text(encoding="utf-8")
        projects = cls.readme.partition("\n## Flagship projects\n")[2]
        cls.flagships = projects.partition("\n## ")[0]
        activity = cls.readme.partition("\n## GitHub activity\n")[2].partition("\n## ")[0]
        chart_markup = activity.partition(SUMMARY_END)[2]
        cls.charts = ET.fromstring(f"<section>{chart_markup}</section>")

    def test_profile_is_a_profile_readme(self):
        self.assertIn("Poojana Kaveesh Sellahewa", self.readme)
        for token in (
            "SLIIT", "Open to", "## Flagship projects",
            "## Selected open-source contributions", "## Technical toolkit",
            "https://poojana-portfolio.vercel.app/",
            "https://www.linkedin.com/in/poojana-kaveesh-sellahewa-3048b8387/",
            "mailto:teldigi5@gmail.com",
        ):
            with self.subTest(token=token):
                self.assertIn(token, self.readme)

    def test_flagship_projects_remain_visible(self):
        headings = re.findall(r"^### (.+)$", self.flagships, re.MULTILINE)
        self.assertEqual(headings, ["Aetheris Platform", "ReliefMesh"])
        platform = self.flagships.partition("### ReliefMesh")[0]
        self.assertIn("Aetheris AI Runtime", platform)
        self.assertIn("https://github.com/teldigi5-wq/aetheris-ai-runtime", platform)

    def test_featured_projects_link_to_implementation_or_tests(self):
        for path in (
            "aetheris-platform/blob/main/contracts/ai-runtime-boundary.v1.json",
            "reliefmesh/blob/main/tests/e2e/core-workflow.spec.ts",
            "reliefmesh/blob/main/src/lib/guardian-resilience-demo.ts",
        ):
            with self.subTest(path=path):
                self.assertIn("https://github.com/teldigi5-wq/" + path, self.flagships)

    def test_reliefmesh_describes_the_founder_role_and_simulated_hardware(self):
        reliefmesh = self.flagships.partition("### ReliefMesh")[2]
        self.assertIn("I founded ReliefMesh", reliefmesh)
        self.assertIn("Problem Hunt 2026", reliefmesh)
        self.assertIn("Guardian SOS simulator", reliefmesh)

    def test_selected_contributions_link_to_upstream_pull_requests(self):
        section = self.readme.partition("\n## Selected open-source contributions\n")[2]
        section = section.partition("\n## ")[0]
        for repo, number in (("apache/wicket", 1975), ("oscarbol09/jvm-mcp", 314), ("desplega-ai/agent-fs", 258)):
            with self.subTest(repo=repo):
                self.assertIn(f"https://github.com/{repo}/pull/{number}", section)

    def test_animated_studio_banner_is_self_contained_and_bounded(self):
        banner = ROOT / "assets/poojana-systems-3d-animated.svg"
        self.assertTrue(banner.is_file())
        self.assertLess(banner.stat().st_size, 256 * 1024)
        data = banner.read_text(encoding="utf-8")
        self.assertIn("@keyframes", data)
        self.assertNotIn("<script", data.lower())
        self.assertNotIn("<foreignObject", data)
        self.assertIn("prefers-reduced-motion", data)
        version = sha256(banner.read_bytes()).hexdigest()[:12]
        self.assertIn(f"assets/poojana-systems-3d-animated.svg?v={version}", self.readme)
        self.assertNotIn('src="' + RAW + 'assets/poojana-cinematic-hero.webp', self.readme)
        root = ET.fromstring(data)
        self.assertTrue(root.tag.endswith("svg"))
        ns = "{http://www.w3.org/2000/svg}"
        self.assertIn("Poojana Kaveesh Sellahewa", root.findtext(ns + "title"))
        self.assertTrue(root.findtext(ns + "desc"))
        self.assertEqual(len(list(root.iter(ns + "image"))), 1)
        for node in root.iter():
            for attribute, value in node.attrib.items():
                if attribute.rsplit("}", 1)[-1] == "href":
                    if node.tag == ns + "image":
                        mime, _, payload = value.partition(",")
                        self.assertEqual(mime, "data:image/jpeg;base64")
                        artwork = b64decode(payload, validate=True)
                        self.assertTrue(artwork.startswith(b"\xff\xd8\xff") and artwork.endswith(b"\xff\xd9"))
                    else:
                        self.assertTrue(value.startswith("#"), "Banner resources must be self-contained")

    def test_supporting_projects_are_linked_after_the_flagships(self):
        supporting = self.readme.partition("**Supporting projects**")[2].splitlines()
        self.assertTrue(supporting, "Missing supporting projects")
        for repo in ("averis-ai", "floodguard-whatsapp-bot", "wayfarer-world-travel"):
            url = "https://github.com/teldigi5-wq/" + repo
            with self.subTest(repo=repo):
                self.assertIn(url, supporting[0])
                self.assertNotIn(url, self.flagships)
        self.assertLess(self.readme.index("### ReliefMesh"), self.readme.index("**Supporting projects**"))

    def test_svg_assets_parse_and_are_accessible(self):
        for name in BRAND_ASSETS:
            with self.subTest(asset=name):
                path = ROOT / name
                self.assertTrue(path.is_file())
                self.assertLess(path.stat().st_size, 16000)
                svg = ET.parse(path).getroot()
                self.assertTrue(svg.tag.endswith("svg"))
                ns = "{http://www.w3.org/2000/svg}"
                self.assertIsNotNone(svg.find(ns + "title"))
                self.assertIsNotNone(svg.find(ns + "desc"))

    def test_every_local_image_exists_and_has_alt(self):
        images = re.findall(r"<img\b[^>]*>", self.readme, flags=re.I)
        self.assertTrue(images)
        for tag in images:
            with self.subTest(tag=tag[:100]):
                src = re.search(r'\bsrc="([^"]+)"', tag)
                alt = re.search(r'\balt="([^"]+)"', tag)
                self.assertIsNotNone(src)
                self.assertIsNotNone(alt)
                self.assertTrue(alt.group(1).strip())
                url = urlparse(src.group(1))
                self.assertEqual(url.scheme, "https")
                if src.group(1).startswith(RAW):
                    local_path = url.path.split("/main/", 1)[-1]
                    self.assertTrue((ROOT / local_path).is_file(), local_path)

    def test_toolkit_and_activity_are_readable_without_images(self):
        toolkit = self.readme.split("## Technical toolkit\n", 1)[1]
        tools, activity = toolkit.split("## GitHub activity\n", 1)
        groups = ET.fromstring(f"<section>{tools}</section>").findall("p")
        self.assertEqual(len(groups), 3)
        for group in groups:
            with self.subTest(group=group.findtext("strong")):
                self.assertTrue(group.findtext("strong"))
                label = group.findtext("sub")
                self.assertTrue(label)
                for link in group.findall("a"):
                    self.assertEqual(link.get("href"), "#technical-toolkit")
                    icon = link.find("img")
                    self.assertIsNotNone(icon)
                    self.assertIn(icon.get("alt"), label)
                    self.assertEqual(icon.get("width"), icon.get("height"))
        self.assertEqual(sum(len(group.findall("a/img")) for group in groups), 21)
        stats = (ROOT / "profile-summary-card-output/github_dark/3-stats.svg").read_text(encoding="utf-8")
        self.assertEqual(update_readme_activity(self.readme, stats), self.readme)
        self.assertLess(activity.index(SUMMARY_END), activity.index("<picture>"))

    def test_activity_refresh_matches_rows_by_label_and_preserves_the_rest_of_the_document(self):
        stats = """<svg xmlns="http://www.w3.org/2000/svg"><g>
            <text y="30">Total Stars:</text><text y="10">Total Commits:</text><text y="20">Total PRs:</text>
            <text y="10">3.5k</text><text y="20">1</text><text y="30">12</text>
        </g></svg>"""
        page = f"Original prose\n{SUMMARY_START}\nOld metrics\n{SUMMARY_END}\nOriginal links\n"
        result = update_readme_activity(page, stats)
        self.assertEqual(result, page.replace("Old metrics", "**3.5k** commits · **1** pull request · **12** stars earned"))
        self.assertEqual(update_readme_activity(result, stats), result)
        with self.assertRaises(ValueError):
            update_readme_activity(page, stats.replace("Total Stars:", "Unknown:"))
        with self.assertRaises(ValueError):
            update_readme_activity(page + SUMMARY_START, stats)

    def test_snake_generator_is_pinned_and_not_pr_writable(self):
        workflow = (ROOT / ".github/workflows/contribution-snake.yml").read_text(encoding="utf-8")
        self.assertIn("github_user_name: teldigi5-wq", workflow)
        self.assertIn("Platane/snk/svg-only@d8f6715049803e982ee5ff501b6b9b7d5deeb09b", workflow)
        self.assertIn("crazy-max/ghaction-github-pages@df5cc2bfa78282ded844b354faee141f06b41865", workflow)
        self.assertIn("target_branch: output", workflow)
        self.assertIn("keep_history: true", workflow)
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("prefers-reduced-motion: reduce", workflow)
        self.assertIn("animation:none!important", workflow)
        self.assertNotIn("pull_request:", workflow)
        self.assertIn("github-contribution-grid-snake-dark.svg", workflow)
        self.assertIn("github-contribution-grid-snake.svg", workflow)

    def test_activity_graphics_are_inline_and_clicks_stay_on_the_profile(self):
        self.assertIsNone(self.charts.find(".//details"))
        charts = self.charts.findall("./p/a")
        self.assertEqual(len(charts), 6)
        targets = [link.get("name") for link in charts]
        self.assertEqual(len(set(targets)), len(charts))
        for link, target in zip(charts, targets):
            with self.subTest(target=target):
                self.assertTrue(target)
                self.assertEqual(link.get("href"), "#" + target)
                self.assertEqual(len(link.findall(".//img")), 1)
        snake = self.charts.find(".//picture")
        self.assertIsNotNone(snake)
        output = "https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/output/"
        self.assertEqual(snake.find("img").get("src"), output + "github-contribution-grid-snake.svg")
        dark = snake.find("source[@media='(prefers-color-scheme: dark)']")
        self.assertIsNotNone(dark)
        self.assertEqual(dark.get("srcset"), output + "github-contribution-grid-snake-dark.svg")

    def test_embedded_cards_use_the_current_generated_files(self):
        sources = [img.get("src") for img in self.charts.iter("img")]
        for name in CHARTS:
            with self.subTest(chart=name):
                path = "profile-summary-card-output/github_dark/" + name
                version = sha256((ROOT / path).read_bytes()).hexdigest()[:12]
                self.assertEqual(sources.count(f"{RAW}{path}?v={version}"), 1)
                self.assertEqual(self.readme.count(RAW + path), 1)

    def test_no_obvious_placeholder_links(self):
        self.assertNotIn("]()", self.readme)
        self.assertNotIn('href="#"', self.readme)
        self.assertNotIn("TODO: ADD", self.readme)
        self.assertLess(len(self.readme.encode("utf-8")), 24000)


if __name__ == "__main__":
    unittest.main()
