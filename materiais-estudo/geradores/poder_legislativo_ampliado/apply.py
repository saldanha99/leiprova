import io, sys
src = io.open(sys.argv[1], encoding="utf-8").read().split("\n")
ins = []
for f in ["enrich_a.py", "enrich_b.py", "enrich_c.py"]:
    g = {}; exec(io.open(f, encoding="utf-8").read(), g); ins += g["INS"]
before, after = {}, {}
for anchor, mode, code in ins:
    hits = [i for i, l in enumerate(src) if anchor in l]
    if len(hits) != 1:
        sys.exit("anchor %r: %d hits" % (anchor, len(hits)))
    (before if mode == "before" else after).setdefault(hits[0], []).append(code.strip("\n"))
out = []
for i, l in enumerate(src):
    out += before.get(i, [])
    out.append(l)
    out += after.get(i, [])
io.open("build.py", "w", encoding="utf-8").write("\n".join(out))
print(len(ins), "insertions")
