# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}",x):raise ValueError("invalid identifier")
    return x
def number(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid number")
    return x
def items(x,limit=10000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import math,html
def render(d):
    nodes={};edges=set()
    for x in items(d["nodes"],100):
        i=ident(x["id"]);s=x["label"]
        if i in nodes or not isinstance(s,str) or not s.strip() or len(s)>80 or any(ord(c)<32 for c in s):raise ValueError("invalid node")
        nodes[i]=s
    if not nodes:raise ValueError("empty graph")
    for x in items(d["links"],1000):
        a,b=ident(x["a"]),ident(x["b"]);k=tuple(sorted((a,b)))
        if a==b or a not in nodes or b not in nodes or k in edges:raise ValueError("invalid edge")
        edges.add(k)
    coords={i:(400+280*math.cos(2*math.pi*n/len(nodes)),350+280*math.sin(2*math.pi*n/len(nodes))) for n,i in enumerate(sorted(nodes))}
    lines=[]
    for a,b in sorted(edges):
        x,y=coords[a];u,v=coords[b];lines.append(f'<line data-a="{a}" data-b="{b}" x1="{x:.1f}" y1="{y:.1f}" x2="{u:.1f}" y2="{v:.1f}" stroke="#8194a8" stroke-width="2"/>')
    for i,s in sorted(nodes.items()):
        x,y=coords[i];safe=html.escape(s,quote=True)
        lines.append(f'<g class="node" data-id="{i}"><circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#2472aa"/><text x="{x:.1f}" y="{y+28:.1f}" text-anchor="middle">{safe}</text></g>')
    return '<!doctype html><html lang="en"><meta charset="utf-8"><title>Network topology</title><style>body{font:16px system-ui;margin:24px}svg{max-width:100%;height:auto;background:#eef3f7}text{font-size:12px}input{padding:8px}</style><h1>Network topology</h1><p>Operator-provided topology. Filter nodes by label.</p><label>Filter <input id="filter" type="search"></label><svg viewBox="0 0 800 700" aria-label="Network graph">'+"".join(lines)+'</svg><footer>Created and owned by Shoukhin.</footer><script>const nodes=[...document.querySelectorAll(".node")],edges=[...document.querySelectorAll("line")];document.getElementById("filter").addEventListener("input",e=>{const q=e.target.value.toLowerCase(),visible=new Set();for(const n of nodes){const show=n.textContent.toLowerCase().includes(q);n.style.display=show?"":"none";if(show)visible.add(n.dataset.id)}for(const line of edges)line.style.display=visible.has(line.dataset.a)&&visible.has(line.dataset.b)?"":"none"});</script></html>'
def run(d):return {"html":render(d)}
