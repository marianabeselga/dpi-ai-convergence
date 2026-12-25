"""Build Figure A1, the DPI–AI agenda-setting network (2022–26), as an SVG.

Reads data/network_nodes.csv and data/network_edges.csv and writes
figures/figure_A1_network.svg. Uses only the Python standard library.
Run from the repository root:  python scripts/make_network.py
Then, optionally, export PNG/PDF with scripts/export_figures.py.
"""
import csv
import html
from pathlib import Path

W_COL = 244; NODE_W = 224; NODE_H = 74
LEFT = 290; TOP = 70
ROW_Y = {1: TOP+50, 2: TOP+240, 3: TOP+430, 4: TOP+630, 5: TOP+830, 6: TOP+1030}
def cx(c): return LEFT + c*W_COL + W_COL/2

PURPLE_D = "#3E1F6B"; PURPLE = "#5B3A8E"; LILAC = "#E6DCF4"; LILAC_P = "#F3EEF9"
LINE_G = "#A79DBD"; TXT = "#24123F"; SUB = "#6F6488"; BORDER = "#9A8AB4"

# --- Data: read from the CSV files in ../data -------------------------------
HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
FIG = HERE.parent / "figures"

nodes = {}
with open(DATA / "network_nodes.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        row = int(float(r["row"])); col = float(r["col"])
        col = int(col) if col.is_integer() else col
        nodes[r["id"]] = (row, col, r["actor"], r["detail"], r["kind"])

edges, dotted = [], []
with open(DATA / "network_edges.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["tie_type"] == "coop":
            dotted.append((r["source"], r["target"]))
        else:
            edges.append((r["source"], r["target"], r["tie_type"]))

def box(nid):
    r,c,_,_,_ = nodes[nid]
    x = cx(c); y = ROW_Y[r]
    return x, y, y+NODE_H  # center x, top, bottom

def rpath(pts, rad=10):
    # orthogonal polyline with rounded corners
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(1,len(pts)-1):
        (x0,y0),(x1,y1),(x2,y2) = pts[i-1],pts[i],pts[i+1]
        def sgn(v): return (v>0)-(v<0)
        r1 = min(rad, abs(x1-x0)/2 if x1!=x0 else abs(y1-y0)/2)
        r2 = min(rad, abs(x2-x1)/2 if x2!=x1 else abs(y2-y1)/2)
        rr = min(r1,r2)
        ax = x1 - sgn(x1-x0)*rr; ay = y1 - sgn(y1-y0)*rr
        bx = x1 + sgn(x2-x1)*rr; by = y1 + sgn(y2-y1)*rr
        d += f" L{ax:.1f},{ay:.1f} Q{x1:.1f},{y1:.1f} {bx:.1f},{by:.1f}"
    d += f" L{pts[-1][0]:.1f},{pts[-1][1]:.1f}"
    return d

# target-side x offsets so several arrows into one node don't stack
incoming = {}
for s,t,_ in edges: incoming.setdefault(t,[]).append(s)

def port_offset(t, s, side):
    lst = [x for x in incoming[t] if (nodes[x][0] < nodes[t][0]) == (side=="top")]
    lst.sort(key=lambda n: nodes[n][1])
    if s not in lst or len(lst)==1: return 0
    k = lst.index(s); n = len(lst)
    span = min(NODE_W-40, 26*(n-1))
    return -span/2 + span*k/(n-1)

lane_counter = {}
def lane(y0, key):
    lane_counter[key] = lane_counter.get(key,0)+1
    return y0 + (lane_counter[key]-1)*9

def route(s, t):
    rs, cs = nodes[s][0], nodes[s][1]; rt, ct = nodes[t][0], nodes[t][1]
    sx, st, sb = box(s); tx, tt, tb = box(t)
    if rs == rt:  # same row: loop underneath
        y = sb + 44
        return [(sx+30, sb), (sx+30, y), (tx-30, y), (tx-30, tb)]
    down = rt > rs
    if down:
        tx2 = tx + port_offset(t, s, "top")
        y0, y1 = sb, tt
        if rt == rs+1:
            ym = lane(sb + 16, ("d",rs))
            if abs(sx-tx) < 1: return [(tx2,y0),(tx2,y1)]
            return [(sx,y0),(sx,ym),(tx2,ym),(tx2,y1)]
        gx = tx - W_COL/2 if sx < tx else tx + W_COL/2
        if abs(sx-tx) < 1: gx = tx - W_COL/2
        ya = lane(sb + 16, ("d",rs)); yb = tt - 20
        return [(sx,y0),(sx,ya),(gx,ya),(gx,yb),(tx2,yb),(tx2,y1)]
    else:
        tx2 = tx + port_offset(t, s, "bottom")
        y0, y1 = st, tb
        blocked = any(nodes[n][1]==cs and rt < nodes[n][0] < rs for n in nodes)
        if not blocked and abs(sx-tx) < 1:
            return [(tx2,y0),(tx2,y1)]
        if rs == rt+1 and not blocked:
            ym = (st+tb)/2
            return [(sx,y0),(sx,ym),(tx2,ym),(tx2,y1)]
        gx = sx - W_COL/2 if tx <= sx else sx + W_COL/2
        if cs == 0 and ct == 0: gx = LEFT - 18 - 8*len([1 for k in lane_counter if k[0]=="L"])
        if cs == 0 and ct == 0: lane_counter[("L",s)] = 1
        ya = st - 18; yb = lane(tb + 20, ("u",rt))
        return [(sx,y0),(sx,ya),(gx,ya),(gx,yb),(tx2,yb),(tx2,y1)]

out = []
H = ROW_Y[6] + NODE_H + 300
WIDTH = LEFT + 7*W_COL + 30
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{H}" viewBox="0 0 {WIDTH} {H}">')
out.append('''<defs>
<marker id="aP" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#3E1F6B"/></marker>
<marker id="aG" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#9A8AB4"/></marker>
</defs>''')
out.append(f'<rect width="{WIDTH}" height="{H}" fill="#FFFFFF"/>')
FONT = "Inter, 'Source Sans 3', Arial, sans-serif"

# alternating layer bands for row reading
for r in ROW_Y:
    if r % 2 == 0:
        out.append(f'<rect x="0" y="{ROW_Y[r]-58}" width="{WIDTH}" height="{NODE_H+116}" fill="#FAF7FD"/>')
# row labels
labels = {1:"STATES AND THE EU",2:"ARENAS",3:"OTHER STATES",4:"KNOWLEDGE BROKERS",5:"STANDARDS AND NETWORKS",6:"FUNDERS"}
for r,lab in labels.items():
    y = ROW_Y[r] + NODE_H/2 + 4
    words = lab.split(" "); lines=[]; cur=""
    for w in words:
        if len(cur+" "+w) > 17 and cur: lines.append(cur); cur=w
        else: cur = (cur+" "+w).strip()
    lines.append(cur)
    y0 = ROW_Y[r] + NODE_H/2 + 5 - (len(lines)-1)*10
    for i,l in enumerate(lines):
        out.append(f'<text x="24" y="{y0+i*20}" font-family="{FONT}" font-size="14.5" font-weight="700" letter-spacing="1.2" fill="#6F6488">{l}</text>')
    out.append(f'<line x1="24" y1="{y0+(len(lines)-1)*20+12}" x2="{LEFT-50}" y2="{y0+(len(lines)-1)*20+12}" stroke="#E3DCEE" stroke-width="1"/>')

# dotted cooperation arcs above row 1
for a,b in dotted:
    ax,at,_ = box(a); bx,bt,_ = box(b)
    h = 26 + abs(bx-ax)*0.06
    out.append(f'<path d="M{ax},{at} C{ax},{at-h} {bx},{at-h} {bx},{at}" fill="none" stroke="#A493C2" stroke-width="1.4" stroke-dasharray="1.5 4" stroke-linecap="round"/>')

# edges (drawn before nodes)
style = {
 "pres": f'stroke="{PURPLE_D}" stroke-width="2.2" marker-end="url(#aP)"',
 "frame":f'stroke="{PURPLE}" stroke-width="2.1" stroke-dasharray="8 5" marker-end="url(#aP)"',
 "part": f'stroke="{LINE_G}" stroke-width="1.9"',
 "fund": f'stroke="{BORDER}" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#aG)"',
}
order = {"part":0,"fund":1,"frame":2,"pres":3}
for s,t,k in sorted(edges, key=lambda e: order[e[2]]):
    pts = route(s,t)
    out.append(f'<path d="{rpath(pts)}" fill="none" {style[k]} stroke-linejoin="round" stroke-linecap="round"/>')

# nodes
for nid,(r,c,name,sub,kind) in nodes.items():
    x = cx(c) - NODE_W/2; y = ROW_Y[r]
    if kind=="study":
        attrs = f'fill="{LILAC}" stroke="{PURPLE_D}" stroke-width="1.8" rx="9"'
    elif kind=="gov":
        attrs = f'fill="#FFFFFF" stroke="{BORDER}" stroke-width="1.2" rx="9"'
    elif kind=="arena":
        attrs = f'fill="{LILAC_P}" stroke="#CDC1E0" stroke-width="1.2" rx="9"'
    elif kind=="know":
        attrs = f'fill="#FFFFFF" stroke="{BORDER}" stroke-width="1.2" rx="{NODE_H/2}"'
    else:
        attrs = f'fill="#FFFFFF" stroke="{BORDER}" stroke-width="1.2" stroke-dasharray="5 3" rx="9"'
    out.append(f'<rect x="{x}" y="{y}" width="{NODE_W}" height="{NODE_H}" {attrs}/>')
    fs = 21 if len(name) <= 17 else (19 if len(name) <= 20 else 17.5)
    out.append(f'<text x="{cx(c)}" y="{y+32}" text-anchor="middle" font-family="{FONT}" font-size="{fs}" font-weight="600" fill="{TXT}">{html.escape(name)}</text>')
    out.append(f'<text x="{cx(c)}" y="{y+56}" text-anchor="middle" font-family="{FONT}" font-size="16.5" fill="{SUB}">{html.escape(sub)}</text>')

# legend
ly = ROW_Y[6] + NODE_H + 80
out.append(f'<line x1="24" y1="{ly-30}" x2="{WIDTH-30}" y2="{ly-30}" stroke="#E3DCEE" stroke-width="1"/>')
def lg_box(x,y,kind,label):
    if kind=="study": a=f'fill="{LILAC}" stroke="{PURPLE_D}" stroke-width="1.6" rx="4"'
    elif kind=="gov": a=f'fill="#FFF" stroke="{BORDER}" stroke-width="1.2" rx="4"'
    elif kind=="arena": a=f'fill="{LILAC_P}" stroke="#CDC1E0" stroke-width="1.2" rx="4"'
    elif kind=="know": a=f'fill="#FFF" stroke="{BORDER}" stroke-width="1.2" rx="8"'
    else: a=f'fill="#FFF" stroke="{BORDER}" stroke-width="1.2" stroke-dasharray="4 2" rx="4"'
    out.append(f'<rect x="{x}" y="{y-14}" width="36" height="20" {a}/>')
    out.append(f'<text x="{x+50}" y="{y+2}" font-family="{FONT}" font-size="16" fill="{TXT}">{label}</text>')
def lg_line(x,y,k,label):
    sty = {"pres":style["pres"],"frame":style["frame"],"part":style["part"],"fund":style["fund"],
           "dot":'stroke="#A493C2" stroke-width="1.4" stroke-dasharray="1.5 4" stroke-linecap="round"'}[k]
    out.append(f'<path d="M{x},{y-4} L{x+36},{y-4}" fill="none" {sty}/>')
    out.append(f'<text x="{x+50}" y="{y+2}" font-family="{FONT}" font-size="16" fill="{TXT}">{label}</text>')
c1,c2,c3 = 30, 30+660, 30+1320
for xh,txt in [(c1,"ACTORS"),(c2,""),(c3,"TIES")]:
    if txt: out.append(f'<text x="{xh}" y="{ly-6}" font-family="{FONT}" font-size="14" font-weight="700" letter-spacing="1.2" fill="#6F6488">{txt}</text>')
ly += 30
lg_box(c1,ly,"study","Study country (G20 presidency)")
lg_box(c1,ly+36,"gov","Other state or the EU")
lg_box(c1,ly+72,"arena","Arena: forum or summit")
lg_box(c2,ly,"know","Knowledge broker or standard-setter")
lg_box(c2,ly+36,"fund","Funder")
lg_line(c3,ly,"pres","Presidency, proposal, or host")
lg_line(c3,ly+36,"frame","Frame taken up by an arena")
lg_line(c3,ly+72,"part","Partnership, standard, or convening")
lg_line(c3,ly+108,"fund","Funding")
lg_line(c3,ly+144,"dot","Troika or bilateral cooperation")
out.append('</svg>')
FIG.mkdir(exist_ok=True)
(FIG / "figure_A1_network.svg").write_text("\n".join(out), encoding="utf-8")
print("edges:", len(edges)+len(dotted), "nodes:", len(nodes))
