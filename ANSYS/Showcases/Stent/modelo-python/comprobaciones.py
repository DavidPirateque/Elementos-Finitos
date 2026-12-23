"""Comprobaciones del documento de teoría. Uso: python comprobaciones.py"""
import numpy as np
from cilindro import *


def energia(l):
    J = l[0]*l[1]*l[2]; b = J**(-2/3)*l**2; i1, i2 = b.sum() - 3, (1/b).sum() - 3
    return C10*i1 + C01*i2 + C20*i1**2 + C11*i1*i2 + (J - 1)**2/D1


def lame(E1, nu1, E2, nu2, p):
    """Desplazamiento interno exacto de dos capas elásticas lineales con u = A r + B/r y sin acortamiento."""
    par = lambda E, nu: (E*nu/((1 + nu)*(1 - 2*nu)), E/(2*(1 + nu)))
    (l1, g1), (l2, g2) = par(E1, nu1), par(E2, nu2); a, b, c = RI, RM, RO
    M = np.array([[2*(l1 + g1), -2*g1/a**2, 0, 0], [b, 1/b, -b, -1/b],
                  [2*(l1 + g1), -2*g1/b**2, -2*(l2 + g2), 2*g2/b**2], [0, 0, 2*(l2 + g2), -2*g2/c**2]])
    A = np.linalg.solve(M, [-p, 0, 0, 0]); return A[0]*a + A[1]/a


# 1. Esfuerzo de la arteria contra la derivada numérica (paso complejo) de la energía
rng, h, m = np.random.default_rng(1), 1e-30, 0
for _ in range(200):
    l = rng.uniform(.8, 1.3, 3)
    s = np.array([l[i]*energia(l + 1j*h*np.eye(3)[i]).imag/h/l.prod() for i in range(3)])
    m = max(m, np.abs(s - sigma_arteria(l[:, None])[:, 0]).max()/np.abs(s).max())
print('Esfuerzo de la arteria, error relativo máximo: %.0e' % m)

# 2. Modelo 1D contra Lamé a una presión muy pequeña
mu, k = 2*(C10 + C01), 2/D1; E0, nu0 = 9*k*mu/(3*k + mu), (3*k - 2*mu)/(6*k + 2*mu)
print('Arteria en reposo: E = %.4f MPa, nu = %.3f' % (E0, nu0))
for E, nu, n in ((2.19, .49, 'placa del caso base'), (12., .30, 'placa densa')):
    u, r = Cilindro(8, 2, E, nu).resolver(1e-6, pasos=1)[0], lame(E, nu, E0, nu0, 1e-6)
    print('Lamé, %s: %.5f %%' % (n, 100*(u/r - 1)))
