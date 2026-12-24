"""Evidence-bounded case graphs, separate from inventory identity assertions."""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path
import networkx as nx
from pipeline import read, write

OUT = "data/exports/evolution"
ART = "assets/figures/evolution"
DOC = "docs/evolution"
LEDGER = "data/verified/evolution.json"
SYMMETRIC = {"candidate", "common_source", "overlap"}


def graph(d, releases):
    g = nx.DiGraph()
    membership = {i: c["id"] for c in d["cases"] for i in c["members"]}
    assert len(membership) == sum(len(c["members"]) for c in d["cases"])
    for n in d["nodes"]:
        i = n["id"]
        assert i not in g
        assert not n["inventory_release"] or n["inventory_release"] in releases
        g.add_node(i, case=membership[i], **n)
    assert set(g) == set(membership)
    assert len({e["id"] for e in d["edges"]}) == len(d["edges"])
    for e in d["edges"]:
        a, b = e["source"], e["target"]
        assert a != b and not g.has_edge(a, b)
        dest = next(c for c in d["cases"] if c["id"] == membership[b])
        assert membership[a] == membership[b] or a in dest.get("inputs", {})
        assert e["status"] == (
            "suspected" if e["relation"] == "candidate" else "confirmed"
        )
        assert set(e["types"]) <= d["taxonomy"].keys() and e["evidence"].strip()
        directed = e["relation"] not in SYMMETRIC
        if not directed:
            assert not e["types"]
        g.add_edge(a, b, directional=directed, case=membership[b], **e)
    for x in [*g.nodes.values(), *g.edges.values()]:
        assert x["references"]
        x["evidence_urls"] = [d["sources"][r]["url"] for r in x["references"]]
        assert all(u.startswith("https://") for u in x["evidence_urls"])
    return g


def summarize(g, taxonomy):
    events = defaultdict(set)
    for a, b, e in g.edges(data=True):
        if e["status"] == "confirmed" and e["types"]:
            events[b].update(e["types"])
    counts = Counter(t for v in events.values() for t in v)
    return dict(
        nodes=len(g),
        confirmed=sum(e["status"] == "confirmed" for e in g.edges.values()),
        suspected=sum(e["status"] == "suspected" for e in g.edges.values()),
        transformations=len(events),
        counts={k: counts[k] for k in taxonomy},
        events={k: sorted(v) for k, v in events.items()},
    )


def export(g, d, key):
    refs = sorted(
        {r for x in [*g.nodes.values(), *g.edges.values()] for r in x["references"]}
    )
    document = dict(
        directed=True,
        scope=key,
        ledger=LEDGER,
        taxonomy=d["taxonomy"],
        sources={r: d["sources"][r] for r in refs},
        nodes=list(g.nodes.values()),
        edges=list(g.edges.values()),
    )
    write(f"{OUT}/{key}.json", document)

    def flat(x):
        return {
            k: json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v
            for k, v in x.items()
            if v is not None and v != ""
        }

    h = nx.DiGraph(
        **flat({k: v for k, v in document.items() if k not in ("nodes", "edges")})
    )
    for i, n in g.nodes(data=True):
        h.add_node(i, **flat(n))
    for a, b, e in g.edges(data=True):
        h.add_edge(a, b, **flat(e))
    write(f"{OUT}/{key}.graphml", "\n".join(nx.generate_graphml(h)) + "\n")
    return document


def links(key):
    return " · ".join(
        f"[{fmt.upper()}](../../{folder}/{key}.{fmt})"
        for folder, fmt in [
            (OUT, "json"),
            (OUT, "graphml"),
            (ART, "svg"),
            (ART, "pdf"),
            (ART, "html"),
        ]
    )


def report(c, g, doc, table):
    k = c["id"]

    def cite(r):
        return " ".join(
            f"[{i}]({doc['sources'][i]['url']})"
            for i in ([r] if isinstance(r, str) else r)
        )

    def prose(s):
        return re.sub(r"\[([A-Z]+)\]", lambda m: cite(m[1]), s)

    nodes = sorted(g.nodes.values(), key=lambda n: str(n["year"]))
    edges = sorted(g.edges.values(), key=lambda e: e["id"])

    def name(n):
        rid = n["inventory_release"]
        return f"[{n['name']}](../../dataset-cards/{rid}.md)" if rid else n["name"]

    def pair(e):
        return (
            g.nodes[e["source"]]["name"]
            + (" → " if e["directional"] else " ↔ ")
            + g.nodes[e["target"]]["name"]
        )

    result = (
        f"# {c['title']}\n\n[Comparative analysis](README.md) · " + links(k) + "\n\n"
    )
    result += (
        prose(c["history"])
        + "\n\n## Chronology\n\nDates denote the stated event. Edition names and paper dates do not establish release dates. Links on resource names open inventory cards where available.\n\n"
    )
    result += table(
        ["Year", "Event", "Resource", "Clinical or upstream source", "Evidence"],
        [
            [n["year"], n["event"], name(n), n["origin"], cite(n["references"])]
            for n in nodes
        ],
    )
    result += f"\n## Documented relationships\n\n![Relationship diagram](../../{ART}/{k}.svg)\n\nArrows indicate inputs, including selection filters and analytical task views. Lines without arrows are symmetric. Dashed lines identify open questions.\n\n"
    result += table(
        ["ID", "Resources", "Relation", "Evidence and limits", "Sources"],
        [
            [
                e["id"],
                pair(e),
                e["relation"].replace("_", " "),
                e["evidence"],
                cite(e["references"]),
            ]
            for e in edges
            if e["status"] == "confirmed"
        ],
    )
    result += "\n## Sample representation\n\n" + table(
        ["Resource", "Unit and contents", "Clinical observations", "Sources"],
        [
            [n["name"], n["sample"], n["observations"], cite(n["references"])]
            for n in nodes
        ],
    )
    result += "\n## Supervision and additional information\n\n" + table(
        ["Resource", "Targets or contextual information", "Sources"],
        [[n["name"], n["supervision"], cite(n["references"])] for n in nodes],
    )
    result += (
        "\n## Changes in learning objectives\n\nCapabilities are possible evaluation targets. No performance improvement is implied.\n\n"
        + table(
            [
                "Input → output",
                "Original objective",
                "Subsequent objective",
                "Capability",
                "Transformations",
                "Sources",
            ],
            [
                [
                    pair(e),
                    g.nodes[e["source"]]["objective"],
                    g.nodes[e["target"]]["objective"],
                    g.nodes[e["target"]]["capability"],
                    ", ".join(e["types"]),
                    cite(
                        dict.fromkeys(
                            g.nodes[e["source"]]["references"]
                            + e["references"]
                            + g.nodes[e["target"]]["references"]
                        )
                    ),
                ]
                for e in edges
                if e["types"]
            ],
        )
    )
    result += "\n## Unresolved relationships\n\n" + "".join(
        f"- {e['id']} · {pair(e)}. {e['evidence']} {cite(e['references'])}\n"
        for e in edges
        if e["status"] == "suspected"
    )
    result += "".join("- " + prose(q) + "\n" for q in c["questions"])
    result += "\n## Source register\n\n" + "".join(
        f"- {r} · [{v['title']}]({v['url']})\n" for r, v in doc["sources"].items()
    )
    write(f"{DOC}/{k}.md", result)


def build(tables, table):
    from evolution_plot import draw

    d = read(LEDGER)
    snapshot = read("data/verified/isic_overlap.json")
    for edge in d["edges"]:
        if "manifest_years" not in edge:
            continue
        hits = [
            m
            for m in snapshot["intersections"]
            if m["common"] and [m["left"][:4], m["right"][:4]] == edge["manifest_years"]
        ]
        assert hits
        edge["identifier_matches"] = hits
        edge["evidence"] += (
            " Exact matches by split — "
            + ", ".join(f"{m['left']} / {m['right']} ({m['common']:,})" for m in hits)
            + "."
        )
        for name in sorted({m[side] for m in hits for side in ("left", "right")}):
            manifest = snapshot["manifests"][name]
            d["sources"][name] = dict(
                title="ISIC classification manifest " + name,
                url=manifest["url"],
                sha256=manifest["sha256"],
            )
            edge["references"].append(name)
    g = graph(d, {r["release_id"] for r in tables["release"]})
    stats = {}
    for c in d["cases"] + [
        dict(id="all", title="Dataset Evolution Graph", members=list(g))
    ]:
        k = c["id"]
        h = g.copy()
        h.remove_nodes_from(set(g) - set(c["members"]) - set(c.get("inputs", {})))
        if k != "all":
            h.remove_edges_from(
                [(a, b) for a, b, e in h.edges(data=True) if e["case"] != k]
            )
        doc = export(h, d, k)
        stats[k] = summarize(h, d["taxonomy"])
        if k != "all":
            report(c, h, doc, table)
        draw(doc, [a for a in d["cases"] if k in ("all", a["id"])])
    write("analysis/evolution/statistics.json", stats)
    total = stats["all"]
    n = total["transformations"]
    ranked = sorted(total["counts"].items(), key=lambda x: -x[1])
    md = "# Dataset Evolution Graph\n\n" + links("all") + "\n\n"
    md += f"The {len(d['cases'])} case studies contain {len(g)} resources or task views, {total['confirmed']} confirmed relationships and {total['suspected']} candidate overlaps. Clinical independence is assessed separately from supervision. A new label, a fresh reading and a new patient encounter have different meanings.\n\n"
    for i, c in enumerate(d["cases"], 1):
        md += f"{i}. [{c['title']}]({c['id']}.md) · {links(c['id'])}\n"
    md += f"\n## Frequency of transformations\n\nThe denominator is **{n} distinct transformed targets**. Each target contributes at most once per category across all confirmed incoming edges. A target can contribute to several categories. Counts exclude standalone sources, selection-only links, redundant membership, overlaps and hypotheses. Multiple task views can belong to a single release.\n\n"
    keys = [c["id"] for c in d["cases"]]
    md += table(
        ["Transformation"]
        + [f"{k.upper()} (n={stats[k]['transformations']})" for k in keys]
        + ["Total", "Share", "Cases represented"],
        [
            [
                t,
                *[stats[k]["counts"][t] for k in keys],
                v,
                f"{v/n:.1%}",
                sum(stats[k]["counts"][t] > 0 for k in keys),
            ]
            for t, v in ranked
        ],
    )
    md += (
        "\n"
        + Path("scripts/evolution_methods.in").read_text("utf8").strip()
        + "\n\n## Operational definitions\n\n"
        + table(["Type", "Coding rule"], d["taxonomy"].items())
    )
    md += "\n[Reviewed ledger](../../data/verified/evolution.json) · [Event-level counts](../../analysis/evolution/statistics.json)\n"
    write(f"{DOC}/README.md", md)
