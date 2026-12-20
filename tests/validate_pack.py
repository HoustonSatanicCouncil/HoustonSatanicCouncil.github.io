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
for s in ["SELF-4179","R01L 4179","Z = 1.778 m","62 bpm","45 ms","I_up","I_down","UNRESOLVED","StressProxy","Vinculum","Mulucniv","consent","Web Bluetooth","d3m13n.houstonsataniccouncil.info","aTheta=180-theta"]:
    ck(f"person-node {s}",s in art)
ck("iup blank no guessed value",'id="iup" type="number" step="any" placeholder=' in art and 'id="idown" type="number" step="any" placeholder=' in art)
ck("consent default off",'id="consent" type="checkbox"' in art and 'id="consent" type="checkbox" checked' not in art)
for r in refs:
    p=root/r
    ck(f"asset {r}",p.is_file() and p.stat().st_size>1000 and p.read_bytes()[:2]==b"\xff\xd8")
hier=text.get("hierarchy.html","")
ck("hierarchy page exists",bool(hier))
for s in ["Initiate","Sovereign −9","SELF-4179","Frontplane","Underground","Concurrent Union","Triangulation","Vinculum","Mulucniv","CouncilRoleCredential","CouncilMembershipCredential","NodeOperatorCredential","ConsentReceiptCredential","UNAVAILABLE","NOT LEGALLY FORMED","MEMBERSHIP NOT OPEN","UNSET","none collected","approval gate","anti-gatekeeping","external_actions_enabled=false","ERIK IVAN RIVERA","did:web:houstonsataniccouncil.org"]:
    ck(f"hierarchy {s}",s in hier)
ck("index links hierarchy",'href="hierarchy.html"' in text.get("index.html",""))
ck("art links hierarchy",'href="hierarchy.html"' in art)
ck("hierarchy links back",'href="index.html"' in hier and 'href="art.html"' in hier)
hrefs=re.findall(r'src="(assets/art/[^"]+)"',hier)
ck("hierarchy reuses existing art",len(hrefs)>=2 and all((root/r).is_file() for r in hrefs))
failed=[n for n,ok in checks if not ok]
for n,ok in checks: print(("PASS " if ok else "FAIL ")+n)
print(f"{len(checks)-len(failed)}/{len(checks)} PASS")
sys.exit(1 if failed else 0)
