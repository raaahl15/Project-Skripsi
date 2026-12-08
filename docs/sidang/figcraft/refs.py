import re, json, sys, os
src = open(os.path.join(os.path.dirname(__file__), "..", "..", "..", "thesis", "main.bbl"), encoding="utf-8", errors="replace").read()
items = re.split(r"\\bibitem\{", src)[1:]
out = {}
def clean(s):
    s = re.sub(r"\\url\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\em\s*", "", s)
    s = s.replace("~", " ").replace("--", "–").replace("``", "\u201c").replace("''", "\u201d")
    s = re.sub(r"\\newblock\s*", " ", s)
    s = re.sub(r"\\[a-zA-Z]+\s*", "", s)
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s
for n, it in enumerate(items, 1):
    key, body = it.split("}", 1)
    blocks = [clean(b) for b in re.split(r"\\newblock", body)]
    out[key] = (n, blocks)
keys = sys.argv[1].split(",")
res = []
for k in keys:
    n, b = out[k]
    auth = b[0].rstrip(".")
    parts = [p.strip() for p in re.split(r",| dan ", auth) if p.strip()]
    a = parts[0] + (" dkk." if len(parts) > 2 else (" & " + parts[1] if len(parts) == 2 else ""))
    year = re.findall(r"(19|20)\d\d", " ".join(b))
    yr = re.search(r"(?:19|20)\d\d", " ".join(b[1:]))
    title = b[1].strip("\u201c\u201d. ")
    venue = b[2].split(",")[0].strip() if len(b) > 2 else ""
    res.append((n, f"[{n}] {a} ({yr.group(0) if yr else ''}). {title}. {venue}".strip()))
res.sort()
json.dump([r[1] for r in res], open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(out)); [print(r[1]) for r in res]
