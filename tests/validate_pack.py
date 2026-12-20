#!/usr/bin/env python3
import json, pathlib, re, sys
root=pathlib.Path(__file__).resolve().parent.parent
files=[p for p in root.rglob("*") if p.is_file()]
text={str(p.relative_to(root)):p.read_text(errors="ignore") for p in files if p.suffix.lower() in {".html",".md",".json",".py",".txt",""} }
checks=[]
def ck(name,ok): checks.append((name,bool(ok)))
ck("index exists","index.html" in text)
ck("attribution in index","ERIK IVAN RIVERA" in text.get("index.html",""))
ck("not legally formed","NOT LEGALLY FORMED" in text.get("index.html",""))
ck("membership not open","MEMBERSHIP NOT OPEN" in text.get("index.html",""))
ck("did unavailable honest","UNAVAILABLE" in text.get("index.html",""))
for dom in ["houstonsataniccouncil.org","houstonsataniccouncil.store"]:
    t=json.loads(text[f"identity/did-template-{dom}.json"])
    ck(f"{dom} did id",t["id"]==f"did:web:{dom}")
    ck(f"{dom} template marked", "NOT ACTIVE" in t["_status"])
    ck(f"{dom} placeholder key","PLACEHOLDER" in t["verificationMethod"][0]["publicKeyMultibase"])
ck("no active did.json", not (root/".well-known/did.json").exists())
ck("dns ips present","185.199.108.153" in text.get("docs/DNS-PLAN.md","") and "2606:50c0:8000::153" in text.get("docs/DNS-PLAN.md",""))
ck("www cname correct","houstonsataniccouncil.github.io" in text.get("docs/DNS-PLAN.md",""))
alltext="\n".join(v for k,v in text.items() if not k.startswith("tests/"))
emails=set(re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",alltext))
ck("only designated contact email",emails=={"erik.rivera@houstonsataniccouncil.com"})
ck("no private key material","PRIVATE KEY" not in alltext and "BEGIN OPENSSH" not in alltext)
ck("CNAME is .org", text.get("CNAME","").strip()=="houstonsataniccouncil.org")
ck("external false","external_actions_enabled=false" in alltext or '"external_actions_enabled": false' in alltext)
art=text.get("art.html","")
ck("art page exists",bool(art))
ck("art attribution","ERIK IVAN RIVERA" in art)
ck("art did unavailable","UNAVAILABLE" in art and "NOT LEGALLY FORMED" in art)
ck("art antipodal real formula","aLat=-lat" in art and "lon+180" in art)
ck("index links art",'href="art.html"' in text.get("index.html",""))
refs=re.findall(r'src="(assets/art/[^"]+)"',art)
ck("art refs 19 unique",len(refs)==19 and len(set(refs))==19)
ck("art second section","Operator / Episode 1 / Council portrait" in art)
for r in refs:
    p=root/r
    ck(f"asset {r}",p.is_file() and p.stat().st_size>1000 and p.read_bytes()[:2]==b"\xff\xd8")
failed=[n for n,ok in checks if not ok]
for n,ok in checks: print(("PASS " if ok else "FAIL ")+n)
print(f"{len(checks)-len(failed)}/{len(checks)} PASS")
sys.exit(1 if failed else 0)
