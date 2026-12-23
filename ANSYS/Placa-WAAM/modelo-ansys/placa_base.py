"""Placa base de 3/8" de la máquina WAAM: peso y carga térmica, en Mechanical APDL con SHELL181.

Contraparte del modelo de cáscara Q4 de Jorge Nicolás Garzón Acevedo. Misma malla de 5 mm, mismos apoyos
de solo compresión y las mismas temperaturas, que se leen del archivo campos.pkl de su cuaderno.
Unidades: mm, N, MPa y grados Celsius.   Uso: python placa_base.py campos.pkl
"""
import pickle, sys
import numpy as np

Lx, Ly, h, t, E, nu, alfa, T0, KAP = 990.0, 390.0, 5.0, 9.525, 200e3, 0.29, 11.7e-6, 25.0, 1e6
nx, ny = 198, 78
INSTANTES = (370, 620, 1250)          # s
P_PLACA, P_PIEZA, P_SUST = 7.85e-9*9810*t, 107.59*9.81/(890*385), 3.74*9.81/(250*150)


def perfil(T):
    """Temperatura en las 9 fronteras de 8 subcapas, de abajo hacia arriba; T viene por capas desde arriba."""
    zc = t/2 - (np.arange(4) + .5)*t/4; z = np.linspace(-t/2, t/2, 9); o = []
    for zi in z:
        k = 0 if zi >= zc[1] else (1 if zi >= zc[2] else 2)
        o.append(T[k] + (T[k+1] - T[k])*(zi - zc[k])/(zc[k+1] - zc[k]))
    return np.array(o)


def escribe(campos, nombre='placa_base'):
    n = lambda i, j: j*(nx + 1) + i + 1
    o = open(nombre + '.inp', 'w'); w = o.write
    w(f'/batch\n/nopr\n/title,Placa base de 3/8: peso y carga termica\n/prep7\net,1,181\nkeyopt,1,3,2\net,2,39\nkeyopt,2,3,3\n'
      f'mp,ex,1,{E:g}\nmp,nuxy,1,{nu:g}\nmp,alpx,1,{alfa:g}\nmp,reft,1,{T0:g}\ntref,{T0:g}\ntunif,{T0:g}\nsectype,1,shell\n' + f'secdata,{t/8:.8g},1,0,3\n'*8 +
      f'r,2,-1,-{KAP:g},0,0,1,0.001\n')                       # apoyo que solo empuja
    for j in range(ny + 1):
        for i in range(nx + 1): w(f'n,{n(i, j)},{i*h:g},{j*h:g}\n')
    w('type,1\nmat,1\nsecnum,1\n')
    for j in range(ny):
        for i in range(nx): w(f'e,{n(i, j)},{n(i+1, j)},{n(i+1, j+1)},{n(i, j+1)}\n')
    step = {n(i, j) for i in range(nx + 1) for j in (4, 50)} | {n(i, j) for i in (4, 194) for j in range(ny + 1)}
    borde = {n(i, 77) for i in range(nx + 1)} - step
    N = (nx + 1)*(ny + 1)
    w('type,2\nreal,2\n')
    ap = sorted(step) + sorted(borde)
    def resorte(k): a = ap[k-1]; w(f'n,{N+k},{((a-1) % (nx+1))*h:g},{((a-1)//(nx+1))*h:g}\ne,{N+k},{a}\nd,{N+k},all,0\n')
    for k in range(1, len(step) + 1): resorte(k)
    def salida(ks):
        w(f'fini\n/post1\n*del,dz,,nopr\n*del,s1,,nopr\n*del,s2,,nopr\n*dim,dz,array,{N}\n*dim,s1,array,{nx*ny}\n*dim,s2,array,{nx*ny}\n')
        for k in ks:
            w((f'set,{k},last' if len(ks) > 1 else 'set,last') + f'\nallsel,all\n*vget,dz(1),node,1,u,z\nesel,s,type,,1\netable,erase\nshell,top\netable,st,s,eqv\nshell,bot\netable,sb,s,eqv\n'
              f'*vget,s1(1),elem,1,etab,st\n*vget,s2(1),elem,1,etab,sb\nallsel,all\n'
              f'*cfopen,{nombre}_w{k},txt\n*vwrite,dz(1)\n(e16.8)\n*cfclos\n*cfopen,{nombre}_s{k},txt\n*vwrite,s1(1),s2(1)\n(2e16.8)\n*cfclos\n')
        w('fini\n')
    c, b = n(nx//2, ny//2), n(nx//2, 0)
    w(f'd,{c},ux,0\nd,{c},uy,0\nd,{b},ux,0\nfini\n/solu\nantype,static\nnlgeom,off\nautots,off\nnsubst,1\nneqit,100\ncnvtol,f,,1e-4\noutres,all,last\n')
    xc, yc = (np.arange(nx) + .5)*h, (np.arange(ny) + .5)*h; Xc, Yc = np.meshgrid(xc, yc)
    pieza = (Xc >= 50) & (Xc <= 940) & (Yc <= 385); sust = (Xc >= 370) & (Xc <= 620) & (Yc >= 120) & (Yc <= 270)
    casos = [('peso, apoyos del STEP', None, 'pieza')]
    for ti in INSTANTES:
        casos.append((f'termico, t = {ti} s', ti, 'sust'))
        if ti == INSTANTES[0]: casos.append((f'termico + pieza, t = {ti} s', ti, 'pieza'))
    casos.append(('peso, borde tambien apoyado', None, 'pieza'))
    previo = None
    for k, (nom, ti, carga) in enumerate(casos, 1):
        if k == len(casos):                              # el ultimo caso agrega los apoyos del borde exterior
            salida(range(1, k)); w('/prep7\ntype,2\nreal,2\n')
            for q in range(len(step) + 1, len(ap) + 1): resorte(q)
            w('fini\n/solu\nantype,static,new\nnlgeom,off\nautots,off\nnsubst,1\nneqit,100\ncnvtol,f,,1e-4\noutres,all,last\n')
        w(f'! caso {k}: {nom}\n' + 'sfedele,all,all,all\n' + ('' if ti == previo else 'bfedele,all,all\n'))
        p = P_PLACA + np.where(pieza, P_PIEZA, 0)*(carga == 'pieza') + np.where(sust, P_SUST, 0)*(carga == 'sust')
        for i, v in enumerate(p.ravel(), 1): w(f'sfe,{i},2,pres,1,{v:.6g}\n')
        if ti is not None and ti != previo:
            tc, T = min(campos, key=lambda q: abs(q[0] - ti)); F = perfil(T.astype(float))
            for i, f in enumerate(F.reshape(9, -1).T, 1):
                if abs(f - T0).max() > .05:
                    for q in range(9): w(f'bfe,{i},temp,{4*q+1},' + ','.join(['%.2f' % f[q]]*4) + '\n')
        previo = ti
        w(f'time,{k}\nsolve\n')
    salida([len(casos)])
    w('/exit,nosave\n'); o.close(); return casos


if __name__ == '__main__':
    for i, c in enumerate(escribe(pickle.load(open(sys.argv[1], 'rb'))), 1): print(i, c[0])
