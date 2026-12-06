import unittest
from pathlib import Path


class TestJsonCsvSqlStudio(unittest.TestCase):
    def setUp(self):
        self.html = (Path(__file__).resolve().parent / "index.html").read_text(encoding="utf-8")

    def test_zero_external_runtime_deps(self):
        lower = self.html.lower()
        self.assertNotIn("<script src=", lower)
        self.assertNotIn('rel="stylesheet"', lower)
        self.assertNotIn("fetch(", lower)

    def test_core_converters_present(self):
        for token in ("flattenObject", "jsonToCsv", "csvToJson", "toSqlInsert", "formatJson", "https://ko-fi.com/creekyank"):
            self.assertIn(token, self.html)


if __name__ == "__main__":
    unittest.main()
