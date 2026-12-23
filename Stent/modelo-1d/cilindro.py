"""Arteria con placa como cilindro de dos capas bajo presión interna.
FEM de Galerkin 1D radial (deformación plana axial), grandes deformaciones,
elementos de Lagrange p = 1, 2, 3 y cuadratura de Gauss-Legendre."""
import numpy as np
from numpy.polynomial.legendre import leggauss

RI, RM, RO = 1.6, 2.1, 2.5              # mm: radio interno, interfaz placa-arteria, radio externo
C10, C01, C20, C11 = 18.90e-3, 2.75e-3, 590.43e-3, 857.2e-3   # MPa, Mooney-Rivlin de 5 parámetros
D1 = 2*(1 - 2*0.49)/(C10 + C01)         # 1/MPa


def sigma_arteria(l):
    J = l[0]*l[1]*l[2]; a = J**(-2/3)
    b = a*l**2                           # autovalores de b isocórico
    I1 = b.sum(0); I2 = (1/b).sum(0)     # J=1 en la parte isocórica
    W1 = C10 + 2*C20*(I1 - 3) + C11*(I2 - 3)
    W2 = C01 + C11*(I1 - 3)
    s = 2*(W1*b - W2/b)/J
    return s - s.mean(0) + 2/D1*(J - 1)


def sigma_placa(l, E, nu):
    e = np.log(l); lam = E*nu/((1+nu)*(1-2*nu)); mu = E/(2*(1+nu))
    return lam*e.sum(0) + 2*mu*e         # Hooke en deformación logarítmica


def lagrange(p, xi):
    n = np.linspace(-1, 1, p+1); N = np.ones((p+1, xi.size)); dN = np.zeros_like(N)
    for i in range(p+1):
        for j in range(p+1):
            if j != i: N[i] *= (xi - n[j])/(n[i] - n[j])
        for k in range(p+1):
            if k == i: continue
            t = np.full(xi.size, 1/(n[i] - n[k]))
            for j in range(p+1):
                if j not in (i, k): t *= (xi - n[j])/(n[i] - n[j])
            dN[i] += t
    return N, dN


class Cilindro:
    def __init__(s, ne=20, p=2, E=2.19, nu=0.49, ng=None, lz=1.0):
        s.p, s.E, s.nu, s.lz = p, E, nu, lz   # lz: alargamiento axial impuesto
        s.R = np.concatenate([np.linspace(RI, RM, ne*p+1), np.linspace(RM, RO, ne*p+1)[1:]])
        s.ne = 2*ne; s.xi, s.w = leggauss(ng or p+1); s.N, s.dN = lagrange(p, s.xi)

    def campos(s, u, e):
        d = np.arange(e*s.p, (e+1)*s.p+1); X = s.R[d]; Jx = X @ s.dN; Rg = X @ s.N; B = s.dN/Jx
        l = np.array([1 + u[d] @ B, 1 + (u[d] @ s.N)/Rg, np.full(Rg.size, s.lz)])
        sg = sigma_placa(l, s.E, s.nu) if e < s.ne//2 else sigma_arteria(l)
        return d, Rg, Jx, B, l, sg

    def residuo(s, u, P):
        r = np.zeros(u.size, dtype=u.dtype)
        for e in range(s.ne):
            d, Rg, Jx, B, l, sg = s.campos(u, e); J = l[0]*l[1]*l[2]
            Prr, Ptt = J*sg[0]/l[0], J*sg[1]/l[1]
            r[d] += (B*(Prr*Rg*Jx*s.w) + s.N*(Ptt*Jx*s.w)).sum(1)
        r[0] -= P*(s.R[0] + u[0])*s.lz      # presión seguidora sobre la pared deformada
        return r

    def resolver(s, P, pasos=20, tol=1e-10):
        u = np.zeros(s.R.size); h = 1e-30
        for q in np.linspace(0, P, pasos+1)[1:]:
            for it in range(30):
                r = s.residuo(u, q)
                if np.abs(r).max() < tol: break
                K = np.empty((u.size, u.size))
                for j in range(u.size):
                    v = u.astype(complex); v[j] += 1j*h; K[:, j] = s.residuo(v, q).imag/h
                u = u - np.linalg.solve(K, r)
            else: raise RuntimeError(f'sin convergencia en P={q}')
        return u


if __name__ == '__main__':
    for E, nu, nom, ref in ((2.19, .49, 'placa base', .355403), (12., .30, 'placa densa', .070125)):
        for p in (1, 2, 3):
            print(nom, 'p', p, [round(Cilindro(n, p, E, nu).resolver(0.1)[0], 6) for n in (2, 4, 8)], 'ANSYS paso 1:', ref)
    u = Cilindro(8, 2).resolver(0.0133); print('13.3 kPa sin stent', u[0])
