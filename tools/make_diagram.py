#!/usr/bin/env python3
"""Draw the AIPE design-flow block diagram as one self-contained SVG.

The picture is described by the DATA block below; the drawing code does not
know any capability by name. Run:  python make_diagram.py OUT.svg
"""
import sys
from xml.sax.saxutils import escape

# ----------------------------------------------------------------- DATA ----
FRAME = {
    "title": "AIPE Workflows",
    "note": "runs the steps as one checkpointed task graph, with verification gates",
}
# One column per step of the flow, in order. "on" is what the step draws on:
# kind "data" = an AIPE open data repository, kind "engine" = an external
# open-source program the step drives.
STEPS = [
    {"name": "Electrical Design", "does": "stresses, waveforms",
     "on": {"kind": "engine", "name": ["ngspice"], "does": "circuit simulation"}},
    {"name": "Magnetics Design", "does": "transformer, inductor",
     "on": {"kind": "data", "name": ["Magnetics", "Database"], "does": "materials, cores"}},
    {"name": "Thermal Design", "does": "temperatures, cooling",
     "on": {"kind": "data", "name": ["Semiconductor", "Database"], "does": "devices, losses"}},
    {"name": "Field Simulation", "does": "finite-element check",
     "on": {"kind": "engine", "name": ["Gmsh · Elmer"], "does": "mesh, field solver"}},
    {"name": "CAD Agent", "does": "3D geometry",
     "on": {"kind": "engine", "name": ["FreeCAD"], "does": "solid modelling"}},
    {"name": "PCB Agent", "does": "boards, rule checks",
     "on": {"kind": "engine", "name": ["KiCad"], "does": "schematic, layout"}},
]
SHARED = {
    "title": "Shared by every step",
    "items": [
        {"name": "Core", "does": "schemas, units, evidence"},
        {"name": "Registry", "does": "index, verified starts"},
        {"name": "Simulation Skills", "does": "simulation procedures"},
    ],
}
LEGEND = [("tool", "AIPE tool"), ("data", "AIPE open data"), ("engine", "open-source engine it drives")]

# --------------------------------------------------------------- COLOURS ---
LIGHT = dict(panel="#f6f8fa", panel_line="#d1d9e0", ink="#1f2328", muted="#59636e",
             tool="#ffffff", tool_line="#0969da", accent="#0969da",
             data="#ddf4ff", data_line="#54aeff",
             engine="#f6f8fa", engine_line="#818b98",
             slab="#ffffff", slab_line="#d1d9e0", wire="#59636e")
DARK = dict(panel="#151b23", panel_line="#3d444d", ink="#f0f6fc", muted="#9198a1",
            tool="#0d1117", tool_line="#4493f8", accent="#4493f8",
            data="#0c2d6b", data_line="#1f6feb",
            engine="#151b23", engine_line="#656c76",
            slab="#0d1117", slab_line="#3d444d", wire="#9198a1")

# ---------------------------------------------------------------- LAYOUT ---
W = 1040
MARGIN = 12           # outside the panels
PAD = 24              # inside a panel
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"


def build():
    n = len(STEPS)
    x0, x1 = MARGIN + PAD, W - MARGIN - PAD
    gap = 24.0
    bw = (x1 - x0 - gap * (n - 1)) / n
    xs = [x0 + i * (bw + gap) for i in range(n)]

    y_frame = MARGIN
    y_head = y_frame + 34            # baseline of the frame title
    y_tool = y_frame + 58
    h_tool = 72
    y_on = y_tool + h_tool + 30
    h_on = 60
    y_leg = y_on + h_on + 30         # baseline of the legend
    y_frame_end = y_leg + 18
    y_shared = y_frame_end + 14
    y_slab = y_shared + 44
    h_slab = 46
    y_shared_end = y_slab + h_slab + PAD - 4
    H = y_shared_end + MARGIN

    o = []
    a = o.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" width="{W}" height="{H:.0f}" '
      f'role="img" aria-labelledby="t d" font-family="{FONT}">')
    a('<title id="t">AIPE design flow</title>')
    steps = ", ".join(s["name"] for s in STEPS)
    a(f'<desc id="d">{escape(FRAME["title"])} {escape(FRAME["note"])}: {escape(steps)}. '
      f'{escape(SHARED["title"])}: {escape(", ".join(i["name"] for i in SHARED["items"]))}.</desc>')

    # colours: light by default, dark when the viewer prefers it
    def css(c):
        return "".join(f".{k.replace('_', '-')}{{{v}}}" for k, v in {
            "panel": f"fill:{c['panel']};stroke:{c['panel_line']}",
            "ink": f"fill:{c['ink']}", "muted": f"fill:{c['muted']}", "accent": f"fill:{c['accent']}",
            "tool": f"fill:{c['tool']};stroke:{c['tool_line']}",
            "data": f"fill:{c['data']};stroke:{c['data_line']}",
            "engine": f"fill:{c['engine']};stroke:{c['engine_line']}",
            "slab": f"fill:{c['slab']};stroke:{c['slab_line']}",
            "wire": f"stroke:{c['wire']}", "head": f"fill:{c['wire']}",
        }.items())
    a(f'<style>{css(LIGHT)}@media (prefers-color-scheme: dark){{{css(DARK)}}}'
      'text{text-anchor:middle}.l{text-anchor:start}.r{text-anchor:end}'
      '.h{font-size:17px;font-weight:600}.n{font-size:14px;font-weight:600}'
      '.s{font-size:12px}.k{font-size:11px;font-weight:600;letter-spacing:.08em}'
      '.num{font-size:11px;font-weight:600}'
      'rect{stroke-width:1.25}.wire{stroke-width:1.5;fill:none}.engine{stroke-dasharray:4 3}</style>')

    # --- the Workflows frame
    a(f'<rect class="panel" x="{MARGIN}" y="{y_frame}" width="{W - 2 * MARGIN}" '
      f'height="{y_frame_end - y_frame}" rx="12"/>')
    a(f'<text class="h ink l" x="{x0}" y="{y_head}">{escape(FRAME["title"])}</text>')
    a(f'<text class="s muted r" x="{x1}" y="{y_head}">{escape(FRAME["note"])}</text>')

    for i, s in enumerate(STEPS):
        x, cx = xs[i], xs[i] + bw / 2
        # connector from the step down to what it draws on
        a(f'<line class="wire" x1="{cx:.1f}" y1="{y_tool + h_tool}" x2="{cx:.1f}" y2="{y_on}"/>')
        # the step
        a(f'<rect class="tool" x="{x:.1f}" y="{y_tool}" width="{bw:.1f}" height="{h_tool}" rx="8"/>')
        a(f'<text class="num accent l" x="{x + 11:.1f}" y="{y_tool + 19}">{i + 1}</text>')
        a(f'<text class="n ink" x="{cx:.1f}" y="{y_tool + 38}">{escape(s["name"])}</text>')
        a(f'<text class="s muted" x="{cx:.1f}" y="{y_tool + 56}">{escape(s["does"])}</text>')
        # arrow to the next step
        if i < n - 1:
            ax0, ax1, ay = x + bw + 4, xs[i + 1] - 4, y_tool + h_tool / 2
            a(f'<line class="wire" x1="{ax0:.1f}" y1="{ay}" x2="{ax1 - 6:.1f}" y2="{ay}"/>')
            a(f'<path class="head" d="M{ax1:.1f} {ay} l-8 -4.5 v9 z"/>')
        # what it draws on
        on = s["on"]
        rx = 22 if on["kind"] == "data" else 8
        a(f'<rect class="{on["kind"]}" x="{x:.1f}" y="{y_on}" width="{bw:.1f}" height="{h_on}" rx="{rx}"/>')
        lines = on["name"]
        block = len(lines) * 16 + 15
        ty = y_on + (h_on - block) / 2 + 13
        for ln in lines:
            a(f'<text class="s ink" style="font-weight:600" x="{cx:.1f}" y="{ty:.1f}">{escape(ln)}</text>')
            ty += 16
        a(f'<text class="s muted" style="font-size:11px" x="{cx:.1f}" y="{ty:.1f}">{escape(on["does"])}</text>')

    # --- legend, right-aligned inside the frame
    lx = x1
    for kind, label in reversed(LEGEND):
        w_text = len(label) * 5.5
        lx -= w_text
        a(f'<text class="s muted l" style="font-size:11px" x="{lx:.1f}" y="{y_leg}">{escape(label)}</text>')
        lx -= 24
        rx = 6 if kind == "data" else 3
        a(f'<rect class="{kind}" x="{lx:.1f}" y="{y_leg - 10}" width="18" height="12" rx="{rx}"/>')
        lx -= 18

    # --- shared foundation
    a(f'<rect class="panel" x="{MARGIN}" y="{y_shared}" width="{W - 2 * MARGIN}" '
      f'height="{y_shared_end - y_shared}" rx="12"/>')
    a(f'<text class="k muted l" x="{x0}" y="{y_shared + 27}">{escape(SHARED["title"].upper())}</text>')
    m = len(SHARED["items"])
    sw = (x1 - x0 - gap * (m - 1)) / m
    for j, it in enumerate(SHARED["items"]):
        sx = x0 + j * (sw + gap)
        a(f'<rect class="slab" x="{sx:.1f}" y="{y_slab}" width="{sw:.1f}" height="{h_slab}" rx="8"/>')
        a(f'<text x="{sx + sw / 2:.1f}" y="{y_slab + 28}"><tspan class="n ink">{escape(it["name"])}</tspan>'
          f'<tspan class="s muted" dx="10">{escape(it["does"])}</tspan></text>')
    a('</svg>')
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "aipe-design-flow.svg"
    with open(out, "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote", out)
