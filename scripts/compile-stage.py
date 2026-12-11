#!/usr/bin/env python3
"""Compile one artist-authored stage plan to editable static SVG. Standard library."""
import argparse
import importlib.util
import json
import math
import re
import sys
from pathlib import Path
import xml.etree.ElementTree as ET
from svg_geometry import (path_string,fmt,smooth_points,arc_commands,ellipse_cubics,curve_commands,sampled_ribbon,matrix,pt)

ARITY={"M":2,"L":2,"H":1,"V":1,"C":6,"S":4,"Q":4,"T":2,"A":7,"Z":0}
ID=re.compile(r"^[A-Za-z_][A-Za-z0-9_.-]*$")
COLOR=re.compile(r"^(?:#[0-9a-fA-F]{3}|#[0-9a-fA-F]{6}|[A-Za-z]+|url\(#[A-Za-z_][A-Za-z0-9_.-]*\))$")
LOCAL=re.compile(r"^url\(#([A-Za-z_][A-Za-z0-9_.-]*)\)$")
def require(ok,msg):
    if not ok:raise ValueError(msg)
def num(v):
    return type(v) in (int,float) and math.isfinite(v) and abs(v)<=1e7
def number(v,positive=False):
    require(num(v) and (not positive or v>0),"Invalid numeric value")
    return fmt(v)
def validate_commands(paths,fill):
    require(isinstance(paths,list) and 0<len(paths)<=128,"Expected 1..128 subpaths")
    out=[]
    for path in paths:
        require(isinstance(path,list) and 2<=len(path)<=8192,"Invalid subpath length")
        for i,c in enumerate(path):
            require(isinstance(c,list) and c and isinstance(c[0],str) and c[0] in ARITY,"Unknown path command")
            op=c[0]
            require(len(c)==ARITY[op]+1 and all(num(v) for v in c[1:]),"Invalid command arity/coordinates")
            require((i==0)==(op=="M") and (op!="Z" or i==len(path)-1),"M starts and Z ends a subpath")
            if op=="A":require(c[1]>=0 and c[2]>=0 and c[4] in (0,1) and c[5] in (0,1),"Invalid arc radius/flags")
        require(any(c[0] not in ("M","Z") for c in path),"Path has no segment")
        require(fill=="none" or path[-1][0]=="Z","Filled path must explicitly close")
        out.extend(path)
    return out

def compile_stage(plan,stage,id_prefix=None):
    require(id_prefix is None or (isinstance(id_prefix,str) and ID.fullmatch(id_prefix)),"Invalid ID prefix")
    require(isinstance(plan,dict),"Expected plan object")
    require(set(plan)<= {"width","height","title","palette","defs","stages"},"Unknown top-level fields")
    w,h=plan.get("width"),plan.get("height")
    require(num(w) and num(h) and 0<w<=100000 and 0<h<=100000,"Invalid canvas dimensions")
    stages=plan.get("stages")
    require(isinstance(stages,dict) and stage in stages and re.fullmatch(r"[a-z0-9-]{1,60}",stage),"Invalid stage")
    palette=plan.get("palette",{})
    require(isinstance(palette,dict),"Palette must be object")
    for k,v in palette.items():
        require(isinstance(k,str) and isinstance(v,str) and COLOR.fullmatch(v) and not v.startswith("url("),"Invalid palette")
    ids=set();refs=set();definitions={};clip_refs=set();paint_refs=set();warnings=[];names=set();counter=0
    def register(i):
        require(isinstance(i,str) and ID.fullmatch(i) and i not in ids,"Duplicate/invalid SVG id: "+str(i))
        ids.add(i);return i
    def paint(v):
        require(isinstance(v,str),"Invalid paint")
        v=palette.get(v,v);require(COLOR.fullmatch(v),"Unsupported paint: "+v)
        m=LOCAL.fullmatch(v)
        if m:refs.add(m.group(1));paint_refs.add(m.group(1))
        return v
    def recipe(r):
        require(isinstance(r,dict),"Invalid recipe")
        k=r.get("kind")
        if k=="smooth":
            require(set(r)<= {"kind","points","closed","corners","tension"},"Unknown smooth recipe field")
            return smooth_points(r["points"],r.get("closed",False),r.get("corners",()),r.get("tension",.85))
        if k=="arc":
            require(set(r)<= {"kind","center","radii","start","sweep","rotation"},"Unknown arc recipe field")
            return arc_commands(r["center"],r["radii"],r["start"],r["sweep"],r.get("rotation",0))
        if k=="ellipse":
            require(set(r)<= {"kind","center","radii","rotation"},"Unknown ellipse recipe field")
            curves=ellipse_cubics(r["center"],r["radii"],r.get("rotation",0))
            return [cmd for i,c in enumerate(curves) for cmd in curve_commands(c,i==0)]+[["Z"]]
        if k=="ribbon":
            require(set(r)<= {"kind","cubic","widths","samples"},"Unknown ribbon recipe field")
            c=r["cubic"];require(len(c)==4,"Ribbon needs four cubic points")
            res=sampled_ribbon(c,r["widths"],r.get("samples",24));warnings.extend(res["warnings"])
            require(not res["warnings"],"Ribbon offset diagnostics: "+"; ".join(res["warnings"]))
            return res["commands"]
        raise ValueError("Unknown recipe")
    base={"type","name","id","fill","stroke","stroke_width","linecap","linejoin","opacity","clip","transform","fill_rule"}
    extras={"group":{"children","clip_to"},"path":{"paths","recipe"},"rect":{"x","y","width","height","rx","ry"},
            "circle":{"cx","cy","r"},"ellipse":{"cx","cy","rx","ry"},"line":{"x1","y1","x2","y2"},
            "polygon":{"points"},"polyline":{"points"},"text":{"x","y","value","font_family","font_size","font_weight","text_anchor"}}
    def emit(parent,obj,depth=0):
        nonlocal counter
        require(depth<=12 and isinstance(obj,dict),"Invalid object or nesting")
        k=obj.get("type","path");require(k in extras and set(obj)<=base|extras[k],"Unsupported object fields/type")
        name=obj.get("name");require(isinstance(name,str) and name.strip() and len(name)<=120 and name not in names,"Unique semantic object name required")
        names.add(name);counter+=1;require(counter<=10000,"Too many objects")
        slug=re.sub(r"[^a-z0-9]+","-",name.lower()).strip("-") or "part"
        id_=register(obj.get("id",f"{stage}-{slug}-{counter}"))
        attrs={"id":id_}
        if k!="group":
            fill=paint(obj.get("fill","none"));stroke=paint(obj.get("stroke","none"))
            if k=="text":require(fill!="none","Text needs visible fill")
            require(fill!="none" or stroke!="none","Invisible object")
            attrs.update(fill=fill,stroke=stroke)
            sw=obj.get("stroke_width",0)
            require(num(sw) and sw>=0 and (stroke=="none" or sw>0),"Invalid stroke width")
            if sw:attrs["stroke-width"]=number(sw)
        else:
            require(not any(a in obj for a in ("fill","stroke","stroke_width","fill_rule","linecap","linejoin")),"Group paint must be specified on children")
        for key,allowed,svg in (("linecap",{"butt","round","square"},"stroke-linecap"),("linejoin",{"miter","round","bevel"},"stroke-linejoin"),("fill_rule",{"nonzero","evenodd"},"fill-rule")):
            if key in obj:require(obj[key] in allowed,"Invalid "+key);attrs[svg]=obj[key]
        if "opacity" in obj:require(num(obj["opacity"]) and 0<=obj["opacity"]<=1,"Invalid opacity");attrs["opacity"]=number(obj["opacity"])
        if "clip" in obj:
            clip=obj["clip"];require(isinstance(clip,str) and ID.fullmatch(clip),"Invalid clip ID");refs.add(clip);clip_refs.add(clip);attrs["clip-path"]=f"url(#{clip})"
        if "transform" in obj:attrs["transform"]="matrix("+" ".join(fmt(x) for x in matrix(obj["transform"]))+")"
        if k=="group":
            node=ET.SubElement(parent,"g",attrs);children=obj.get("children")
            require(isinstance(children,list) and bool(children),"Group has no children")
            for child in children:emit(node,child,depth+1)
            if "clip_to" in obj:
                require("clip" not in obj,"Choose clip or clip_to, not both")
                source_id=obj["clip_to"]
                require(isinstance(source_id,str) and ID.fullmatch(source_id),"Invalid clip_to source ID")
                source=next((child for child in node if child.get("id")==source_id),None)
                require(source is not None and source.tag in {"path","rect","circle","ellipse","polygon"},"clip_to needs an explicit direct child silhouette shape")
                require("clip-path" not in source.attrib,"clip_to source must be an unclipped silhouette")
                require(source.get("fill")!="none","clip_to source needs a closed filled silhouette")
                clip_id=register(id_+"-silhouette-clip")
                definitions[clip_id]="clipPath";clip_refs.add(clip_id);refs.add(clip_id)
                target=ET.SubElement(defs,"clipPath",{"id":clip_id,"clipPathUnits":"userSpaceOnUse"})
                geometric={"d","x","y","width","height","rx","ry","cx","cy","r","points","transform"}
                geometry={key:value for key,value in source.attrib.items() if key in geometric}
                geometry["clip-rule"]=source.get("fill-rule","nonzero")
                ET.SubElement(target,source.tag,geometry)
                node.set("clip-path",f"url(#{clip_id})")
            return
        if k=="path":
            require(("paths" in obj)!=("recipe" in obj),"Choose explicit paths or one recipe")
            paths=obj.get("paths") if "paths" in obj else [recipe(obj["recipe"])]
            attrs["d"]=path_string(validate_commands(paths,attrs["fill"]))
        elif k in ("rect","circle","ellipse","line"):
            required={"rect":("x","y","width","height"),"circle":("cx","cy","r"),"ellipse":("cx","cy","rx","ry"),"line":("x1","y1","x2","y2")}[k]
            for a in required:attrs[a]=number(obj[a],a in ("width","height","r","rx","ry"))
            if k=="rect":
                for a in ("rx","ry"):
                    if a in obj:require(num(obj[a]) and obj[a]>=0,"Invalid corner radius");attrs[a]=number(obj[a])
            if k=="line":require(attrs["stroke"]!="none","Line requires stroke")
        elif k in ("polygon","polyline"):
            points=list(map(pt,obj["points"]));require(len(points)>=(3 if k=="polygon" else 2) and len(points)<=4096,"Invalid point count")
            attrs["points"]=" ".join(f"{fmt(x)},{fmt(y)}" for x,y in points)
            if k=="polyline":require(attrs["fill"]=="none","Use polygon for closed fill")
        elif k=="text":
            attrs["x"]=number(obj["x"]);attrs["y"]=number(obj["y"]);attrs["font-size"]=number(obj["font_size"],True)
            fam=obj.get("font_family","sans-serif");require(isinstance(fam,str) and len(fam)<=120 and re.fullmatch(r"[A-Za-z0-9 ,_-]+",fam),"Invalid font family")
            attrs["font-family"]=fam
            weight=str(obj.get("font_weight",400));require(weight in {"normal","bold",*[str(i) for i in range(100,1000,100)]},"Invalid font weight");attrs["font-weight"]=weight
            anchor=obj.get("text_anchor","start");require(anchor in {"start","middle","end"},"Invalid text anchor");attrs["text-anchor"]=anchor
        node=ET.SubElement(parent,k,attrs)
        if k=="text":
            val=obj["value"];require(isinstance(val,str) and len(val)<=2000,"Invalid text value");node.text=val
    root=ET.Element("svg",{"xmlns":"http://www.w3.org/2000/svg","width":fmt(w),"height":fmt(h),"viewBox":f"0 0 {fmt(w)} {fmt(h)}"})
    title=plan.get("title",stage+" vector construction");require(isinstance(title,str),"Invalid title")
    ET.SubElement(root,"title").text=title
    defs=ET.SubElement(root,"defs")
    ds=plan.get("defs",[]);require(isinstance(ds,list) and len(ds)<=256,"Invalid definitions")
    for d in ds:
        require(isinstance(d,dict),"Invalid definition");kind=d.get("type");id_=register(d.get("id"));definitions[id_]=kind
        if kind in ("linearGradient","radialGradient"):
            keys=("x1","y1","x2","y2") if kind=="linearGradient" else ("cx","cy","r","fx","fy")
            require(set(d)<= {"type","id","units","stops",*keys},"Unknown gradient field")
            units=d.get("units","objectBoundingBox");require(units in ("objectBoundingBox","userSpaceOnUse"),"Invalid gradient units")
            a={"id":id_,"gradientUnits":units}
            for k in keys:
                if k in d:a[k]=number(d[k],k=="r")
            n=ET.SubElement(defs,kind,a);stops=d.get("stops");require(isinstance(stops,list) and 2<=len(stops)<=128,"Invalid stops")
            last=-1
            for st in stops:
                require(isinstance(st,list) and len(st) in (2,3) and num(st[0]) and last<=st[0]<=1 and st[0]>=0,"Invalid stop order/offset")
                last=st[0];col=paint(st[1]);require(not col.startswith("url(") and col!="none","Gradient stop needs color")
                a={"offset":number(st[0]),"stop-color":col}
                if len(st)==3:require(num(st[2]) and 0<=st[2]<=1,"Invalid stop opacity");a["stop-opacity"]=number(st[2])
                ET.SubElement(n,"stop",a)
        elif kind=="clipPath":
            require(set(d)<= {"type","id","children","units"},"Invalid clip definition")
            units=d.get("units","userSpaceOnUse");require(units in ("userSpaceOnUse","objectBoundingBox"),"Invalid clip units")
            n=ET.SubElement(defs,kind,{"id":id_,"clipPathUnits":units})
            children=d.get("children");require(isinstance(children,list) and children,"Clip needs geometry")
            for child in children:
                require(isinstance(child,dict) and child.get("type","path") in {"path","rect","circle","ellipse","polygon"} and "clip" not in child,"Clip definitions require direct, unclipped silhouette geometry")
                emit(n,child)
                shape=n[-1]
                require(shape.get("fill")!="none","Clip shape needs a closed silhouette")
                if "fill-rule" in shape.attrib:shape.set("clip-rule",shape.attrib.pop("fill-rule"))
        else:raise ValueError("Unsupported definition")
    group=ET.SubElement(root,"g",{"id":register("stage-"+stage)})
    objects=stages[stage];require(isinstance(objects,list) and objects,"Stage needs objects")
    for obj in objects:emit(group,obj)
    require(refs<=ids,"Unresolved local reference: "+", ".join(sorted(refs-ids)))
    require(all(definitions.get(k) in {"linearGradient","radialGradient"} for k in paint_refs),"Paint reference must target a gradient")
    require(all(definitions.get(k)=="clipPath" for k in clip_refs),"Clip reference must target a clipPath")
    if not len(defs):root.remove(defs)
    if id_prefix is not None:
        # All supported references have exact local URL form. No CSS rewriting.
        for node in root.iter():
            if "id" in node.attrib:node.set("id",id_prefix+"-"+node.get("id"))
            for key,value in list(node.attrib.items()):
                m=LOCAL.fullmatch(value)
                if m:node.set(key,"url(#"+id_prefix+"-"+m.group(1)+")")
    ET.indent(root,space="  ")
    return ET.tostring(root,encoding="unicode")+"\n"

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("plan",type=Path);p.add_argument("stage");p.add_argument("out",type=Path);p.add_argument("--id-prefix",help="Namespace IDs for inline embedding");a=p.parse_args()
    try:
        s=compile_stage(json.loads(a.plan.read_text(encoding="utf-8-sig")),a.stage,a.id_prefix)
        a.out.mkdir(parents=True,exist_ok=True);path=a.out/(a.stage+".svg")
        require(not path.exists(),"Refusing overwrite; use a new stage/version")
        path.write_text(s,encoding="utf-8")
        print("Saved editable SVG:",path)
        print("Render and actually inspect the stage before proceeding.")
    except (ValueError,KeyError,TypeError,OSError) as exc:p.error(str(exc))
if __name__=="__main__":main()
