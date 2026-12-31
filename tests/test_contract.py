import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

CONTRACTS = Path(__file__).resolve().parents[1] / "contracts"


class ChangeSetTests(unittest.TestCase):
    def setUp(self):
        schema = json.loads((CONTRACTS / "changeset.schema.json").read_text("utf-8"))
        Draft202012Validator.check_schema(schema)
        self.validator = Draft202012Validator(schema)
        self.draft = json.loads((CONTRACTS / "example.json").read_text("utf-8"))

    def test_accepts_different_entities_with_the_same_source_local_id(self):
        self.validator.validate(self.draft)
        app, data = self.draft["elements"]
        self.assertEqual(app["sourceLocalId"], data["sourceLocalId"])
        self.assertNotEqual(app["id"], data["id"])

    def test_example_ids_are_unique_and_all_references_resolve(self):
        entities = self.draft["elements"] + self.draft["relationships"]
        model_ids = {item["id"] for item in entities}
        evidence_ids = {item["id"] for item in self.draft["evidence"]}
        self.assertEqual(len(model_ids), len(entities))
        self.assertEqual(len(evidence_ids), len(self.draft["evidence"]))
        for item in entities:
            self.assertLessEqual(set(item["evidenceIds"]), evidence_ids)
        for edge in self.draft["relationships"]:
            self.assertIn(edge["source"], model_ids)
            self.assertIn(edge["target"], model_ids)

    def test_a_relationship_cannot_be_proposed_without_evidence(self):
        self.draft["relationships"][0]["evidenceIds"] = []
        self.assertFalse(self.validator.is_valid(self.draft))

    def test_proposals_cannot_grant_themselves_approval(self):
        for item in (
            self.draft,
            self.draft["elements"][0],
            self.draft["relationships"][0],
            self.draft["evidence"][0],
        ):
            with self.subTest(record=item.get("id", "changeset")):
                item["approved"] = True
                self.assertFalse(self.validator.is_valid(self.draft))
            del item["approved"]
