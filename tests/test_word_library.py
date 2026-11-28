import json
import unicodedata
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class WordLibraryTests(unittest.TestCase):
    def test_pairs_have_two_distinct_words_and_no_reversed_duplicates(self):
        for filename, expected_count in (
            ("words_en.json", 100),
            ("words_zh.json", 100),
            ("words.json", 20),
        ):
            with self.subTest(filename=filename):
                pairs = json.loads((ROOT / filename).read_text(encoding="utf-8"))
                self.assertEqual(len(pairs), expected_count)
                seen = set()
                for pair in pairs:
                    self.assertEqual(set(pair), {"civilian", "undercover"})
                    normalized = set()
                    for word in pair.values():
                        self.assertIsInstance(word, str)
                        self.assertTrue(word)
                        self.assertEqual(word, word.strip())
                        normalized.add(unicodedata.normalize("NFKC", word).casefold())
                    key = frozenset(normalized)
                    self.assertEqual(len(key), 2, pair)
                    self.assertNotIn(key, seen, pair)
                    seen.add(key)


if __name__ == "__main__":
    unittest.main()
