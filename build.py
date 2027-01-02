#!/usr/bin/env python3
"""Build public Solo Working List site from ~/workspace/SOLO-WORKING-LIST.md.
Strips local paths and any secret/backup/key-storage mentions. Wallet
addresses + emails + public URLs are kept (user-approved public)."""
import json, re, html
from pathlib import Path

SRC = Path.home() / "workspace/SOLO-WORKING-LIST.md"
OUT = Path(__file__).parent
lines = SRC.read_text().splitlines()

BAD = re.compile(r"(secret|password|private key|seed phrase|mnemonic|backup|api[- ]?key|access token|unlock code|owner-only|keystore)", re.I)

def sanitize(text):
    # drop local filesystem paths
    text = re.sub(r"`?~/[^\s`)]+`?", "", text)
    text = re.sub(r"`?/home/[^\s`)]+`?", "", text)
    text = re.sub(r"@oxiut", "", text)
    text = re.sub(r"\([^)]*(backup|secret|owner-only|600)[^)]*\)", "", text, flags=re.I)
    text = re.sub(r",?\s*(key|secrets?|api[- ]?key|password|token|backup)[^,;)]*owner-only", "", text, flags=re.I)
    text = re.sub(r"owner-only", "", text, flags=re.I)
    # drop clauses mentioning secret storage (split on ; and sentence ends, keep clean parts)
    parts = re.split(r"(?<=[.;])\s+", text)
    kept = [p for p in parts if not BAD.search(p)]
    text = " ".join(kept)
    # residual parentheticals mentioning keys
    text = re.sub(r"\([^)]*(key|secret|600)[^)]*\)", "", text, flags=re.I)
    text = re.sub(r"\s{2,}", " ", text).strip(" ;,")
    return text

groups, cur_group, cur_primary, cur = [], None, None, None
in_body = False
for ln in lines:
    if ln.startswith("## Crypto"): in_body, cur_primary = True, "Crypto"; continue
    if ln.startswith("## Non-crypto"): cur_primary = "Non-crypto"; continue
    if ln.startswith("## Appendix"): in_body = False; continue
    if not in_body: continue
    if ln.startswith("### "):
        name = re.sub(r"\s*\(\d+\)\s*$", "", ln[4:]).strip()
        cur_group = {"primary": cur_primary, "name": name, "lanes": []}
        groups.append(cur_group); cur = None; continue
    m = re.match(r"^(\d+)\.\s+\*\*(.+?)\*\*[^—-]*[—-]\s*(.*)$", ln) or \
        re.match(r"^- \*\*(.+?)\*\*\s*[—-]\s*(.*)$", ln) or \
        re.match(r"^- (Kraken [^:]+):\s*(.*)$", ln)
    if m and cur_group is not None:
        if len(m.groups()) == 3:
            num, title, desc = int(m.group(1)), m.group(2), m.group(3)
        else:
            num, title, desc = None, m.group(1), m.group(2)
        cur = {"n": num, "title": sanitize(title), "desc": sanitize(desc),
               "wallet": "", "email": "",
               "urls": re.findall(r"https?://[^\s)]+", desc)}
        cur["urls"] = [u.rstrip(".,·") for u in dict.fromkeys(cur["urls"])]
        cur_group["lanes"].append(cur); continue
    mw = re.match(r"^\s+- Wallet:\s*(.*)$", ln)
    me = re.match(r"^\s+- Email:\s*(.*)$", ln)
    if cur is not None and mw: cur["wallet"] = sanitize(mw.group(1).replace("`", ""))
    if cur is not None and me: cur["email"] = sanitize(me.group(1).replace("`", ""))

total = sum(len(g["lanes"]) for g in groups)
crypto = sum(len(g["lanes"]) for g in groups if g["primary"] == "Crypto")
assert total == 167, total
assert crypto == 155, crypto
for g in groups:
    for l in g["lanes"]:
        assert l["wallet"] and l["email"], l
        blob = json.dumps(l)
        assert "~/" not in blob and "/home/" not in blob and not BAD.search(blob), l

updated_m = re.search(r"Updated: ([0-9-]+(?: [0-9:]+)? WIB)", SRC.read_text())
data = {"updated": updated_m.group(1) if updated_m else "2026-12-29 07:11 WIB", "total": total, "crypto": crypto,
        "noncrypto": total - crypto, "groups": groups}
(OUT / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))

template = (OUT / "template.html").read_text()
page = template.replace("__DATA_JSON__", json.dumps(data, ensure_ascii=False))
(OUT / "index.html").write_text(page)
print(f"built {total} lanes ({crypto} crypto), groups={len(groups)}")
