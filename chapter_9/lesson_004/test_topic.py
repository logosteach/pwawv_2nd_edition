import unittest
import os
from datetime import datetime, timedelta
from topic import Topic


class TestTopic(unittest.TestCase):

    def setUp(self):
        """Create a fresh Topic and record the filename before each test."""
        self.prayer_topic = Topic("Family")
        self.filename = self.prayer_topic.filename

    def tearDown(self):
        """Remove the file if it was created and clear the instance."""
        if os.path.exists(self.filename):
            os.remove(self.filename)
        self.prayer_topic = None

    # ---------- Construction & validation ----------

    def test_valid_topic(self):
        self.assertEqual(self.prayer_topic.topic, "Family")
        self.assertIsInstance(self.prayer_topic.created, datetime)

    def test_strips_leading_trailing_whitespace(self):
        t = Topic("  Prayer for wisdom  ")
        self.assertEqual(t.topic, "Prayer for wisdom")

    def test_allows_underscore_start(self):
        t = Topic("_private_topic")
        self.assertEqual(t.topic, "_private_topic")

    def test_allows_mixed_case(self):
        t = Topic("MyTopic")
        self.assertEqual(t.topic, "MyTopic")

    def test_non_string_raises_typeerror(self):
        for bad in (None, 42, 3.14, ["list"], {"dict": 1}, True):
            with self.subTest(value=bad):
                with self.assertRaises(TypeError):
                    Topic(bad)

    def test_empty_or_whitespace_raises_valueerror(self):
        for bad in ("", "   ", "\t", "\n", "  \t  "):
            with self.subTest(value=repr(bad)):
                with self.assertRaises(ValueError):
                    Topic(bad)

    def test_starts_with_invalid_character_raises_valueerror(self):
        for bad in (
            "1topic",
            "9_name",
            "!urgent",
            "@home",
            "#tag",
            "123",
            ".dot",
            "-dash",
        ):
            with self.subTest(value=bad):
                with self.assertRaises(ValueError):
                    Topic(bad)

    # ---------- Setter behavior ----------

    def test_setter_valid_change(self):
        self.prayer_topic.topic = "  New Name  "
        self.assertEqual(self.prayer_topic.topic, "New Name")

    def test_setter_rejects_invalid_and_keeps_old_value(self):
        original = self.prayer_topic.topic
        with self.assertRaises(ValueError):
            self.prayer_topic.topic = ""
        with self.assertRaises(ValueError):
            self.prayer_topic.topic = "123bad"
        with self.assertRaises(TypeError):
            self.prayer_topic.topic = None
        self.assertEqual(self.prayer_topic.topic, original)

    # ---------- Read-only created ----------

    def test_created_is_read_only(self):
        with self.assertRaises(AttributeError):
            self.prayer_topic.created = datetime.now()

    def test_created_is_recent(self):
        before = datetime.now()
        t = Topic("Timing")
        after = datetime.now()
        self.assertGreaterEqual(t.created, before)
        self.assertLessEqual(t.created, after + timedelta(seconds=1))

    # ---------- Date/time properties ----------

    def test_date_parts_match_created(self):
        self.assertEqual(self.prayer_topic.year_created, self.prayer_topic.created.year)
        self.assertEqual(
            self.prayer_topic.month_created, self.prayer_topic.created.month
        )
        self.assertEqual(self.prayer_topic.day_created, self.prayer_topic.created.day)

    def test_time_created_format(self):
        expected = self.prayer_topic.created.strftime("%H:%M:%S.%f")
        self.assertEqual(self.prayer_topic.time_created, expected)
        self.assertRegex(self.prayer_topic.time_created, r"^\d{2}:\d{2}:\d{2}\.\d{6}$")

    # ---------- save_topic ----------

    def test_save_topic_creates_file(self):
        self.prayer_topic.save_topic()
        self.assertTrue(os.path.exists(self.filename))

    def test_save_topic_writes_topic_and_created(self):
        self.prayer_topic.save_topic()
        with open(self.filename, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn(self.prayer_topic.topic, content)
        self.assertIn(str(self.prayer_topic.created), content)

    def test_save_topic_overwrites_existing_file(self):
        # Write something first
        with open(self.filename, "w", encoding="utf-8") as f:
            f.write("old content")
        self.prayer_topic.save_topic()
        with open(self.filename, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertNotIn("old content", content)
        self.assertIn(self.prayer_topic.topic, content)


if __name__ == "__main__":
    unittest.main()
