"""Check the public fixtures against their recorded keys, independently of MyEA."""

import csv
import unittest
from functools import cache
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def read_rows(name):
    with ZipFile(ROOT / "EAFlow_Evidence_G13.zip") as archive:
        data = archive.read(f"EAFlow_Evidence_G13/{name}.csv")
    return list(csv.DictReader(data.decode("utf-8-sig").splitlines()))


@cache
def project_edges(project):
    return {
        (row["consumer"], row["provider"])
        for row in read_rows("Input/edges")
        if row["project"] == project
    }


class EvidenceTests(unittest.TestCase):
    def test_initial_xml_has_unique_ids_and_resolved_relationships(self):
        model = ElementTree.parse(ROOT / "EAFlow_Prototype_Export.xml")
        elements = model.findall("./{*}elements/{*}element")
        edges = model.findall("./{*}relationships/{*}relationship")
        self.assertTrue(elements and edges)
        ids = [node.attrib["identifier"] for node in elements + edges]
        self.assertEqual(len(ids), len(set(ids)))
        for edge in edges:
            self.assertIn(edge.attrib["source"], ids)
            self.assertIn(edge.attrib["target"], ids)

    def test_canada_retrieval_counts_match_the_published_baseline(self):
        with (ROOT / "EAFlow_Baselines_G13.csv").open(encoding="utf-8-sig") as data:
            rows = list(csv.DictReader(data))
        self.assertEqual(len(rows), 195)
        self.assertEqual(len({r["query"] for r in rows}), 195)
        ranks = [int(r["char"]) for r in rows]
        self.assertTrue(all(1 <= rank <= 195 for rank in ranks))
        self.assertEqual(ranks.count(1), 86)
        self.assertEqual(sum(rank <= 3 for rank in ranks), 124)

    def test_ambiguous_keys_match_directed_graph_lookup(self):
        predictions = {}
        for row in read_rows("Input/ambiguous"):
            edges = project_edges(row["project"])
            neighbor = row["neighbor"]
            direction = row["relation_to_observe"]
            self.assertIn(direction, ("uses", "used_by"))
            matches = []
            for letter in ("A", "B"):
                edge = (row[f"candidate_{letter}"], neighbor)
                if direction == "used_by":
                    edge = edge[::-1]
                if edge in edges:
                    matches.append(letter)
            labels = {"A": "same", "B": "different", "AB": "ask"}
            self.assertNotIn(row["id"], predictions)
            predictions[row["id"]] = labels["".join(matches)]

        keys = read_rows("Keys/ambiguous")
        self.assertEqual(len(keys), 60)
        self.assertEqual(len(predictions), 60)
        self.assertEqual(predictions, {r["id"]: r["match_A"] for r in keys})

    def test_impact_keys_match_shortest_reverse_dependency_distances(self):
        predictions = {}
        for row in read_rows("Input/changes"):
            edges = project_edges(row["project"])
            start = row["changed_provider"]
            direct = {a for a, b in edges if b == start} - {start}
            reached = direct | {start}
            while True:
                more = {a for a, b in edges if b in reached} - reached
                if not more:
                    break
                reached.update(more)
            self.assertNotIn(row["id"], predictions)
            predictions[row["id"]] = (direct, reached - direct - {start})

        keys = read_rows("Keys/changes")
        self.assertEqual(len(keys), 12)
        self.assertEqual(len(predictions), 12)
        self.assertEqual(set(predictions), {r["id"] for r in keys})
        for row in keys:
            with self.subTest(case=row["id"]):
                direct = set(row["direct"].split("|")) - {"NONE"}
                indirect = set(row["indirect_only"].split("|")) - {"NONE"}
                self.assertEqual(predictions[row["id"]], (direct, indirect))
