#!/usr/bin/env python3
"""Keyword overlap pre-screen. Human/LLM semantic review remains mandatory."""
from pathlib import Path
import argparse, json, re

def terms(s):
    s=s.lower()
    cjk=re.findall(r'[\u4e00-\u9fff]{2,}',s)
    latin=re.findall(r'[a-z][a-z0-9_-]{2,}',s)
    return set(cjk+latin)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("candidate", help="Candidate topic text")
    ap.add_argument("--db",default="database/completed-topics.json")
    args=ap.parse_args()
    db=json.loads(Path(args.db).read_text(encoding="utf-8"))
    ct=terms(args.candidate)
    ranked=[]
    for item in db:
        blob=" ".join([item.get("title",""),item.get("subject","")," ".join(item.get("knowledge_points",[]))," ".join(item.get("terms",[]))," ".join(item.get("exclude_future_angles",[]))])
        it=terms(blob)
        score=len(ct&it)/max(1,len(ct|it))
        ranked.append((score,item.get("title",""),item.get("id","")))
    for score,title,i in sorted(ranked,reverse=True):
        print(f"{score:.3f}\t{i}\t{title}")
    print("\nReminder: lexical similarity is only a pre-screen. Compare the actual knowledge mechanism, garment component and visual subject.")
if __name__=="__main__": main()
