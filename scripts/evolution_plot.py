"""Render identical layouts for offline exploration and vector publication."""

import io, json
from pathlib import Path
from pipeline import write

# Bend coordinates are in grid units, independent of event dates.
BENDS = {
    ("neuro724", "neuro727"): [(0, 0.58), (2, 0.58)],
    ("nih8", "79"): [(3, -0.43), (1.4, -0.43)],
    ("nih8", "chexmask"): [(2.5, 0.5), (1.41, 0.5), (1.41, 1.39), (1, 1.39)],
    ("cx", "130"): [(2, 4.31), (0, 4.31)],
    ("plus", "132"): [(3.405, 2), (3.405, 4)],
    ("jpg", "chexmask"): [(0.6, 3.5), (0.6, 2.5), (1, 2.5)],
    ("cx", "egd"): [(-0.46, 0), (-0.46, 2)],
    ("cx", "ref"): [(0, -0.43), (2, -0.43)],
    ("egd", "ref"): [(1, 2.32), (2.45, 2.32), (2.45, 0)],
    ("c80", "ins"): [(0, -0.43), (2, -0.43)],
    ("c80", "esc"): [(-0.46, 0), (-0.46, 2)],
}
COLORS = {"input": "#096e69", "shared": "#53617c", "candidate": "#af5412"}


def draw(doc, cases):
    import matplotlib as mpl
    import matplotlib.pyplot as plt

    key = doc["scope"]
    base = "assets/figures/evolution/" + key
    with mpl.rc_context(
        {
            "svg.hashsalt": "meddataevo-" + key,
            "svg.fonttype": "none",
            "font.family": "DejaVu Sans",
            "pdf.fonttype": 42,
        }
    ):
        heights = [
            12.9 if c["id"] in ("chest", "ct", "abdomen", "brain") else 7.25
            for c in cases
        ]
        fig, axes = plt.subplots(
            len(cases),
            1,
            figsize=(12, sum(heights)),
            squeeze=False,
            gridspec_kw={"height_ratios": heights},
        )
        fig.subplots_adjust(left=0, right=1, top=1, bottom=0, hspace=0)
        for ax, c in zip(axes[:, 0], cases):
            panel(ax, doc, c)
        pdf = io.BytesIO()
        fig.savefig(pdf, format="pdf", metadata={"CreationDate": None, "ModDate": None})
        svg = io.StringIO()
        fig.savefig(svg, format="svg", metadata={"Date": None})
        plt.close(fig)
    img = "\n".join(l.rstrip() for l in svg.getvalue().splitlines()) + "\n"
    write(base + ".svg", img)
    Path(base + ".pdf").write_bytes(pdf.getvalue())
    template = Path("scripts/evolution_html.in").read_text("utf8")
    write(
        base + ".html",
        template.replace("@IMAGE@", img[img.index("<svg") :]).replace(
            "@DATA@", json.dumps(doc, ensure_ascii=False).replace("<", r"\u003c")
        ),
    )


def panel(ax, d, c):
    from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

    ax.set_xlim(
        -0.63, 3.55 if c["id"] in ("isic", "chest", "ct", "abdomen", "brain") else 2.55
    )
    top = -1 if c["id"] in ("chest", "ct", "abdomen", "brain") else 0
    bottom = 4 if c["id"] in ("chest", "ct", "abdomen", "brain") else 2
    ax.set_ylim(bottom + 0.61, top - 1.03)
    ax.axis("off")
    ink = "#172e45"

    def label(x, y, s, size=9, color=ink, **kw):
        return ax.text(x, y, s, fontsize=size, color=color, va="center", **kw)

    label(-0.48, top - 0.83, c["title"], 17, weight="bold")
    label(-0.48, top - 0.62, "→   Documented input", 10, COLORS["input"])
    label(0.41, top - 0.62, "—   Shared material", 10, COLORS["shared"])
    label(1.25, top - 0.62, "- -   Suspected overlap", 10, COLORS["candidate"])
    nodes = {n["id"]: n for n in d["nodes"] if n["case"] == c["id"]}
    for n in d["nodes"]:
        if n["id"] in c.get("inputs", {}):
            nodes[n["id"]] = dict(n, position=c["inputs"][n["id"]])
    for i, n in nodes.items():
        tag = ("copy-" if d["scope"] == "all" and i in c.get("inputs", {}) else "") + i
        x, y = n["position"]
        p = FancyBboxPatch(
            (x - 0.335, y - 0.196),
            0.67,
            0.392,
            boxstyle="round,pad=0.012,rounding_size=0.04",
            facecolor="#edf5f6",
            edgecolor="#9dbdc2",
            lw=1,
            gid="node-" + tag,
        )
        ax.add_patch(p)
        label(
            x,
            y - 0.046,
            n["name"],
            10.4,
            ha="center",
            weight="bold",
            gid="title-" + tag,
        )
        label(
            x,
            y + 0.093,
            str(n["year"]) + "   /   " + ", ".join(n["references"]),
            8.6,
            "#386069",
            ha="center",
            gid="date-" + tag,
        )
    from matplotlib.path import Path as MPath

    for e in d["edges"]:
        if e["case"] != c["id"]:
            continue
        a, b = e["source"], e["target"]
        kind = (
            "candidate"
            if e["status"] == "suspected"
            else "input" if e["directional"] else "shared"
        )
        color = COLORS[kind]
        pts = [nodes[a]["position"], *BENDS.get((a, b), []), nodes[b]["position"]]

        def trim(p, q):
            dx, dy = q[0] - p[0], q[1] - p[1]
            t = 1 / max(abs(dx) / 0.36, abs(dy) / 0.23)
            return p[0] + dx * t, p[1] + dy * t

        pts[0], pts[-1] = trim(pts[0], pts[1]), trim(pts[-1], pts[-2])
        arrow = FancyArrowPatch(
            path=MPath(pts),
            arrowstyle="-|>" if e["directional"] else "-",
            mutation_scale=13,
            color=color,
            lw=1.55,
            linestyle="--" if kind == "candidate" else "-",
            gid="edge-" + e["id"],
        )
        ax.add_patch(arrow)
        p, q = max(
            zip(pts, pts[1:]), key=lambda t: sum((x - y) ** 2 for x, y in zip(*t))
        )
        x, y = [(i + j) / 2 for i, j in zip(p, q)]
        if (a, b) == ("jpg", "chexmask"):
            x, y = 0.6, 2.72
        if (a, b) == ("c80", "t50"):
            x, y = 0.39, 0.33
        if (a, b) == ("seg", "t45"):
            x, y = 0.39, 0.68
        if (a, b) == ("egd", "ref"):
            x, y = 2.45, 1.05
        label(
            x,
            y,
            e["id"],
            8.6,
            color,
            ha="center",
            weight="bold",
            gid="tag-" + e["id"],
            bbox=dict(fc="white", ec="none", pad=1.4),
        )
    label(
        -0.48,
        bottom + 0.43,
        "MedDataEvo    /    Letters identify sources. Edge IDs refer to the case report. Positions do not encode time.",
        9,
        "#53617c",
    )
