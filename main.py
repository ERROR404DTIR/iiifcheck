#!/usr/bin/env python3
"""Read-only structural checks for IIIF Presentation API 2 and 3 manifests."""
import argparse, json, sys
from pathlib import Path

def positive_int(value):
    return isinstance(value, int) and not isinstance(value, bool) and value > 0

def validate(doc):
    issues=[]
    if not isinstance(doc, dict):
        return {"valid":False,"version":None,"canvases":0,"issues":["root must be a JSON object"]}
    context=str(doc.get("@context", doc.get("context","")))
    v3=doc.get("type")=="Manifest" or "presentation/3" in context
    version=3 if v3 else 2
    id_key="id" if v3 else "@id"
    if not doc.get(id_key):
        issues.append(f"missing manifest {id_key}")
    if v3:
        if doc.get("type")!="Manifest": issues.append("type must be Manifest for Presentation API 3")
        canvases=doc.get("items")
        if not isinstance(canvases,list): canvases=[]
        seen=set()
        for index,canvas in enumerate(canvases):
            label=f"canvas[{index}]"
            if not isinstance(canvas,dict):
                issues.append(f"{label} must be an object"); continue
            if canvas.get("type")!="Canvas": issues.append(f"{label} type must be Canvas")
            cid=canvas.get("id")
            if not cid: issues.append(f"{label} is missing id")
            elif cid in seen: issues.append(f"duplicate canvas id: {cid}")
            else: seen.add(cid)
            if not positive_int(canvas.get("width")) or not positive_int(canvas.get("height")):
                issues.append(f"{label} width and height must be positive integers")
            pages=canvas.get("items",[])
            if not isinstance(pages,list): issues.append(f"{label}.items must be a list")
            else:
                for page_no,page in enumerate(pages):
                    if not isinstance(page,dict) or page.get("type")!="AnnotationPage":
                        issues.append(f"{label}.items[{page_no}] must be an AnnotationPage")
    else:
        if doc.get("@type")!="sc:Manifest": issues.append("@type should be sc:Manifest for Presentation API 2")
        sequences=doc.get("sequences")
        if not isinstance(sequences,list): sequences=[]
        canvases=[]
        for seq_no,seq in enumerate(sequences):
            if not isinstance(seq,dict): issues.append(f"sequence[{seq_no}] must be an object"); continue
            seq_canvases=seq.get("canvases",[])
            if not isinstance(seq_canvases,list): issues.append(f"sequence[{seq_no}].canvases must be a list"); continue
            canvases.extend(seq_canvases)
        seen=set()
        for index,canvas in enumerate(canvases):
            label=f"canvas[{index}]"
            if not isinstance(canvas,dict): issues.append(f"{label} must be an object"); continue
            if canvas.get("@type")!="sc:Canvas": issues.append(f"{label} @type must be sc:Canvas")
            cid=canvas.get("@id")
            if not cid: issues.append(f"{label} is missing @id")
            elif cid in seen: issues.append(f"duplicate canvas id: {cid}")
            else: seen.add(cid)
            if not positive_int(canvas.get("width")) or not positive_int(canvas.get("height")):
                issues.append(f"{label} width and height must be positive integers")
    return {"valid":not issues,"version":version,"canvases":len(canvases),"issues":issues}

def self_test():
    good={"@context":"http://iiif.io/api/presentation/3/context.json","id":"https://example.test/m1","type":"Manifest","items":[{"id":"https://example.test/c1","type":"Canvas","width":800,"height":600,"items":[]}]}
    assert validate(good)["valid"]
    bad=dict(good); bad["items"]=[{"id":"x","type":"Canvas","width":0,"height":10}]
    assert not validate(bad)["valid"]
    print("IIIFCheck self-test: OK")

def main():
    ap=argparse.ArgumentParser(description="Check a local IIIF Presentation manifest.")
    ap.add_argument("file",nargs="?",type=Path); ap.add_argument("--json",action="store_true"); ap.add_argument("--self-test",action="store_true")
    a=ap.parse_args()
    if a.self_test: self_test(); return 0
    if not a.file: ap.error("manifest file is required")
    try: doc=json.loads(a.file.read_text(encoding="utf-8"))
    except (OSError,UnicodeError,json.JSONDecodeError) as exc: print(f"cannot read JSON: {exc}",file=sys.stderr); return 2
    result=validate(doc)
    print(json.dumps(result,indent=2) if a.json else f"IIIF {result['version']}: {result['canvases']} canvas(es), {'valid' if result['valid'] else 'invalid'}")
    for issue in result["issues"]: print(f"- {issue}",file=sys.stderr)
    return 0 if result["valid"] else 1
if __name__=="__main__": raise SystemExit(main())
