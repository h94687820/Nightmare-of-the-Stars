#!/usr/bin/env python3
"""Download a curated, license-audited 2K JPG PBR texture set for Leo's manor."""
from __future__ import annotations
import hashlib, json, re, urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT=Path.cwd()
OUT=ROOT/"build"/"nightmare-preproduction-pack"
DEST=OUT/"assets"/"house_textures"/"polyhaven"
REPORT=OUT/"house-texture-report.json"
API="https://api.polyhaven.com"
UA="NightmareOfTheStars-Preproduction/1.1 (house PBR texture pack)"

GROUPS={
"exterior_stone_masonry":[("stone wall",8),("masonry",7),("limestone",5),("stone",2),("brick wall",6)],
"exterior_plaster_stucco":[("plaster wall",9),("stucco",8),("aged plaster",8),("plaster",4)],
"structural_timber_beams":[("weathered wood",8),("wood planks",7),("timber",6),("old wood",7),("wood",2)],
"roof_terracotta_tiles":[("roof tiles",10),("terracotta roof",10),("roof",5),("terracotta",4),("tiles",1)],
"interior_wood_floor":[("old wooden floor",10),("wood floor",9),("oak floor",9),("wooden floor",8),("floor wood",7)],
"interior_polished_wood":[("polished wood",9),("oak veneer",9),("wood veneer",8),("lacquered wood",8),("cherry wood",7)],
"interior_stone_marble":[("marble",9),("polished limestone",8),("polished stone",8),("stone tile",5)],
"kitchen_ceramic_tile":[("ceramic tile",9),("terracotta floor",8),("terracotta tiles",8),("kitchen tile",9),("tile",2)],
"doors_painted_weathered_wood":[("painted wood",9),("weathered brown planks",9),("worn wood",8),("wood planks",4),("wood",1)],
"metal_door_hardware":[("wrought iron",10),("rusted metal",9),("iron",7),("metal plate",6),("brass",6),("metal",2)],
"upholstery_fabric_leather":[("velvet",9),("leather",8),("upholstery",10),("fabric",4),("textile",3)],
"interior_wall_finish":[("wall plaster",9),("plastered wall",9),("painted plaster",9),("wallpaper",7),("plaster",3)]
}

def get_json(url):
    req=urllib.request.Request(url,headers={"User-Agent":UA})
    with urllib.request.urlopen(req,timeout=60) as r: data=json.loads(r.read().decode())
    return data.get("data",data) if isinstance(data,dict) else data

def fetch(url):
    req=urllib.request.Request(url,headers={"User-Agent":UA})
    with urllib.request.urlopen(req,timeout=180) as r: return r.read()

def safe(s): return re.sub(r"[^A-Za-z0-9._-]+","_",s).strip("._") or "asset"

def walk(node,path=()):
    if isinstance(node,dict):
        if isinstance(node.get("url"),str): yield path,node
        for k,v in node.items():
            if k not in ("url","include"): yield from walk(v,path+(str(k),))
    elif isinstance(node,list):
        for i,v in enumerate(node): yield from walk(v,path+(str(i),))

def score(meta,phrases):
    fields=[meta.get("name",""),meta.get("description",""),meta.get("category",""),
            " ".join(meta.get("tags",[]) if isinstance(meta.get("tags"),list) else []),
            " ".join(meta.get("categories",[]) if isinstance(meta.get("categories"),list) else [])]
    words=set(re.sub(r"[^a-z0-9]+"," "," ".join(map(str,fields)).lower()).split())
    return sum(weight for phrase,weight in phrases if all(t in words for t in phrase.split()))

def map_files(tree):
    found=[]
    for path,node in walk(tree):
        p="/".join(path).lower(); url=node.get("url","")
        if "2k" in p and "jpg" in p and url.lower().split("?")[0].endswith((".jpg",".jpeg")):
            if not any(x in p for x in ("thumb","preview","colorchart","watermark")): found.append((path,node))
    return found

def main():
    DEST.mkdir(parents=True,exist_ok=True)
    assets=get_json(API+"/assets?type=textures")
    if not isinstance(assets,dict) or not assets: raise RuntimeError("Poly Haven texture index is empty.")
    report={"project":"Nightmare of the Stars","collection":"Leo's manor house PBR materials",
      "source":"Poly Haven","license":"CC0","license_url":"https://polyhaven.com/en/license",
      "target_variant":"2K JPG PBR maps","downloaded":[],"skipped":[],
      "notes":["Source materials only; UV assignment and Godot shaders remain to be authored.",
      "2K JPG is the balanced starting point. Each material may expose a different set of PBR maps.",
      "Every chosen source, author, map URL and SHA-256 is recorded."]}
    used=set()
    for role,phrases in GROUPS.items():
        ranked=sorted(((score(m,phrases),aid,m) for aid,m in assets.items()),
                      key=lambda x:(x[0],int(x[2].get("download_count",0) or 0)),reverse=True)
        choice=next(((s,aid,m) for s,aid,m in ranked if s>=5 and aid not in used),None)
        if not choice:
            report["skipped"].append({"role":role,"reason":"No sufficiently relevant unused texture matched current API metadata."}); continue
        points,aid,meta=choice
        try:
            files=map_files(get_json(API+"/files/"+aid))
            if not files:
                report["skipped"].append({"role":role,"id":aid,"reason":"No 2K JPG map set available."}); continue
            folder=DEST/safe(role); folder.mkdir(parents=True,exist_ok=True); records=[]
            for path,node in files:
                url=node["url"]; name=Path(urlparse(url).path).name
                if not name: continue
                data=fetch(url); target=folder/safe(name); target.write_bytes(data)
                records.append({"file":str(target.relative_to(OUT)),"bytes":len(data),
                  "sha256":hashlib.sha256(data).hexdigest(),"source_url":url,"api_path":list(path)})
            if not records:
                report["skipped"].append({"role":role,"id":aid,"reason":"No map files downloaded."}); continue
            used.add(aid)
            report["downloaded"].append({"role":role,"id":aid,"name":meta.get("name",aid),
              "description":meta.get("description",""),"category":meta.get("category",""),
              "tags":meta.get("tags",[]),"authors":meta.get("authors",{}),
              "page":"https://polyhaven.com/a/"+aid,"license":"CC0","selection_score":points,"files":records})
            print(f"Downloaded {role}: {aid} ({len(records)} maps)")
        except Exception as e:
            report["skipped"].append({"role":role,"id":aid,"reason":f"{type(e).__name__}: {e}"})
            print(f"Skipped {role} ({aid}): {e}")
    REPORT.write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    if len(report["downloaded"])<6: raise RuntimeError(f"Only {len(report['downloaded'])} house texture roles downloaded; need at least 6.")
    lic=OUT/"LICENSES.txt"; old=lic.read_text(encoding="utf-8") if lic.exists() else ""
    note="\nHouse PBR textures: Poly Haven assets, CC0. Source: https://polyhaven.com/ . See house-texture-report.json for material pages, authors, maps and SHA-256 hashes.\n"
    if note.strip() not in old: lic.write_text(old+note,encoding="utf-8")
    print("HOUSE_TEXTURE_ROLES="+str(len(report["downloaded"])))
    print("HOUSE_TEXTURE_MAP_FILES="+str(sum(len(x["files"]) for x in report["downloaded"])))
    print("HOUSE_TEXTURE_SKIPPED="+str(len(report["skipped"])))
if __name__=="__main__": main()
