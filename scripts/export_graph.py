#!/usr/bin/env python3
"""
Export the Foam vault's wikilink graph to portable formats.

Outputs (into ./graph/):
  - graph.json  : node-link data (nodes typed by frontmatter, edges from [[wikilinks]])
  - graph.dot   : Graphviz DOT (open in Gephi/Graphviz/Cytoscape, or `dot -Tsvg`)
  - graph.html  : self-contained interactive graph (vis-network from CDN) — GitHub-Pages ready
  - stats.md    : the vault's counts (notes by type and status, MOCs, database links),
                  so that no other document has to restate them by hand

Pure standard library. No pip install required.
Run from the repo root:  python3 scripts/export_graph.py
"""

import os, re, glob, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "graph")
os.makedirs(OUT, exist_ok=True)

SRC_GLOBS = ["notes/*.md", "mocs/*.md", "tags.md"]
WIKILINK = re.compile(r"\[\[([^\]|]+?)(?:\|[^\]]*)?\]\]")
REFDEF = re.compile(r"^\[[^\]]+\]:\s")          # skip Foam's link-reference-definition footer
FM_TYPE = re.compile(r"^type:\s*(\w+)", re.M)
FM_STATUS = re.compile(r"^status:\s*(\w+)", re.M)
FM_DB = re.compile(r"^database:\s*(.+)$", re.M)   # optional link(s) to HistorEE_codebooks datasets

COLOR = {  # ColorBrewer Dark2 (colourblind-friendly qualitative scheme), by type / status
    "moc":        "#d95f02",   # hubs                    Dark2-2 orange
    "source":     "#7570b3",   # literature nodes        Dark2-3 purple
    "reference":  "#66a61e",   # meta (tags.md)          Dark2-5 green
    "developed":  "#1b9e77",   # mature notes            Dark2-1 teal
    "seed":       "#e6ab02",   # seeded notes            Dark2-6 gold
    "stub":       "#666666",   # concept stubs           Dark2-8 grey
    "database":   "#a6761d",   # codebooks datasets      Dark2-7 brown
    "default":    "#1b9e77",   # fallback                Dark2-1 teal
}

def classify(text, ntype):
    if ntype == "moc":
        return "moc"
    if ntype == "reference":
        return "reference"
    if ntype == "source":
        return "source"
    m = FM_STATUS.search(text)
    return m.group(1) if m else "default"

def scannable(text):
    """The document with Foam's link-reference-definition footer lines blanked."""
    return "\n".join("" if REFDEF.match(l) else l for l in text.split("\n"))


def wikilink_targets(text):
    """Yield every wikilink target in the document, whitespace-normalised.

    Scanned per paragraph rather than per line: this vault hard-wraps, and a
    link broken across a newline is invisible to a line-oriented scan — so the
    edge was silently missing from the graph rather than drawn wrongly. The
    paragraph is the unit because a link can cross a newline and cannot cross a
    blank line. Mirrors the same function in `validate_vault.py`; the two must
    agree, or the validator will pass links the graph does not draw.
    """
    for block in re.split(r"\n[ \t]*\n", scannable(text)):
        for m in WIKILINK.finditer(block):
            yield " ".join(m.group(1).split())


nodes, edges = {}, []
for pat in SRC_GLOBS:
    for path in sorted(glob.glob(os.path.join(ROOT, pat))):
        base = os.path.splitext(os.path.basename(path))[0]
        text = open(path, encoding="utf-8").read()
        ntype = (FM_TYPE.search(text) or [None, "permanent"])[1] if FM_TYPE.search(text) else "permanent"
        nodes[base] = {"id": base, "type": ntype, "group": classify(text, ntype)}

for pat in SRC_GLOBS:
    for path in sorted(glob.glob(os.path.join(ROOT, pat))):
        base = os.path.splitext(os.path.basename(path))[0]
        for tgt in wikilink_targets(open(path, encoding="utf-8").read()):
            # case-insensitive resolve to an existing node
            if tgt not in nodes:
                hit = next((k for k in nodes if k.lower() == tgt.lower()), None)
                if hit:
                    tgt = hit
            if tgt in nodes and tgt != base:
                edges.append((base, tgt))

# ---- database links: notes -> HistorEE_codebooks datasets, directed toward the DB
def parse_db(text):
    m = FM_DB.search(text)
    if not m:
        return []
    raw = m.group(1).strip().strip("[]")
    return [t.strip().strip('"\'') for t in raw.split(",") if t.strip()]

for pat in SRC_GLOBS:
    for path in sorted(glob.glob(os.path.join(ROOT, pat))):
        base = os.path.splitext(os.path.basename(path))[0]
        for ds in parse_db(open(path, encoding="utf-8").read()):
            if ds not in nodes:
                nodes[ds] = {"id": ds, "type": "database", "group": "database"}
            edges.append((base, ds))

# degree for sizing
deg = {n: 0 for n in nodes}
for a, b in edges:
    deg[a] += 1; deg[b] += 1

data = {
    "nodes": [{**v, "label": k, "value": deg[k] + 1,
               "color": COLOR.get(v["group"], COLOR["default"]),
               "shape": "database" if v["group"] == "database" else "dot"}
              for k, v in nodes.items()],
    "edges": [{"from": a, "to": b} for a, b in sorted(set(edges))],
}

# ---- graph.json
json.dump(data, open(os.path.join(OUT, "graph.json"), "w"), indent=2, ensure_ascii=False)

# ---- graph.dot
with open(os.path.join(OUT, "graph.dot"), "w", encoding="utf-8") as f:
    f.write("digraph vault {\n  graph [overlap=false, splines=true];\n")
    f.write('  node [style=filled, fontname="Helvetica", shape=ellipse];\n')
    for k, v in nodes.items():
        shape = "cylinder" if v["group"] == "database" else "ellipse"
        f.write(f'  "{k}" [fillcolor="{COLOR.get(v["group"], COLOR["default"])}", fontcolor=white, shape={shape}];\n')
    for a, b in sorted(set(edges)):
        f.write(f'  "{a}" -> "{b}";\n')
    f.write("}\n")

# ---- graph.html (self-contained, interactive)
html = """<!doctype html><html><head><meta charset="utf-8">
<title>Clearing and Settling the Realm — knowledge graph</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/vis-network/9.1.9/dist/vis-network.min.js"></script>
<style>
  html,body{margin:0;height:100%;background:#f7f5f1;font-family:Helvetica,Arial,sans-serif}
  #net{width:100%;height:100vh}
  #legend{position:fixed;top:12px;left:12px;background:#fffef9;border:1px solid #ddd;
          border-radius:8px;padding:10px 12px;font-size:13px;line-height:1.6;box-shadow:0 1px 4px rgba(0,0,0,.08)}
  .dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;vertical-align:middle}
  .sq{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:6px;vertical-align:middle}
  h1{font-size:14px;margin:0 0 6px}
  #status{position:fixed;bottom:12px;left:12px;background:#fffef9;border:1px solid #ddd;
          border-radius:6px;padding:4px 10px;font-size:12px;color:#555}
</style></head><body>
<div id="legend"><h1>Knowledge graph</h1>
  <div><span class="dot" style="background:#d95f02"></span>MOC hub</div>
  <div><span class="dot" style="background:#1b9e77"></span>note (developed)</div>
  <div><span class="dot" style="background:#e6ab02"></span>note (seed)</div>
  <div><span class="dot" style="background:#666666"></span>concept stub</div>
  <div><span class="dot" style="background:#7570b3"></span>source</div>
  <div><span class="dot" style="background:#66a61e"></span>reference</div>
  <div><span class="sq" style="background:#a6761d"></span>codebooks dataset (arrow = note → data)</div>
  <div style="margin-top:6px;font-size:11px;color:#777">ColorBrewer Dark2 · colourblind-safe</div>
</div>
<div id="net"></div>
<div id="status">Laying out the graph…</div>
<script>
const data = __DATA__;
const nodes = new vis.DataSet(data.nodes);
const edges = new vis.DataSet(data.edges.map(e => ({...e, arrows:"to"})));
// The physics runs once, to lay the graph out, and is then switched off.
// Left running (as before 2026-12-09), barnesHut on ~700 nodes and ~7,000
// edges never settles: the page keeps simulating and looks stuck in a loop,
// worst in light renderers such as VSCode's built-in browser. A fixed seed
// gives the same layout on every opening; straight edges keep it fast.
const status = document.getElementById("status");
const network = new vis.Network(document.getElementById("net"), {nodes, edges}, {
  layout:{randomSeed:7, improvedLayout:false},
  nodes:{shape:"dot", scaling:{min:6,max:34}, font:{size:14, face:"Helvetica"}},
  edges:{color:{color:"#c9c2b6", highlight:"#d95f02"}, width:0.6, smooth:false},
  physics:{barnesHut:{gravitationalConstant:-9000, springLength:130, springConstant:0.03},
           minVelocity:0.75, stabilization:{iterations:400, updateInterval:25}},
  interaction:{hover:true, tooltipDelay:120, hideEdgesOnDrag:true}
});
network.on("stabilizationProgress", p => {
  status.textContent = "Laying out the graph… " + Math.round(100 * p.iterations / p.total) + "%";
});
network.once("stabilizationIterationsDone", () => {
  network.setOptions({physics:false});
  network.fit();
  status.textContent = nodes.length + " notes · " + edges.length + " links · layout fixed";
});
</script></body></html>"""
html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False))
open(os.path.join(OUT, "graph.html"), "w", encoding="utf-8").write(html)

# ---- stats.md
# Counts that other documents (HistorEE_codebooks ONBOARDING.md, partner briefings)
# used to restate by hand, and which went stale within weeks: ONBOARDING said "some
# 540" notes on 2026-12-02, when there were 680. They are generated here, with the
# graph, so the pre-commit hook and CI keep them current and make_blind_bundle.py
# regenerates them from a scrubbed note set exactly as it does graph.html. Totals
# only, never per-session counts: a bundle must not say how much was withheld.
def _rows_table(headers, rows):
    widths = [max(len(str(r[i])) for r in [headers] + rows) for i in range(len(headers))]
    line = lambda r: "| " + " | ".join(str(c).ljust(w) if i == 0 else str(c).rjust(w)
                                       for i, (c, w) in enumerate(zip(r, widths))) + " |"
    sep = "|" + "|".join("-" * (w + 2) if i == 0 else "-" * (w + 1) + ":"
                         for i, w in enumerate(widths)) + "|"
    return [line(headers), sep] + [line(r) for r in rows]

TYPE_GLOSS = {"permanent": "arguments", "reference": "archives, editions, tooling",
              "source": "literature", "moc": "hub"}
by_type, by_status, by_db, n_db = {}, {}, {}, 0
note_paths = sorted(glob.glob(os.path.join(ROOT, "notes", "*.md")))
for path in note_paths:
    text = open(path, encoding="utf-8").read()
    m = FM_TYPE.search(text)
    t = m.group(1) if m else "permanent"
    by_type[t] = by_type.get(t, 0) + 1
    if t == "permanent":
        st = (FM_STATUS.search(text) or [None, "none"])[1] if FM_STATUS.search(text) else "none"
        by_status[st] = by_status.get(st, 0) + 1
for path in note_paths + sorted(glob.glob(os.path.join(ROOT, "mocs", "*.md"))):
    dss = parse_db(open(path, encoding="utf-8").read())
    if dss:
        n_db += 1
    for ds in dss:
        by_db[ds] = by_db.get(ds, 0) + 1
n_mocs = len(glob.glob(os.path.join(ROOT, "mocs", "*.md")))

order = ["permanent", "reference", "source"]
types_sorted = [t for t in order if t in by_type] + sorted(t for t in by_type if t not in order)
st_order = ["developed", "seed", "stub"]
status_sorted = [x for x in st_order if x in by_status] + sorted(x for x in by_status if x not in st_order)

md = ["# Vault statistics", "",
      "> **Generated file.** Written by `scripts/export_graph.py` together with the graph, "
      "on every commit (pre-commit hook) and every push (CI). Do not edit by hand. Other "
      "documents point here rather than restating these figures.", "",
      "## Notes", ""]
md += _rows_table(["", "count"],
                  [["Notes in `notes/`", len(note_paths)]]
                  + [[f"of which `{t}` ({TYPE_GLOSS[t]})" if t in TYPE_GLOSS else f"of which `{t}`", by_type[t]]
                     for t in types_sorted]
                  + [["Maps of Content in `mocs/`", n_mocs]])
md += ["", "## `permanent` notes by status", ""]
md += _rows_table(["status", "count"], [[f"`{x}`", by_status[x]] for x in status_sorted])
md += ["", "## Links to the codebooks (`database:`)", ""]
md += _rows_table(["dataset", "notes"],
                  [[f"`{d}`", by_db[d]] for d in sorted(by_db)]
                  + [["Notes and MOCs with a `database:` field", n_db]])
md.append("")
open(os.path.join(OUT, "stats.md"), "w", encoding="utf-8", newline="\n").write("\n".join(md))

db_links = [(a, b) for a, b in set(edges) if nodes.get(b, {}).get("group") == "database"]
print(f"nodes: {len(nodes)}  edges: {len(set(edges))}  database-links: {len(db_links)}")
print("wrote graph/graph.json, graph/graph.dot, graph/graph.html, graph/stats.md")
top = sorted(deg.items(), key=lambda x: -x[1])[:6]
print("most-connected:", ", ".join(f"{k} ({d})" for k, d in top))
