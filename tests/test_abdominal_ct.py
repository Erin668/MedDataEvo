import json
import unittest
from pathlib import Path


class AbdominalCT(unittest.TestCase):
    def test_register(self):
        rows = [
            json.loads(line)
            for line in Path("data/exports/abdominal_ct_verified.jsonl")
            .read_bytes()
            .splitlines()
        ]
        by_name = {x["name"]: x for x in rows}
        for x in rows:
            self.assertEqual(set(x["verified_fields"]), set(x["field_evidence"]))
            for links in x["field_evidence"].values():
                self.assertTrue(links and set(links) <= set(x["source_urls"]))
        self.assertEqual(by_name["LiTS"]["verified_fields"]["number_of_volumes"], 201)
        self.assertEqual(
            {v["count"] for v in by_name["AMOS22"]["observations"]}, {500, 100}
        )
        self.assertEqual(
            sum(v["count"] for v in by_name["AbdomenCT-1K"]["observations"]), 1112
        )
        self.assertNotIn(
            "number_of_volumes", by_name["AbdomenAtlas"]["verified_fields"]
        )

    def test_reuse(self):
        d = json.loads(Path("data/exports/evolution/abdomen.json").read_bytes())
        links = {(e["source"], e["target"]) for e in d["edges"] if e["evidence_urls"]}
        for a, b in [(491, 492), (492, 493), (487, 496), (479, 480)]:
            self.assertIn(("abd" + str(a), "abd" + str(b)), links)
