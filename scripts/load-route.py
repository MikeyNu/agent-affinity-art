#!/usr/bin/env python3
"""Load a single, route-specific reference packet. Standard library only, no network."""
import argparse
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ROUTES=set("ABCDEFGHIJ")
CORE=("references/fundamentals.md","references/desktop.md","references/affinity.md","references/qa.md","references/visual-standard.md")
def plan(routes,native=False,trial=False):
    routes=tuple(dict.fromkeys(routes))
    if not routes or any(r not in ROUTES for r in routes): raise ValueError("Choose one or more routes A through J")
    docs=[*CORE,"references/styles.md"]
    if "J" in routes: docs.append("references/tracing.md")
    if native: docs.append("references/native-construction.md")
    if trial: docs.append("references/scenario-testing.md")
    return routes,docs
def style_sections(text,routes):
    parts=re.split(r"(?m)(?=^## [A-J]\.)",text)
    wanted=[]
    for route in routes:
        matches=[p for p in parts if p.startswith("## "+route+".")]
        if len(matches)!=1: raise ValueError("Missing or duplicate style section "+route)
        wanted.append(matches[0].strip())
    return parts[0].strip()+"\n\n"+"\n\n".join(wanted)+"\n"
def render(routes,native=False,trial=False,list_only=False):
    routes,docs=plan(routes,native,trial)
    lines=["REFERENCE PACKET: "+", ".join(routes),"Manifest: "+", ".join(docs),
           "Read SKILL.md first. Each included document is already loaded; do not re-open it except for a specific missing/truncated section."]
    if not list_only:
        for doc in docs:
            text=(ROOT/doc).read_text(encoding="utf-8")
            if doc.endswith("/styles.md"):text=style_sections(text,routes)
            lines.extend(["\n--- "+doc+" ---\n",text.rstrip()])
    lines.append("\nEND REFERENCE PACKET")
    return "\n".join(lines)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--route",nargs="+",required=True,choices=sorted(ROUTES))
    p.add_argument("--native",action="store_true",help="Include native stage compiler guide")
    p.add_argument("--trial",action="store_true",help="Include testing protocol only when evaluating the skill")
    p.add_argument("--list",action="store_true",help="Manifest only")
    a=p.parse_args()
    try: print(render(a.route,a.native,a.trial,a.list))
    except (OSError,ValueError) as e:p.error(str(e))
if __name__=="__main__":main()
