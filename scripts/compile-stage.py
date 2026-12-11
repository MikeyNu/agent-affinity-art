#!/usr/bin/env python3
"""Compile planned editable line/cubic geometry to an Affinity script and SVG proof."""
import argparse,json,math,re
from pathlib import Path
import xml.etree.ElementTree as ET
PALETTE={"black":"#000000","white":"#ffffff","gray":"#808080","teal":"#008080","navy":"#000080","olive":"#808000","orange":"#ffa500","maroon":"#800000","red":"#ff0000","none":"none"}
ARITY={"M":2,"L":2,"C":6,"Z":0}
def require(ok,msg):
    if not ok:raise ValueError(msg)
def num(x):return type(x) in (int,float) and math.isfinite(x) and abs(x)<=100000
def compile_stage(plan,name):
    require(isinstance(plan,dict),"Plan must be an object")
    w,h=plan.get("width"),plan.get("height")
    require(num(w) and num(h) and 0<w<=16384 and 0<h<=16384,"Invalid canvas")
    stages=plan.get("stages")
    require(isinstance(stages,dict) and name in stages and re.fullmatch(r"[a-z0-9-]{1,60}",name),"Invalid stage")
    objects=stages[name]
    require(isinstance(objects,list) and 0<len(objects)<=256,"Invalid object count")
    names=set()
    root=ET.Element("svg",{"xmlns":"http://www.w3.org/2000/svg","viewBox":f"0 0 {w} {h}"})
    group=ET.SubElement(root,"g",{"id":"stage-"+name})
    for i,obj in enumerate(objects):
        require(isinstance(obj,dict),"Invalid object")
        n=obj.get("name");require(isinstance(n,str) and 0<len(n)<=100 and n not in names,"Unique semantic names required");names.add(n)
        f,s=obj.get("fill","none"),obj.get("stroke","none")
        require(isinstance(f,str) and isinstance(s,str) and f in PALETTE and s in PALETTE and (f!="none" or s!="none"),"Invalid fill/stroke")
        sw=obj.get("stroke_width",0);require(num(sw) and 0<=sw<=1024 and (s=="none" or sw>0),"Invalid stroke width")
        paths=obj.get("paths");require(isinstance(paths,list) and 0<len(paths)<=32,"Invalid subpaths")
        for path in paths:
            require(isinstance(path,list) and 2<=len(path)<=256,"Invalid path")
            for j,c in enumerate(path):
                require(isinstance(c,list) and c and isinstance(c[0],str) and c[0] in ARITY,"Invalid command")
                require(len(c)==ARITY[c[0]]+1 and all(num(v) for v in c[1:]),"Invalid command parameters")
                require((j==0)==(c[0]=="M") and (c[0]!="Z" or j==len(path)-1),"Invalid move/close placement")
            require(any(c[0] in ("L","C") for c in path),"Path needs a segment")
            require(f=="none" or path[-1][0]=="Z","Filled path must close")
        d=" ".join(" ".join(str(v) for v in c) for path in paths for c in path)
        node=ET.SubElement(group,"path",{"id":f"part-{i+1}","d":d,"fill":PALETTE[f],"stroke":PALETTE[s],"stroke-width":str(sw)})
        ET.SubElement(node,"title").text=n
    data={"width":w,"height":h,"stage":name,"objects":objects}
    return "'use strict';\nconst PLAN = "+json.dumps(data,ensure_ascii=True,allow_nan=False,indent=2)+";\n"+NATIVE,ET.tostring(root,encoding="unicode")+"\n"
NATIVE='''
// Affinity SDK beta; run in verified scratch/versioned document via Script Editor.
// Single page, origin (0,0), exact PLAN dimensions. Does NOT verify active canvas.
const { BlendMode } = require('affinity:common');
const { SVG11 } = require('/colours.js');
const { Document } = require('/document.js');
const { AddChildNodesCommandBuilder, CompoundCommandBuilder } = require('/commands.js');
const { FillDescriptor } = require('/fills.js');
const { CurveBuilder, PolyCurve } = require('/geometry.js');
const { LineStyleDescriptor } = require('/linestyle.js');
const { ContainerNodeDefinition, PolyCurveNodeDefinition } = require('/nodes.js');
function descriptor(name) {
  if (name === 'none') return FillDescriptor.createNone();
  const c = SVG11[name];
  if (c == null) throw Error('SDK colour unavailable: '+name);
  return FillDescriptor.createSolid(c,BlendMode.Normal);
}
function curve(path) {
  let x=path[0][1],y=path[0][2];
  const b=CurveBuilder.create().beginXY(x,y);
  for (const c of path.slice(1)) {
    if (c[0]==='C') {
      b.addBezierXY(...c.slice(1)); x=c[5]; y=c[6];
    } else if (c[0]==='L') {
      b.addBezierXY(x,y,c[1],c[2],c[1],c[2]); x=c[1]; y=c[2];
    } else if (c[0]==='Z') b.close();
    else throw Error('Unsupported opcode');
  }
  return b.createCurve();
}
function main() {
  const doc=Document.current;
  if (!doc) throw Error('Open intended scratch document.');
  if (doc.selection.nodes.toArray().length) throw Error('Deselect first.');
  const layer=AddChildNodesCommandBuilder.create();
  layer.addNode(ContainerNodeDefinition.create('Stage / '+PLAN.stage));
  const art=AddChildNodesCommandBuilder.create();
  for (const item of PLAN.objects) {
    const poly=PolyCurve.create();
    for (const p of item.paths) poly.addCurve(curve(p));
    const def=PolyCurveNodeDefinition.create(poly,
      descriptor(item.fill || 'none'),descriptor(item.stroke || 'none'),
      LineStyleDescriptor.createDefault(item.stroke_width || 1),FillDescriptor.createNone());
    def.userDescription=item.name;
    art.addNode(def);
  }
  doc.executeCommand(CompoundCommandBuilder.create().addCommand(layer.createCommand(true))
    .addCommand(art.createCommand(false)).createCommand());
}
main();
'''
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("plan",type=Path);p.add_argument("stage");p.add_argument("out",type=Path);a=p.parse_args()
    try:
        js,svg=compile_stage(json.loads(a.plan.read_text(encoding="utf-8-sig")),a.stage)
        a.out.mkdir(parents=True,exist_ok=True)
        j=a.out/(a.stage+".js");s=a.out/(a.stage+".svg")
        require(not j.exists() and not s.exists(),"Refusing overwrite; use new version")
        j.write_text(js,encoding="utf-8");s.write_text(svg,encoding="utf-8")
    except (ValueError,OSError) as exc:p.error(str(exc))
    print("Native script:",j,"\nIndependent geometry proof:",s)
    print("Inspect proof, run script inside verified Affinity document, refine and save.")
if __name__=="__main__":main()
