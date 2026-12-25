"""Saca del archivo stent.cdb del Showcase los puntos del alambre y las uniones entre anillos.
Uso: python 00_extrae_stent.py ruta/stent.cdb
Escribe stent_showcase.txt (una curva por renglon) y uniones_showcase.txt (comandos de APDL).
El archivo stent.cdb lo distribuye ANSYS con el Technology Showcase; no se incluye en este repositorio."""
import collections, re, sys

L = open(sys.argv[1], errors="ignore").read().split("\n")
nodos, elem = {}, []
i = 0
while i < len(L):
    if L[i].startswith("NBLOCK"):
        f = [int(x) for x in re.match(r"\((\d+)i(\d+),(\d+)e(\d+)", L[i + 1].strip(), re.I).groups()]
        i += 2
        while L[i].strip() and not L[i].startswith("N,"):
            l, a = L[i], f[0] * f[1]
            nodos[int(l[:f[1]])] = [float(l[a + k * f[3]:a + (k + 1) * f[3]] or 0) for k in range(3)]
            i += 1
    elif L[i].startswith("EBLOCK"):
        i += 2
        while L[i].strip() != "-1":
            e = [int(x) for x in L[i].split()]
            if len(e) > 10 and e[1] in (1, 2): elem.append((e[1], e[11], e[12], e[13]))   # 1: puntal, 2: corona
            i += 1
    i += 1

vecinos = collections.defaultdict(list)
for k, (t, a, b, m) in enumerate(elem):
    vecinos[a].append(k); vecinos[b].append(k)
usados, curvas = set(), []
for k in range(len(elem)):
    if k in usados: continue
    t, a, b, m = elem[k]; usados.add(k); pts = [a, m, b]
    for final in (True, False):
        while True:
            punta = pts[-1] if final else pts[0]
            sig = [j for j in vecinos[punta] if j not in usados and elem[j][0] == t]
            if not sig: break
            _, a, b, m = elem[sig[0]]; usados.add(sig[0]); otro = b if a == punta else a
            pts = pts + [m, otro] if final else [otro, m] + pts
    curvas.append((t, pts))
with open("stent_showcase.txt", "w") as f:
    for t, p in curvas:
        f.write(("R " if t == 1 else "A ") + " ".join("%.10g,%.10g,%.10g" % tuple(nodos[n]) for n in p) + "\n")

uniones = collections.OrderedDict()
for l in L:
    if l.startswith("CP,") and ",UX" in l:
        p = [x.strip() for x in l.split(",")]
        uniones.setdefault(int(p[3]), []).extend(int(x) for x in p[5:] if x)
s = ["! 36 uniones rigidas entre anillos, en los mismos nodos que el Showcase (CP en los 6 grados de libertad)", "fini", "/prep7", "cmsel,s,STENT"]
for v in uniones.values():
    s += ["_n%d=node(%.8g,%.8g,%.8g)" % ((j + 1,) + tuple(nodos[n])) for j, n in enumerate(v)]
    s += ["nsel,none"] + ["nsel,a,node,,_n%d" % (j + 1) for j in range(len(v))] + ["cp,next,all,all", "cmsel,s,STENT"]
s += ["allsel,all", "fini", "/solu"]
open("uniones_showcase.txt", "w").write("\n".join(s) + "\n")
print("%d nodos, %d elementos de viga, %d curvas, %d uniones" % (len(nodos), len(elem), len(curvas), len(uniones)))
