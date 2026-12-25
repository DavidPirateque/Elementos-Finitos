"""Fatiga del alambre con el criterio de Goodman modificado (Marrey y otros, 2006).
Lee los esfuerzos axiales en cada punto de la seccion con 120 mmHg (paso 5) y con 80 mmHg (paso 6)."""
import re, sys, numpy as np
SU, SE = 1449.0, 207.0     # resistencia ultima y limite de fatiga del cobalto-cromo L605, MPa
def lee(f):
    R, e, n = {}, 0, 0
    for l in open(f, errors="ignore"):
        if "ELEMENT =" in l: e = int(l.split("=")[1].split()[0]); continue
        if "ELEMENT NODE" in l: n = int(l.split("=")[1]); continue
        m = re.match(r"\s+(\d+)\s+(-?\d*\.\d+(?:E[+-]\d+)?)", l)
        if m and "=" not in l: R[e, n, int(m[1])] = float(m[2])
    return R
A, B = lee(sys.argv[1]), lee(sys.argv[2])
K = sorted(set(A) & set(B)); a = np.array([A[k] for k in K]); b = np.array([B[k] for k in K])
sm, sa = (a + b) / 2, abs(a - b) / 2
print("puntos", len(K), len(A), len(B), "elementos", len({k[0] for k in K}))
print("maximo traccion %.1f / %.1f   compresion %.1f / %.1f" % (a.max(), b.max(), a.min(), b.min()))
print("amplitud maxima %.2f" % sa.max())
for nombre, q in (("latido 120/80", 1.0), ("variacion de 100 mmHg, como el articulo", 2.5)):
    d = np.maximum(sm, 0) / SU + q * sa / SE; i = d.argmax()
    print(nombre, "| 1/FS %.4f FS %.2f | media %.1f amplitud %.2f | punto" % (d[i], 1 / d[i], sm[i], q * sa[i]), K[i])
# Comprobacion conservadora: esfuerzo en la fibra extrema del alambre con las fuerzas internas (axial + flexion), en 72 angulos
if len(sys.argv) > 3:
    def fuerzas(f):
        D = {}
        for l in open(f, errors="ignore"):
            q = l.split()
            if len(q) == 6 and q[0].isdigit(): D.setdefault(int(q[0]), []).append([float(x) for x in q[1:]])
        return D
    p, q = fuerzas(sys.argv[3]), fuerzas(sys.argv[4]); t = np.linspace(0, 2 * np.pi, 72, endpoint=False)
    s = lambda v: v[0] + v[1] * np.cos(t) + v[3] * np.sin(t)
    M = np.array([[(s(x) + s(y)) / 2 for x, y in zip(p[e], q[e])] for e in p]); N = np.array([[abs(s(x) - s(y)) / 2 for x, y in zip(p[e], q[e])] for e in p])
    for nombre, c in (("120/80", 1.0), ("100 mmHg", 2.5)):
        d = np.maximum(M, 0) / SU + c * N / SE; i = np.unravel_index(d.argmax(), d.shape)
        print("fibra extrema", nombre, "1/FS %.4f FS %.2f media %.1f amplitud %.2f" % (d[i], 1 / d[i], M[i], c * N[i]))
