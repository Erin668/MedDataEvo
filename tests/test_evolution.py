import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
import networkx as nx


def load(path):
    return json.loads(Path(path).read_bytes())


class Evolution(unittest.TestCase):
    def test_formats(self):
        for key in (
            "all",
            "mimic",
            "isic",
            "cholec",
            "chest",
            "ct",
            "abdomen",
            "brain",
        ):
            data = "data/exports/evolution/" + key
            art = "assets/figures/evolution/" + key
            doc = load(data + ".json")
            g = nx.read_graphml(data + ".graphml")
            self.assertTrue(g.is_directed())
            self.assertEqual(set(g), {n["id"] for n in doc["nodes"]})
            self.assertEqual(g.number_of_edges(), len(doc["edges"]))
            svg = {el.get("id") for el in ET.parse(art + ".svg").iter()}
            self.assertTrue(Path(art + ".pdf").read_bytes().startswith(b"%PDF"))
            html = Path(art + ".html").read_text("utf8")
            self.assertEqual(
                doc, json.loads(html.split('id="ledger">')[1].split("</script>")[0])
            )
            for n in g:
                self.assertIn("node-" + n, svg)
            for e in doc["edges"]:
                self.assertIn("tag-" + e["id"], svg)
                self.assertIn("edge-" + e["id"], svg)
                a = g.edges[e["source"], e["target"]]
                self.assertEqual(a["status"], e["status"])
                self.assertEqual(
                    json.loads(a["evidence_urls"]),
                    [doc["sources"][r]["url"] for r in e["references"]],
                )
                self.assertTrue(e["evidence_urls"] and e["evidence"])
                if e["status"] == "suspected":
                    self.assertFalse(a["directional"])
                    self.assertFalse(e["types"])

    def test_isic_identifier_evidence(self):
        doc = load("data/exports/evolution/isic.json")
        edge = next(
            e for e in doc["edges"] if (e["source"], e["target"]) == ("18c", "19")
        )
        self.assertFalse(edge["directional"])
        self.assertEqual(
            sorted(m["common"] for m in edge["identifier_matches"]), [1512, 10015]
        )
        self.assertEqual(len(doc["sources"]["2018-train"]["sha256"]), 64)
        self.assertFalse(
            any(e["source"] == "ham" and e["target"] == "18m" for e in doc["edges"])
        )

    def test_distinct_target_denominators(self):
        doc = load("data/exports/evolution/all.json")
        stats = load("analysis/evolution/statistics.json")["all"]
        self.assertEqual(len(stats["counts"]), 10)
        self.assertNotIn("esc", stats["events"])
        self.assertEqual(stats["events"]["ins"].count("Dataset combination"), 1)
        self.assertEqual(
            set(stats["events"]), {e["target"] for e in doc["edges"] if e["types"]}
        )
        for t, n in stats["counts"].items():
            self.assertEqual(
                n,
                len(
                    {
                        e["target"]
                        for e in doc["edges"]
                        if e["status"] == "confirmed" and t in e["types"]
                    }
                ),
            )
