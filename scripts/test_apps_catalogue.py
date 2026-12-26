"""Fast publication gate: keep both locale pages synchronized with the public release."""
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "DedSec-Project-Website"

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.translations = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and "/releases/download/" in a.get("href", ""):
            self.urls.append(a["href"])
        if "data-en" in a and "data-gr" in a:
            self.translations.append((a["data-en"], a["data-gr"]))

class AppsCatalogue(unittest.TestCase):
    def test_every_locale_has_same_public_packages_and_guides(self):
        manifest = json.loads((ROOT / "apps-downloads.json").read_text())
        rows = manifest["assets"]
        self.assertEqual(len(rows), 33)
        self.assertEqual(sum(a["platform"] == "Android" for a in rows), 16)
        self.assertEqual(sum(a["platform"] == "Linux" for a in rows), 17)
        assert {"DedSec Launcher · ARMv7", "DedSec Terminal", "File Explorer", "Android Savior", "Anti-Virus", "DedSec Scripts Reader"} <= {a["label"] for a in rows}
        self.assertEqual(rows[0]["version"],manifest["launcherVersion"])
        linux = [a for a in rows if a["platform"] == "Linux"]
        self.assertEqual({a["version"] for a in linux}, {manifest["linuxVersion"]})
        for item in linux:
            self.assertTrue(item["filename"].endswith((".deb", ".tar.gz")))
            self.assertNotRegex(str(item).lower(), r"f-?droid|heli(board)|fennec|thunderbird|termux|[.]apk")
        expected = [a["url"] for a in rows]
        self.assertEqual(len(set(expected)), 33)
        for a in rows:
            self.assertEqual(a["url"], "https://github.com/dedsec1121fk/DedSec-Project/releases/download/" + manifest["releaseTag"] + "/" + a["filename"])
            self.assertRegex(a["sha256"], r"^[0-9a-f]{64}$")
        for locale in ("", "el"):
            with self.subTest(locale=locale):
                pages = ROOT / "dedsec" / locale / "Pages"
                source = (pages / "learn-about-the-tools.html").read_text()
                start = source.index('<div class="category" id="android-apks">')
                stop = source.index('<div class="category"', start + 10)
                block = source[start:stop]
                linux_html = block.split('data-en="Linux"', 1)[1].split('data-en="Termux script"', 1)[0]
                self.assertNotRegex(linux_html.lower(), r"f-?droid|heliboard|fennec|thunderbird|[.]apk")
                parser = Links()
                parser.feed(block)
                self.assertEqual(parser.urls, expected)
                self.assertEqual(block.count('class="tool-item"'), 33)
                for a in rows:
                    self.assertIn(a["sha256"], block)
                    self.assertIn((a["description"], a["descriptionGr"]), parser.translations)
                    self.assertIn((a["helpsWith"], a["helpsWithGr"]), parser.translations)
                guide = (pages / "guide-for-installation.html").read_text()
                self.assertIn('id="apk-installation"', guide)
                self.assertIn('id="linux-app-installation"', guide)
                self.assertNotIn("Private TEST downloads require", guide)
        page = (ROOT / "android-apps-test.html").read_text()
        parser = Links()
        self.assertIn('href="#linux"', page)
        self.assertIn('id="linux"', page)
        self.assertNotIn('data-en="Android Apps"', page)
        parser.feed(page)
        self.assertEqual(parser.urls, expected)
        self.assertNotIn("/Android-Apps/releases/download/", page)

if __name__ == "__main__":
    unittest.main()
