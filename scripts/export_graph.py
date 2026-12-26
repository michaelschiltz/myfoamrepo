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

# Colour by role (revised 2026-12-27). Three hues carry the vault's content: MOC
# hubs, argument notes and sources; they were checked (OKLab ΔE) to stay apart
# under protan, deutan and tritan colour-vision deficiency. An argument note's
# status is a step from light to dark in its one hue, because stub -> seed ->
# developed is a sequence, not a set of kinds. Everything that is
# infrastructure (reference notes, codebooks datasets) is a neutral, set well
# lighter or darker than the hues: a grey of a hue's own lightness collapses
# into that hue for colour-blind readers. Superseded notes, and notes with no
# status, are drawn as rings so that they cannot pass for a status.
# The Foam graph in VS Code uses the same roles (.vscode/settings.json).
SURFACE = "#f7f5f1"
COLOR = {  # by group
    "moc":        "#d95f02",   # hubs                                   orange
    "stub":       "#5fb595",   # argument notes, status stub            light teal
    "seed":       "#1b9e77",   # argument notes, status seed            teal
    "developed":  "#0b5e47",   # argument notes, status developed       dark teal
    "source":     "#7570b3",   # literature                             purple
    "reference":  "#cfc9be",   # archives, editions, tooling, tags.md   light neutral
    "database":   "#2f2c28",   # codebooks datasets (cylinder)          dark neutral
}
RING = {  # drawn hollow: fill = surface, border = this colour
    "superseded": "#8a857c",   # retired notes                          grey ring
    "default":    "#2f2c28",   # no recognised status                   dark dashed ring
}

def node_color(group):
    """vis-network colour for a group: a fill, or a ring for superseded/unknown."""
    if group in COLOR:
        return COLOR[group]
    border = RING["superseded"] if group == "superseded" else RING["default"]
    return {"background": SURFACE, "border": border,
            "highlight": {"background": SURFACE, "border": border}}

def _lum(hexcol):
    def ch(c):
        c = int(c, 16) / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(hexcol[i:i + 2]) for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def label_ink(fill):
    """Dark or white label, whichever contrasts more with the fill (DOT export)."""
    y = _lum(fill)
    return "#222222" if (y + 0.05) / (_lum("#222222") + 0.05) >= 1.05 / (y + 0.05) else "#ffffff"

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
               "color": node_color(v["group"]),
               "shape": "database" if v["group"] == "database" else "dot",
               **({"font": {"color": "#ffffff"}} if v["group"] == "database" else {}),
               **({"borderWidth": 2} if v["group"] not in COLOR else {}),
               **({"shapeProperties": {"borderDashes": [4, 3]}}
                  if v["group"] not in COLOR and v["group"] != "superseded" else {})}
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
        if v["group"] in COLOR:
            fill = COLOR[v["group"]]
            f.write(f'  "{k}" [fillcolor="{fill}", fontcolor="{label_ink(fill)}", shape={shape}];\n')
        else:  # superseded / no status: a ring on the surface colour
            border = RING["superseded"] if v["group"] == "superseded" else RING["default"]
            style = "" if v["group"] == "superseded" else ', style="filled,dashed"'
            f.write(f'  "{k}" [fillcolor="{SURFACE}", color="{border}", penwidth=2, '
                    f'fontcolor="#222222", shape={shape}{style}];\n')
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
  #tools{position:fixed;top:12px;right:12px;background:#fffef9;border:1px solid #ddd;border-radius:8px;
         padding:8px 10px;font-size:12px;line-height:1.8;box-shadow:0 1px 4px rgba(0,0,0,.08);width:260px}
  #tools input[type=text]{width:100%;box-sizing:border-box;font-size:12px;padding:3px 5px}
</style></head><body>
<div id="legend"><h1>Knowledge graph</h1>
  <div><span class="dot" style="background:#d95f02"></span>MOC hub</div>
  <div><span class="dot" style="background:#0b5e47"></span>argument note, developed</div>
  <div><span class="dot" style="background:#1b9e77"></span>argument note, seed</div>
  <div><span class="dot" style="background:#5fb595"></span>argument note, stub</div>
  <div><span class="dot" style="background:#f7f5f1;border:2px solid #8a857c;width:6px;height:6px"></span>superseded</div>
  <div><span class="dot" style="background:#f7f5f1;border:2px dashed #2f2c28;width:6px;height:6px"></span>no status</div>
  <div><span class="dot" style="background:#7570b3"></span>source (literature)</div>
  <div><span class="dot" style="background:#cfc9be"></span>reference (archives, editions, tooling)</div>
  <div><span class="sq" style="background:#2f2c28"></span>codebooks dataset (arrow = note → data)</div>
  <div style="margin-top:6px;font-size:11px;color:#777;max-width:230px">Three hues for content, checked for colour-vision deficiency; neutrals for infrastructure; darker teal = further developed.</div>
</div>
<div id="net"></div>
<div id="tools">
  <input id="find" type="text" list="ids" placeholder="Find a note, then Enter">
  <datalist id="ids"></datalist>
  <label><input id="hubs" type="checkbox"> show links to the project hubs</label><br>
  <span style="color:#777">Click a note to isolate its neighbours; click the background to clear. Labels appear as you zoom in.</span>
</div>
<div id="status">Laying out the graph…</div>
<script>
const data = __DATA__;
// The physics runs once, to lay the graph out, and is then switched off.
// Left running (as before 2026-12-09), barnesHut on ~700 nodes and ~7,000
// edges never settles: the page keeps simulating and looks stuck in a loop,
// worst in light renderers such as VSCode's built-in browser. A fixed seed
// gives the same layout on every opening; straight edges keep it fast.
//
// Decluttering (2026-12-09). The project hub links to nearly every note and
// tags.md to many, so their edges collapse the layout into one ball: they are
// left out of the physics and hidden until asked for. Labels scale with a
// node's degree and are drawn only above a screen size, so the overview
// shows the MOCs and the rest appear on zooming in.
const HUBS = new Set(["MOC - HistorEE", "tags"]);
const status = document.getElementById("status");
const baseColor = {};
const baseFont = {};  // datasets carry their label inside a dark cylinder, in white
data.nodes.forEach(n => { baseColor[n.id] = n.color; baseFont[n.id] = (n.font && n.font.color) || "#222"; });
const nodes = new vis.DataSet(data.nodes);
const edges = new vis.DataSet(data.edges.map((e, i) => {
  const hub = HUBS.has(e.from) || HUBS.has(e.to);
  return {...e, id: i, arrows: "to", hidden: hub, physics: !hub, hub: hub};
}));
const network = new vis.Network(document.getElementById("net"), {nodes, edges}, {
  layout:{randomSeed:7, improvedLayout:false},
  nodes:{shape:"dot", font:{size:14, face:"Helvetica"},
         scaling:{min:6, max:34, label:{enabled:true, min:11, max:30, drawThreshold:9, maxVisible:30}}},
  edges:{color:{color:"#d8d2c7", highlight:"#5c5c5c"}, width:0.5, smooth:false},
  physics:{barnesHut:{gravitationalConstant:-26000, centralGravity:0.15, springLength:220,
                      springConstant:0.02, avoidOverlap:0.4},
           minVelocity:0.75, stabilization:{iterations:500, updateInterval:25}},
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

// Hub links on demand.
document.getElementById("hubs").addEventListener("change", ev => {
  edges.update(edges.get({filter: e => e.hub}).map(e => ({id: e.id, hidden: !ev.target.checked})));
});

// Click a note: keep it and its neighbours in colour, grey the rest.
function isolate(id) {
  const keep = new Set(network.getConnectedNodes(id)); keep.add(id);
  nodes.update(data.nodes.map(n => ({id: n.id,
    color: keep.has(n.id) ? baseColor[n.id] : "#e4e0d8",
    font: {color: keep.has(n.id) ? baseFont[n.id] : "#c8c2b8"}})));
}
function clearIsolation() {
  nodes.update(data.nodes.map(n => ({id: n.id, color: baseColor[n.id], font: {color: baseFont[n.id]}})));
}
network.on("click", p => { p.nodes.length ? isolate(p.nodes[0]) : clearIsolation(); });

// Find a note by name.
const list = document.getElementById("ids");
data.nodes.map(n => n.id).sort().forEach(id => {
  const o = document.createElement("option"); o.value = id; list.appendChild(o);
});
document.getElementById("find").addEventListener("keydown", ev => {
  if (ev.key !== "Enter") return;
  const id = ev.target.value.trim();
  if (!nodes.get(id)) { status.textContent = "No note named \u201c" + id + "\u201d"; return; }
  network.selectNodes([id]); isolate(id);
  network.focus(id, {scale: 1.1, animation: {duration: 600}});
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
