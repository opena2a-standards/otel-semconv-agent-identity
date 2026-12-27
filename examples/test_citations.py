import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
KTY_CITATION = re.compile(r"RFC 7517,? (?:section |§ ?)4\.1(?![.\d])", re.IGNORECASE)


def miscitations(text):
    """Sentences that cite the "kty" parameter's section as a registry of algorithm identifiers."""
    sentences = re.split(r"(?<=\.) ", " ".join(text.split()))
    return [
        s for s in sentences
        if KTY_CITATION.search(s) and re.search("registr", s, re.I) and re.search("algorithm|identifier", s, re.I)
    ]


class CitationTest(unittest.TestCase):
    def test_kty_section_is_not_cited_as_an_algorithm_registry(self):
        paths = [p for d in ("registry", "docs") for p in sorted((ROOT / d).rglob("*")) if p.suffix in (".yaml", ".md")]
        self.assertTrue(paths)
        for path in paths:
            with self.subTest(file=str(path.relative_to(ROOT))):
                self.assertEqual(miscitations(path.read_text()), [])


if __name__ == "__main__":
    unittest.main()
