import unittest

from refresh import BLOG, releases, replace_block, writing


class RefreshTests(unittest.TestCase):
    def test_cli_and_desktop_follow_separate_release_channels(self):
        def build(tag, day, preview=False, draft=False):
            return dict(tag_name=tag, published_at=f"2026-12-{day:02}T01:00:00Z",
                        prerelease=preview, draft=draft)

        blocks, _ = releases([
            build("v0.3.2", 5),
            build("rookway-v0.29.2", 4, preview=True),
            build("v0.3.3", 6, preview=True),
            build("rookway-v0.30.0", 7, draft=True),
            build("v0.3.1", 3),
        ])
        for links in blocks["releases"]:
            self.assertIn("/tag/v0.3.2)", links)
            self.assertIn("/tag/rookway-v0.29.2)", links)
            self.assertEqual(links.count("/tag/"), 2)

    def test_feed_cannot_replace_markup_or_send_readers_elsewhere(self):
        feed = f"""<rss><channel>
        <item><title>External</title><link>{BLOG}.example.org/writing/post/</link></item>
        <item><title>&lt;img src=x&gt; &amp; code</title><link>{BLOG}/writing/post/</link>
        <pubDate>Sun, 18 Oct 2026 00:00:00 GMT</pubDate></item>
        </channel></rss>"""
        rendered = writing(feed)
        self.assertIn("&lt;img src=x&gt; &amp; code", rendered)
        self.assertNotIn("example.org", rendered)
        with self.assertRaises(ValueError):
            writing("<rss><channel/></rss>")

    def test_refresh_keeps_handwritten_text_and_rejects_ambiguous_markers(self):
        block = "<!-- writing:start -->\n\nnew\n\n<!-- writing:end -->"
        page = f"intro\n{block}\nfooter"
        self.assertEqual(replace_block(page.replace("new", "old"), "writing", "new"), page)
        self.assertEqual(replace_block(page, "writing", "new"), page)
        with self.assertRaises(ValueError):
            replace_block(page + block, "writing", "new")
