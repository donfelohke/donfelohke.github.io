# SPDX-License-Identifier: GPL-3.0-only
import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "translations" / "source-inventory.csv"
GLOSSARY = ROOT / "translations" / "glossary.en-sw.csv"
DICTIONARIES = ROOT / "translations" / "sw"


class TranslationInventoryIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with INVENTORY.open(encoding="utf-8", newline="") as stream:
            cls.rows = list(csv.DictReader(stream))
        with GLOSSARY.open(encoding="utf-8", newline="") as stream:
            cls.glossary = {
                row["term_en"]: row
                for row in csv.DictReader(stream)
            }
        cls.dictionaries = {}
        route_files = {
            "home": "index",
            "practices-legacy": "practices",
        }
        for route in {row["route"] for row in cls.rows}:
            filename = route_files.get(route, route)
            path = DICTIONARIES / f"{filename}.json"
            cls.dictionaries[route] = json.loads(path.read_text(encoding="utf-8"))

    def test_mapped_drafts_point_to_real_route_dictionary_values(self):
        for row in self.rows:
            if row["status"] != "MAPPED_DRAFT":
                continue
            dictionary = self.dictionaries[row["route"]]
            key = row["target_key"]
            self.assertTrue(key, row["unit_id"])
            self.assertIn(key, dictionary, row["unit_id"])
            self.assertEqual(row["candidate_sw"], dictionary[key], row["unit_id"])
            self.assertNotEqual(
                row["source_text"].strip(),
                row["candidate_sw"].strip(),
                f"{row['unit_id']} echoes English and must not count as a mapped translation",
            )

    def test_locked_terms_have_no_translation_target(self):
        for row in self.rows:
            if row["status"] != "LOCKED_TERM":
                continue
            self.assertEqual(row["target_key"], "", row["unit_id"])
            self.assertEqual(row["candidate_sw"], "", row["unit_id"])
            self.assertTrue(row["notes"].strip(), row["unit_id"])
            prefix = "Locked glossary term: "
            if row["notes"].startswith(prefix):
                term = row["notes"][len(prefix):].split(
                    ". Preserved verbatim;", 1
                )[0]
                self.assertIn(term, self.glossary, row["unit_id"])
                self.assertTrue(
                    self.glossary[term]["status"].startswith("LOCKED_"),
                    row["unit_id"],
                )

    def test_every_source_unit_has_a_draft_or_locked_disposition(self):
        unmapped = [row["unit_id"] for row in self.rows if row["status"] == "UNMAPPED"]
        self.assertEqual(unmapped, [], "Every inventoried source unit needs an explicit draft or locked-term disposition.")

    def test_unmapped_units_are_not_given_placeholder_targets(self):
        for row in self.rows:
            if row["status"] != "UNMAPPED":
                continue
            self.assertEqual(row["target_key"], "", row["unit_id"])
            self.assertEqual(row["candidate_sw"], "", row["unit_id"])
            self.assertTrue(row["notes"].strip(), row["unit_id"])

    def test_inventory_statuses_account_for_every_source_unit(self):
        allowed = {"MAPPED_DRAFT", "LOCKED_TERM", "UNMAPPED"}
        self.assertTrue(self.rows)
        self.assertTrue(all(row["status"] in allowed for row in self.rows))
        self.assertEqual(
            len(self.rows),
            sum(sum(row["status"] == status for row in self.rows) for status in allowed),
        )


if __name__ == "__main__":
    unittest.main()
