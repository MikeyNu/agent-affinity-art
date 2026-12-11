#!/usr/bin/env python3
"""Read a single route-specific packet; no network."""
import argparse,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ROUTES=set("ABCDEFGHIJK")
DEEP=("references/workflow.md","references/fundamentals.md","references/svg-math.md","references/svg-construction.md","references/visual-standard.md","references/qa.md")
def plan(routes,trial=False,deep=False):
    routes=tuple(dict.fromkeys(routes))
    if not routes or any(r not in ROUTES for r in routes):raise ValueError("Choose routes A through K")
    docs=[*(DEEP if deep else ("references/production-card.md",)),"references/styles.md"]
    if "J" in routes:docs.append("references/tracing.md")
    if trial:docs.append("references/scenario-testing.md")
    return routes,docs
def sections(s,routes):
    parts=re.split(r"(?m)(?=^## [A-K]\.)",s)
    out=[parts[0].strip()]
    for route in routes:
        match=[p for p in parts if p.startswith("## "+route+".")]
        if len(match)!=1:raise ValueError("Missing/duplicate route "+route)
        out.append(match[0].strip())
    return "\n\n".join(out)
def render(routes,trial=False,list_only=False,deep=False):
    routes,docs=plan(routes,trial,deep)
    out=["REFERENCE PACKET: "+", ".join(routes),"Manifest: "+", ".join(docs),"Read SKILL.md first. "+("Full reference mode." if deep else "Compact production mode; use linked deep references only for the decisions that need them.")+" Included documents are loaded; do not reread."]
    if not list_only:
        for doc in docs:
            s=(ROOT/doc).read_text(encoding="utf-8")
            if doc.endswith("/styles.md"):s=sections(s,routes)
            out.extend(["\n--- "+doc+" ---\n",s.rstrip()])
    return "\n".join(out)+"\nEND REFERENCE PACKET"
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--route",nargs="+",choices=sorted(ROUTES),required=True);p.add_argument("--trial",action="store_true");p.add_argument("--list",action="store_true");p.add_argument("--deep",action="store_true",help="Full reference library for selected routes");a=p.parse_args()
    try:print(render(a.route,a.trial,a.list,a.deep))
    except (OSError,ValueError) as e:p.error(str(e))
if __name__=="__main__":main()
