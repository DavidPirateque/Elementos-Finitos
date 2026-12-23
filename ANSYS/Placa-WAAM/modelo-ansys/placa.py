"""Placa de sustrato y placa base de la máquina WAAM: modelo térmico transitorio para Mechanical APDL.

Réplica, con elementos finitos, del modelo de volúmenes finitos de Jorge Nicolás Garzón Acevedo
(WAAM_Analisis_Termico_Placas_V2.ipynb). Mismas celdas, propiedades, fuente de Goldak, pérdidas,
contacto y criterio de interpase. Se modela la mitad: la línea del cordón es plano de simetría.

Uso: python placa.py [pasadas] [dt del arco, s] [nombre]
Unidades SI y grados Celsius.
"""
import sys
import numpy as np

# datos del cuaderno
Lx, Ly, ts, ds, nzs = 0.250, 0.150, 0.0127, 0.0025, 8            # sustrato
Bx, By, tb, db, nzb = 0.990, 0.390, 0.009525, 0.005, 4           # placa base
Q, v, x1, x2 = 2048.0, 0.13/60, 0.05, 0.20                       # arco
af, ar, b, c, ff, fr = 0.004, 0.008, 0.004, 0.005, 0.6, 1.4      # Goldak
RHO, SB, TINF, HCONT, TINT = 7850.0, 5.670374419e-8, 25.0, 1000.0, 120.0


def k_acero(T):
    return np.where(T > 1500, 54.6, np.where(T < 800, 54 - 3.33e-2*T, 27.3))


def cp_acero(T):
    T = np.clip(T, 20.0, None)
    c_ = np.where(T < 600, 425 + .773*T - 1.69e-3*T**2 + 2.22e-6*T**3,
         np.where(T < 735, 666 + 13002/(738 - np.minimum(T, 734)),
         np.where(T < 900, 545 + 17820/(np.maximum(T, 736) - 731), 650.0)))
    return np.where((T >= 1450) & (T <= 1520), c_ + 2.7e5/70, c_)


def tabla(prop, mat, T, V):
    s = 'mptemp\n'
    for i in range(0, len(T), 6):
        s += f'mptemp,{i+1},' + ','.join(f'{t:g}' for t in T[i:i+6]) + '\n'
    for i in range(0, len(T), 6):
        s += f'mpdata,{prop},{mat},{i+1},' + ','.join(f'{t:.7g}' for t in V[i:i+6]) + '\n'
    return s


def bloque(x, y, z):
    """Nodos y hexaedros de un bloque; devuelve coordenadas y conectividad con índice (k, j, i)."""
    n = np.arange(len(x)*len(y)*len(z)).reshape(len(z), len(y), len(x))
    Z, Y, X = np.meshgrid(z, y, x, indexing='ij')
    h = lambda k, j, i: n[k:k+len(z)-1, j:j+len(y)-1, i:i+len(x)-1]
    e = np.stack([h(0, 0, 0), h(0, 0, 1), h(0, 1, 1), h(0, 1, 0), h(1, 0, 0), h(1, 0, 1), h(1, 1, 1), h(1, 1, 0)], -1)
    return np.c_[X.ravel(), Y.ravel(), Z.ravel()], n, e


def escribe(pasadas=6, dt=0.5, nombre='placa', enfriamiento=1800.0):
    xs, ys, zs = np.linspace(0, Lx, 101), np.linspace(0, Ly/2, 31), np.linspace(0, ts, nzs + 1)
    x0 = -(Bx - Lx)/2
    xb, yb, zb = np.linspace(x0, x0 + Bx, 199), np.linspace(0, By/2, 40), np.linspace(-tb, 0, nzb + 1)
    Ps, ns, es = bloque(xs, ys, zs)
    Pb, nb, eb = bloque(xb, yb, zb)
    nb, eb = nb + len(Ps), eb + len(Ps)
    P = np.r_[Ps, Pb]
    # los nodos de monitoreo van primero: dos filas junto a la línea del cordón
    mon = np.concatenate([ns[8, 0], ns[8, 1], ns[7, 0], ns[7, 1], ns[1, 0], ns[1, 1], ns[0, 0], ns[0, 1],
                          nb[4, 0], nb[4, 1], nb[3, 0], nb[3, 1], nb[1, 0], nb[1, 1], nb[0, 0], nb[0, 1]])
    resto = np.setdiff1d(np.arange(len(P)), mon)
    num = np.empty(len(P), int); num[np.r_[mon, resto]] = np.arange(1, len(P) + 1)
    ns, es, nb, eb, P = num[ns], num[es], num[nb], num[eb], P[np.r_[mon, resto]]
    np.savez(f'{nombre}_malla.npz', ns=ns, nb=nb, P=P, nmon=len(mon))

    o = open(f'{nombre}.inp', 'w'); w = o.write
    w(f'''/batch
/nopr
/title,Placa de sustrato WAAM: {pasadas} pasadas, dt = {dt:g} s
/config,nres,20000
/prep7
et,1,70
keyopt,1,2,1            ! coeficiente de pérdida a la temperatura de la superficie
et,2,174
keyopt,2,1,2            ! contacto solo térmico
keyopt,2,12,5           ! siempre unido
et,3,170
r,1
r,5
rmodif,5,14,{HCONT:g}     ! conductancia de contacto, W/m2K
''')
    Tk = np.array([0, 200, 400, 600, 799, 801, 1200, 1400, 1600, 6000.])       # el salto de k en 1500 grados se reparte entre 1400 y 1600
    w(tabla('kxx', 1, Tk, k_acero(Tk)))
    Te = np.unique(np.r_[0, 20, np.arange(50, 600, 50), np.arange(600, 700, 20), np.arange(700, 725, 5), np.arange(725, 746, 1.5),
                         np.arange(746, 770, 4), np.arange(770, 900, 20), 900, 901, 1000, 1200, 1449, 1450, 1520, 1521, 2000, 6000])
    fino = np.linspace(0, 6000, 1200001); H = np.r_[0, np.cumsum(RHO*(cp_acero(fino[1:]) + cp_acero(fino[:-1]))/2*np.diff(fino))]
    w(tabla('enth', 1, Te, np.interp(Te, fino, H)))
    Th = np.unique(np.r_[np.arange(0, 400, 25), np.arange(400, 1600, 50), np.arange(1600, 6001, 200)])
    for m, h, e in ((11, 10, .8), (12, 10, .7), (13, 5, .7)):
        a, g = Th + 273.15, TINF + 273.15
        w(tabla('hf', m, Th, h + e*SB*(a**2 + g**2)*(a + g)))
    for i, p in enumerate(P, 1):
        w('n,%d,%.7g,%.7g,%.7g\n' % (i, *p))
    ne = 0; ide = []
    w('type,1\nmat,1\nreal,1\n')
    for e in (es, eb):
        q = e.reshape(-1, 8); ide.append(np.arange(ne + 1, ne + 1 + len(q)).reshape(e.shape[:3])); ne += len(q)
        for f in q:
            w('e,' + ','.join(map(str, f)) + '\n')
    is_, ib = ide
    # contacto: cara inferior del sustrato contra la cara superior de la placa base bajo la huella
    w('type,2\nreal,5\nmat,1\n')
    for f in es[0].reshape(-1, 8):
        w('e,%d,%d,%d,%d\n' % (f[0], f[3], f[2], f[1]))
    w('type,3\nreal,5\n')
    hu = (slice(0, 15), slice(74, 124))
    for f in eb[-1][hu].reshape(-1, 8):
        w('e,%d,%d,%d,%d\n' % (f[4], f[5], f[6], f[7]))

    def perdida(el, cara, mat):
        for i in np.ravel(el):
            w(f'sfe,{i},{cara},conv,1,-{mat}\nsfe,{i},{cara},conv,2,{TINF:g}\n')
    libre = np.ones(ib.shape[1:], bool); libre[hu] = False
    perdida(is_[-1], 6, 11); perdida(is_[:, -1], 4, 11); perdida(is_[:, :, -1], 3, 11); perdida(is_[:, :, 0], 5, 11)
    perdida(ib[-1][libre], 6, 12); perdida(ib[:, -1], 4, 12); perdida(ib[:, :, -1], 3, 12); perdida(ib[:, :, 0], 5, 12)
    perdida(ib[0], 1, 13)

    nm = len(mon)
    w(f'''fini
*create,guarda,mac      ! escribe las temperaturas de los nodos de monitoreo
*vget,tv(1),node,1,temp
*cfopen,{nombre}_mon,txt,,append
*vwrite,tt,arco,ip
('T',f12.4,f4.0,f4.0)
*vwrite,tv(1)
(f9.3)
*cfclos
tc=0
*do,i,21,80             ! temperatura máxima en la línea del cordón, en el centro de las celdas
s_=tv(i)+tv(i+1)+tv(101+i)+tv(102+i)+tv(202+i)+tv(203+i)+tv(303+i)+tv(304+i)
tc=max(tc,s_/8)
*enddo
*end
*create,foto,mac        ! escribe el campo completo
*vget,tn(1),node,1,temp
*cfopen,{nombre}_foto_%arg1%,txt
*vwrite,tn(1)
(f9.3)
*cfclos
*end
*create,enfria,mac      ! enfría hasta el interpase (arg1) o durante un tiempo (arg2)
bfedele,all,hgen
arco=0
esp=0
dtt=0.5
*do,j,1,2000
tv0=tc
tt=tt+dtt
esp=esp+dtt
time,tt
solve
*use,guarda.mac
*if,arg1,gt,0,then
*if,tc,le,arg1+0.02,exit
raz=(tv0-tc)/dtt
dtt=min(dtt*1.2,5)
*if,raz,gt,1e-6,then
dtt=min(dtt,max((tc-arg1)/raz,0.05))
*endif
*else
*if,esp,ge,arg2-0.01,exit
dtt=min(dtt*1.2,60,arg2-esp)
*endif
*enddo
*cfopen,{nombre}_pas,txt,,append
*vwrite,ip,tt,esp,tc
(f4.0,3f12.3)
*cfclos
*end
*dim,tv,array,{nm}
*dim,tn,array,{len(P)}
tt=0
tc=0
/solu
antype,trans
trnopt,full
timint,on
tintp,,,,1              ! Euler implícito
tunif,{TINF:g}
kbc,1
autots,on
nsubst,1,50,1
neqit,30
lnsrch,on               ! amortigua la oscilación entre iteraciones por el calor latente
cnvtol,heat,,0.005
outres,all,none
outres,nsol,last
''')
    # arco: potencia por celda, normalizada para que la mitad del modelo reciba Q/2
    X = (xs[:-1] + ds/2)[None, None, :]; Y = (ys[:-1] + ds/2)[None, :, None]; Z = (ts - zs[:-1] - ts/nzs/2)[:, None, None]
    tarc = (x2 - x1)/v; n = int(round(tarc/dt)); h = tarc/n; Vc = ds*ds*ts/nzs
    for p in range(pasadas):
        d = 1 if p % 2 == 0 else -1
        w(f'ip={p+1}\n')
        for i in range(n):
            q = 0
            for g in (.125, .375, .625, .875):          # promedio de la posición del arco dentro del paso
                s = (i + g)*h*v; xa = x1 + s if d > 0 else x2 - s
                xi = (X - xa)*d
                a, f = np.where(xi >= 0, af, ar), np.where(xi >= 0, ff, fr)
                g_ = f/a*np.exp(-3*xi**2/a**2 - 3*Y**2/b**2 - 3*Z**2/c**2)
                q = q + g_/g_.sum()/4
            q = np.where(q > 1e-5*q.max(), q, 0); q *= Q/2/q.sum()/Vc
            w('arco=1\nbfedele,all,hgen\n')
            for e, val in zip(is_[q > 0], q[q > 0]):
                w(f'bfe,{e},hgen,,{val:.6g}\n')
            w(f'tt=tt+{h:.8g}\ntime,tt\nsolve\n*use,guarda.mac\n')
        if p in (0, pasadas - 1): w(f'*use,foto.mac,{p+1}1\n')
        ultima = p == pasadas - 1 and pasadas > 1
        w(f'*use,enfria.mac,0,{enfriamiento:g}\n' if ultima else f'*use,enfria.mac,{TINT:g},0\n')
        if p in (0, pasadas - 1): w(f'*use,foto.mac,{p+1}2\n')
    w('fini\n/exit,nosave\n'); o.close()
    print(nombre, 'nodos', len(P), 'elementos', ne, 'pasos por pasada', n, 'monitoreo', nm)


if __name__ == '__main__':
    a = sys.argv[1:]
    escribe(int(a[0]) if a else 6, float(a[1]) if len(a) > 1 else 0.5, a[2] if len(a) > 2 else 'placa')
