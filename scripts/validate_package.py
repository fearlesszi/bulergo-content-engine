#!/usr/bin/env python3
"""Lightweight local checks for a Bulergo editorial task package."""
from pathlib import Path
import argparse, json, sys

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("task_dir", nargs="?", default="output/drafts")
    args=ap.parse_args()
    base=Path(args.task_dir)
    errors=[]; warnings=[]
    if not base.exists():
        print(f"ERROR: path not found: {base}"); return 2
    tasks=[base] if (base/"topic-lock.json").exists() else [p for p in base.iterdir() if p.is_dir()]
    if not tasks:
        warnings.append("No task folders found.")
    for task in tasks:
        lock=task/"topic-lock.json"
        if not lock.exists():
            warnings.append(f"{task}: missing topic-lock.json"); continue
        try: data=json.loads(lock.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"{task}: invalid topic-lock.json: {e}"); continue
        for key in ("task_id","working_title","core_subject","knowledge_points","status"):
            if not data.get(key): errors.append(f"{task}: topic-lock missing {key}")
        for name in ("research.md","caption.md","storyboard.md","qa-report.md"):
            if not (task/name).exists(): errors.append(f"{task}: missing {name}")
        imgs=task/"images"
        if imgs.exists():
            for f in imgs.iterdir():
                if f.suffix.lower() in (".png",".jpg",".jpeg",".webp"):
                    try:
                        from PIL import Image
                        im=Image.open(f)
                        w,h=im.size
                        if abs(w/h-0.75)>0.015: warnings.append(f"{f}: expected 3:4 portrait, got {w}x{h}")
                    except ImportError:
                        warnings.append("Pillow not installed; image dimensions not checked.")
                        break
                    except Exception as e: errors.append(f"{f}: cannot inspect image: {e}")
    for x in warnings: print("WARN:",x)
    for x in errors: print("ERROR:",x)
    print(f"Checked {len(tasks)} task folder(s): {len(errors)} error(s), {len(warnings)} warning(s).")
    return 1 if errors else 0
if __name__=="__main__": sys.exit(main())
