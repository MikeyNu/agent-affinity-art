#!/usr/bin/env python3
"""Create neutral blind-review PNG cards and private label-to-file key from local images."""
import argparse,json,random
from pathlib import Path
def create_pack(images,out,size=512,seed=17,background="white"):
    if not 2<=len(images)<=20 or not 64<=size<=2048:raise ValueError("Choose 2..20 images, 64..2048 px")
    if out.exists():raise ValueError("Use new output directory")
    from PIL import Image,ImageDraw
    images=[Path(p) for p in images]
    if len({p.resolve() for p in images})!=len(images):raise ValueError("Duplicate images")
    items=list(images);random.Random(seed).shuffle(items)
    out.mkdir(parents=True);(out/"reviewer").mkdir()
    mapping={}
    for i,p in enumerate(items):
        label=chr(65+i);mapping[label]=str(p.resolve())
        with Image.open(p) as src:
            im=src.convert("RGBA");im.thumbnail((size-24,size-42),Image.Resampling.LANCZOS)
        tile=Image.new("RGBA",(size,size),background)
        tile.alpha_composite(im,((size-im.width)//2,24+(size-24-im.height)//2))
        ImageDraw.Draw(tile).text((12,8),label,fill="#FFFFFF" if background=="#18212C" else "#222222")
        tile.convert("RGB").save(out/"reviewer"/(label+".png"))
    (out/"PRIVATE-key.json").write_text(json.dumps(mapping,indent=2)+"\n",encoding="utf-8")
    return mapping
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("out",type=Path);p.add_argument("images",nargs="+",type=Path);p.add_argument("--size",type=int,default=512);p.add_argument("--seed",type=int,default=17);p.add_argument("--dark",action="store_true");a=p.parse_args()
    try:create_pack(a.images,a.out,a.size,a.seed,"#18212C" if a.dark else "white")
    except (OSError,ValueError,ImportError) as e:p.error(str(e))
    print("Reviewer images:",a.out/"reviewer","Keep PRIVATE-key.json separate. Actual viewer must assess images.")
if __name__=="__main__":main()
