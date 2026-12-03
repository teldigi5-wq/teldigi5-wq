"""Regression checks for the public GitHub profile README and its local visual assets.

Only Python's standard library is used; no access token or network calls required.
"""
from pathlib import Path
import re
import unittest
from urllib.parse import urlparse
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
BRAND_ASSETS = ("assets/engineering-hero.svg", "assets/engineering-pulse.svg")
CHARTS = (
    "0-profile-details.svg",
    "1-repos-per-language.svg",
    "3-stats.svg",
)
RAW = "https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/main/"


class ProfileReadmeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = README.read_text(encoding="utf-8")
        projects = cls.readme.partition("\n## Flagship projects\n")[2]
        cls.flagships = projects.partition("\n## ")[0]

    def test_profile_is_a_profile_readme(self):
        self.assertIn("POOJANA", (ROOT / BRAND_ASSETS[0]).read_text(encoding="utf-8"))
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

    def test_animated_vector_banner_is_local_and_bounded(self):
        banner = ROOT / "assets/poojana-systems-3d-animated.svg"
        self.assertTrue(banner.is_file())
        self.assertLess(banner.stat().st_size, 18000)
        data = banner.read_text(encoding="utf-8")
        self.assertIn("@keyframes", data)
        self.assertNotIn("<script", data.lower())
        self.assertNotIn("<foreignObject", data)
        self.assertIn("prefers-reduced-motion", data)
        self.assertIn("assets/poojana-systems-3d-animated.svg?v=", self.readme)
        self.assertNotIn('src="' + RAW + 'assets/poojana-cinematic-hero.webp', self.readme)
        root = ET.fromstring(data)
        self.assertTrue(root.tag.endswith("svg"))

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
        self.assertGreaterEqual(len(images), 7)
        for tag in images:
            with self.subTest(tag=tag[:100]):
                src = re.search(r'\bsrc="([^"]+)"', tag)
                alt = re.search(r'\balt="([^"]+)"', tag)
                self.assertIsNotNone(src)
                self.assertIsNotNone(alt)
                url = urlparse(src.group(1))
                self.assertEqual(url.scheme, "https")
                if src.group(1).startswith(RAW):
                    local_path = url.path.split("/main/", 1)[-1]
                    self.assertTrue((ROOT / local_path).is_file(), local_path)

    def test_original_skill_icons_and_focus_strip_are_restored(self):
        self.assertNotIn("assets/technical-toolkit.svg", self.readme)
        self.assertIn("Original animated engineering practice strip", self.readme)
        self.assertIn("## Technical toolkit", self.readme)
        icon_groups = (
            "java,spring,python,fastapi,postgres,redis,rabbitmq,docker,kubernetes,linux",
            "nextjs,react,ts,js,nodejs,electron,flutter,dart,html,css",
            "aws,firebase,supabase,git,github,arduino,vite",
        )
        for icons in icon_groups:
            with self.subTest(icons=icons):
                self.assertIn("https://skillicons.dev/icons?i=" + icons, self.readme)
        strip = (ROOT / "assets/engineering-pulse.svg").read_text(encoding="utf-8")
        for area in ("BACKEND", "DISTRIBUTED", "CLOUD", "OBSERVABILITY", "IOT", "AI DIRECTION"):
            with self.subTest(area=area):
                self.assertIn(area, strip)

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

    def test_generated_chart_urls_are_cache_versioned(self):
        for name in CHARTS:
            pattern = re.compile(
                re.escape(RAW + "profile-summary-card-output/github_dark/" + name)
                + r"\?v=[a-zA-Z0-9]{8,16}"
            )
            with self.subTest(chart=name):
                self.assertEqual(len(pattern.findall(self.readme)), 1)
        self.assertIn("actions/workflows/profile-activity.yml", self.readme)

    def test_contribution_snake_links_are_real_dark_light_output_assets(self):
        section = self.readme.partition("<summary>Development tools and GitHub activity</summary>")[2]
        section = section.partition("</details>")[0]
        output = "https://raw.githubusercontent.com/teldigi5-wq/teldigi5-wq/output/"
        self.assertIn("<picture>", section)
        self.assertIn('media="(prefers-color-scheme: dark)"', section)
        self.assertIn('media="(prefers-color-scheme: light)"', section)
        for filename in ("github-contribution-grid-snake-dark.svg", "github-contribution-grid-snake.svg"):
            self.assertIn(output + filename, section)
        self.assertIn('alt="Animated snake moving through the actual public GitHub contribution graph', section)
        self.assertIn("actions/workflows/contribution-snake.yml", section)
        self.assertIn("profile-summary-card-output/github_dark/3-stats.svg", section)
        self.assertIn("assets/poojana-systems-3d-animated.svg", self.readme)
        self.assertIn("assets/engineering-pulse.svg", self.readme)
        self.assertIn("skillicons.dev/icons?", self.readme)

    def test_no_obvious_placeholder_links(self):
        self.assertNotIn("]()", self.readme)
        self.assertNotIn('href="#"', self.readme)
        self.assertNotIn("TODO: ADD", self.readme)
        self.assertLess(len(self.readme.encode("utf-8")), 24000)


if __name__ == "__main__":
    unittest.main()
