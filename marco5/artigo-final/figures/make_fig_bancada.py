"""Bench layout figure (fig_bancada) as a FigCraft script.

    python make_fig_bancada.py bancada.json
    figcraft-cli run bancada.json --out fig_bancada.figcraft
    figcraft-cli export fig_bancada.figcraft --out fig_bancada.pdf

The labels are in Portuguese because the figure goes into the Portuguese article.
The drawing is not to scale; the distances come from the tape measurements of each layout.
"""
import json
import sys

FONT = "Liberation Sans"
TXT = "#222B36"
MUTED = "#5B6670"
STYLE = {
    "car": ("#DCE6F2", "#003A70"),
    "relay": ("#F9DCDC", "#DA291C"),
    "key": ("#FFF2CC", "#B8860B"),
}
W, H = 985, 580
BW, BH = 132, 62
GAP = 72                       # 12 cm gaps
steps = [{"command": "frame.create",
          "params": {"x": 0, "y": 0, "width": W, "height": H, "name": "fig_bancada", "props": {"fill": "#FFFFFF"}}}]
P = 2  # id of the frame in a new document


def text(s, x, y, size=30, width=None, weight=400, color=TXT, align="left"):
    props = {"fontFamily": FONT, "fontSize": size, "fontWeight": weight, "fill": color, "textAlign": align}
    p = {"text": s, "x": x, "y": y, "parent": P, "props": props}
    if width:
        p["width"] = width
    steps.append({"command": "text.create", "params": p})


def box(label, kind, x, y):
    fill, stroke = STYLE[kind]
    steps.append({"command": "shape.rectangle", "params": {
        "x": x, "y": y, "width": BW, "height": BH, "parent": P,
        "props": {"fill": fill, "stroke": stroke, "strokeWeight": 3, "cornerRadius": 10}}})
    text(label, x, y + 15, size=28, width=BW, weight=700, align="center")


def hline(x0, x1, y, color=TXT, weight=2.5, dashes=None):
    props = {"stroke": color, "strokeWeight": weight}
    if dashes:
        props["dashes"] = dashes
    steps.append({"command": "shape.line", "params": {"x": x0, "y": y, "width": x1 - x0, "parent": P, "props": props}})


def vtick(x, y, h=16, color=MUTED):
    steps.append({"command": "vector.create", "params": {
        "points": [[x, y - h / 2], [x, y + h / 2]], "closed": False, "parent": P,
        "props": {"stroke": color, "strokeWeight": 2.5, "fill": "none"}}})


def gap(x0, x1, top, label):
    hline(x0, x1, top + BH / 2)
    text(label, x0 - 30, top - 38, size=28, width=x1 - x0 + 60, align="center")


def span(x0, x1, top, label):
    y = top + BH + 30
    hline(x0, x1, y, color=MUTED)
    vtick(x0, y)
    vtick(x1, y)
    text(label, x0, y + 8, size=28, width=x1 - x0, color=MUTED, align="center")


rows = [(45, "2,24 m"), (235, "0,99 m"), (425, "0,52 m")]
XC = 122

# 2.24 m: car, relay B, relay A, key; relays 2 m apart
top = rows[0][0]
xb = XC + BW + GAP
xa = xb + BW + 180
xk = xa + BW + GAP
box("Carro", "car", XC, top); box("Relay B", "relay", xb, top)
box("Relay A", "relay", xa, top); box("Chave", "key", xk, top)
gap(XC + BW, xb, top, "12 cm"); gap(xb + BW, xa, top, "2,00 m"); gap(xa + BW, xk, top, "12 cm")
span(XC, xk + BW, top, "carro–chave: 2,24 m")

# 0.99 m: relays 75 cm apart
top = rows[1][0]
xa2 = xb + BW + 110
xk2 = xa2 + BW + GAP
box("Carro", "car", XC, top); box("Relay B", "relay", xb, top)
box("Relay A", "relay", xa2, top); box("Chave", "key", xk2, top)
gap(XC + BW, xb, top, "12 cm"); gap(xb + BW, xa2, top, "75 cm"); gap(xa2 + BW, xk2, top, "12 cm")
span(XC, xk2 + BW, top, "carro–chave: 0,99 m")

# 0.52 m: relays between car and key, positions not recorded
top = rows[2][0]
RW = 330
xk3 = XC + BW + 24 + RW + 24
box("Carro", "car", XC, top); box("Chave", "key", xk3, top)
hline(XC + BW, xk3, top + BH / 2, dashes=[6, 6])
steps.append({"command": "shape.rectangle", "params": {
    "x": XC + BW + 24, "y": top - 6, "width": RW, "height": BH + 12, "parent": P,
    "props": {"fill": "#FFFFFF", "stroke": "#DA291C", "strokeWeight": 2.5, "dashes": [8, 6], "cornerRadius": 10}}})
text("Relays A e B entre os dois\n(posições não registradas)", XC + BW + 24, top + 2, size=25, width=RW,
     align="center")
span(XC, xk3 + BW, top, "carro–chave: 0,52 m")

for top, lab in rows:
    text(lab, 4, top + 15, size=28, weight=700, width=110)

with open(sys.argv[1], "w", encoding="utf-8") as f:
    json.dump(steps, f, ensure_ascii=False, indent=0)
