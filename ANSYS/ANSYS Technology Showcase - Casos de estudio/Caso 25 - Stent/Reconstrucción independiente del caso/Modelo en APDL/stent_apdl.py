"""Stent dentro de la arteria con placa: cuarto de tubo (90 grados) con simetria ciclica o tubo completo.
Escribe un archivo de entrada de Mechanical APDL. Uso: python stent_apdl.py
Mismas dimensiones, materiales, cargas y elementos del modelo completo (carpeta "Modelo en ANSYS")."""
import math

R0, R1, R2, Z0, Z1 = 1.6, 2.1, 2.5, -3.0, 18.0     # mm: lumen, interfaz placa-arteria, exterior, extremos del vaso
RS, D, NA, PASO = 1.75, 0.10, 10, 1.5              # stent: radio, alambre, anillos, distancia entre anillos
ZA, ZB, TA, TB = 0.30, 1.20, 4.5, 18.0             # tramo recto del puntal (mm, grados)
CASOS = {  # E y nu de la placa, presion del balon, plasticidad, rigidez del contacto, subpasos del paso 4, tolerancia, semi-implicito
    'normal':       dict(E=2.19, nu=0.49, p=0.10, fkn=-21.9, sub=(30, 3000, 30),   tol=None, semi=False),
    'densa':        dict(E=12.0, nu=0.30, p=0.35, fkn=-21.9, sub=(60, 30000, 30),  tol=0.02, semi=False),
    'densa_semi':   dict(E=12.0, nu=0.30, p=0.35, fkn=-21.9, sub=(60, 3000, 30),   tol=0.02, semi=True),
    'densa_din':    dict(E=12.0, nu=0.30, p=0.35, fkn=-21.9, sub=(60, 30000, 30),  tol=0.01, semi=False, masa=1e4)}


def onda(ne):
    """Media corona desarrollada: ne tramos entre la punta inferior (0 grados) y la superior (22,5 grados)."""
    sa = math.radians(TA)*RS; m = (math.radians(TB - TA)*RS)/(ZB - ZA); rho = sa*math.sqrt(1 + m*m); zc = ZA + m*sa
    f = math.asin(sa/rho); p = [(math.degrees(rho*math.sin(f*i/200)/RS), zc - rho*math.cos(f*i/200)) for i in range(201)]
    p += [(TA + t/200*(TB - TA), ZA + t/200*(ZB - ZA)) for t in range(1, 200)] + [(22.5 - a, 1.5 - z) for a, z in p[:201]][::-1]
    s = [0]
    for (a, z), (b, w) in zip(p, p[1:]): s.append(s[-1] + math.hypot(math.radians(b - a)*RS, w - z))
    q = []; j = 0
    for i in range(ne + 1):
        t = s[-1]*i/ne
        while j < len(s) - 2 and s[j+1] < t: j += 1
        u = (t - s[j])/(s[j+1] - s[j]); q.append((p[j][0] + u*(p[j+1][0] - p[j][0]), p[j][1] + u*(p[j+1][1] - p[j][1])))
    return q


def modelo(nt=8, nr=3, nz=100, ne=16, cuartos=1):
    """nt: divisiones por cuarto. cuartos=1 usa simetria ciclica; cuartos=4 arma el tubo completo."""
    nt, lleno, ang = nt*cuartos, cuartos == 4, 90.0*cuartos
    N, X = {}, []                                       # clave -> numero de nodo; (radio, angulo, z)
    def nodo(c, r, a, z):
        if c not in N: X.append((r, a, z)); N[c] = len(X)
        return N[c]
    rad = [R0 + (R1 - R0)*j/nr for j in range(nr)] + [R1 + (R2 - R1)*j/nr for j in range(nr + 1)]
    for k in range(nz + 1):
        for j, r in enumerate(rad):
            for i in range(nt + (not lleno)): nodo(('v', i, j, k), r, ang*i/nt, Z0 + (Z1 - Z0)*k/nz)
    V = lambda i, j, k: N[('v', i % nt if lleno else i, j, k)]
    placa, art = [], []
    for k in range(nz):
        for j in range(2*nr):
            for i in range(nt):
                (placa if j < nr else art).append([V(i, j, k), V(i, j+1, k), V(i+1, j+1, k), V(i+1, j, k), V(i, j, k+1), V(i, j+1, k+1), V(i+1, j+1, k+1), V(i+1, j, k+1)])
    pres = [[V(i, 0, k), V(i, 0, k+1), V(i+1, 0, k+1), V(i+1, 0, k)] for k in range(nz) for i in range(nt)]
    for k in range(0 if lleno else nz + 1):             # franja repetida a cada lado, casi sin rigidez: sostiene el contacto si el alambre se corre fuera del cuarto
        for j in (0, 1): nodo(('f', -1, j, k), rad[j], -90.0/nt, Z0 + (Z1 - Z0)*k/nz); nodo(('f', nt+1, j, k), rad[j], 90 + 90.0/nt, Z0 + (Z1 - Z0)*k/nz)
    F = lambda i, k, j=0: N[('f', i, j, k)] if i in (-1, nt+1) and not lleno else V(i, j, k)
    franja = [[F(i, k), F(i, k, 1), F(i+1, k, 1), F(i+1, k), F(i, k+1), F(i, k+1, 1), F(i+1, k+1, 1), F(i+1, k+1)] for k in range(0 if lleno else nz) for i in (-1, nt)]
    blanco = [[F(i, k), F(i, k+1), F(i+1, k+1), F(i+1, k)] for k in range(nz) for i in (range(nt) if lleno else range(-1, nt+1))]
    W = onda(ne); zp = W[0][1]; vigas, medios = [], [[], []]
    for k in range(NA):
        fase = 0 if k % 2 == 0 else 1                   # en medias coronas
        for b in range(4*cuartos):
            sube = (b - fase) % 2 == 0
            q = W if sube else [(22.5 - a, z) for a, z in W][::-1]
            ids = [nodo(('s', k, (b*ne + i) % (16*ne) if lleno else b*ne + i), RS, 22.5*b + a, k*PASO + z) for i, (a, z) in enumerate(q)]
            vigas += list(zip(ids, ids[1:]))
            if k in (0, NA - 1): medios[k > 0].append(ids[ne//2])
    for k in range(NA - 1):
        fase = 0 if k % 2 == 0 else 1
        for b in [(fase + 1 + (2 if (k//2) % 2 else 0)) % 4 + 4*c for c in range(cuartos)]:
            a, c = N[('s', k, b*ne)], N[('s', k+1, b*ne)]
            assert abs(X[a-1][2] - (k*PASO + 1.5 - zp)) < 1e-9 and abs(X[c-1][2] - ((k+1)*PASO + zp)) < 1e-9, k
            vigas.append((a, c))
    cp3 = [[V(0, j, k), V(nt, j, k)] for k in range(nz + 1) for j in range(2*nr + 1)]
    if not lleno: cp3 += [[V(nt-1, j, k), F(-1, k, j)] for k in range(nz + 1) for j in (0, 1)] + [[V(1, j, k), F(nt+1, k, j)] for k in range(nz + 1) for j in (0, 1)]
    cp6 = [] if lleno else [[N[('s', k, 0)], N[('s', k, 4*ne)]] for k in range(NA)]
    if lleno: cp3, cp6 = [], []
    ext = []                                            # extremos de la arteria, con peso por area
    for k in (0, nz):
        L = []
        for j in range(nr, 2*nr + 1):
            w = rad[j]*(0.5 if j in (nr, 2*nr) else 1.0)
            L += [(V(i, j, k), w) for i in range(nt)]
        ext.append(L)
    ext += [[(n, 1.0) for n in L] for L in medios]
    return X, placa, art, franja, vigas, blanco, pres, cp3, cp6, ext, (nt, nz)


def escribe(nombre, c, malla):
    X, placa, art, franja, vigas, blanco, pres, cp3, cp6, ext, (nt, nz) = malla
    L = ['/batch', '/title,Stent en arteria con placa: caso ' + nombre, '/units,mpa', '/prep7', 'shpp,off,,nowarn', 'etcon,set', '/nopr',
         'et,1,185', 'keyopt,1,2,0', 'et,2,185', 'keyopt,2,2,3', 'keyopt,2,6,1', 'et,3,188', 'keyopt,3,3,2', 'et,4,177', 'et,5,170', 'et,10,154', 'keyopt,10,7,0',
         'keyopt,4,2,0', 'keyopt,4,3,0', 'keyopt,4,14,1', 'keyopt,4,11,0', 'keyopt,4,12,0', 'keyopt,4,9,0', 'keyopt,4,7,1', 'keyopt,4,10,2',
         'r,1', 'r,3', 'r,4', 'r,10', 'rmodif,4,3,%g' % c['fkn'],
         'mp,ex,1,%g' % c['E'], 'mp,nuxy,1,%g' % c['nu'], 'mp,dens,1,1.45e-9', 'mp,dens,2,1.066e-9', 'tb,hype,2,1,5,moon', 'tbdata,1,0.0189,0.00275,0.59043,0.8572,0,1.847575058',
         'mp,ex,6,1e-5', 'mp,nuxy,6,0.3', 'mp,dens,6,1.45e-12', 'mp,ex,3,200000', 'mp,nuxy,3,0.3', 'mp,dens,3,8e-9', 'tb,biso,3,1', 'tbdata,1,207,692', 'sectype,3,beam,csol', 'secdata,%g' % (D/2), 'secoffset,cent', 'csys,1']
    L += ['n,%d,%.10g,%.10g,%.10g' % (i+1, r, a, z) for i, (r, a, z) in enumerate(X)]
    L += ['nrotat,all']
    for t, m, r, s, E in ((1, 1, 1, 1, placa), (2, 2, 1, 1, art), (1, 6, 1, 1, franja), (3, 3, 3, 3, vigas), (4, 4, 4, 1, vigas), (5, 4, 4, 1, blanco), (10, 1, 10, 1, pres)):
        L += ['type,%d' % t, 'mat,%d' % m, 'real,%d' % r, 'secnum,%d' % s]
        if t == 5: L += ['tshap,quad']
        L += ['e,' + ','.join(map(str, e)) for e in E]
    n = 0
    for g, dofs in ((cp3, ('ux', 'uy', 'uz')), (cp6, ('ux', 'uy', 'uz', 'rotx', 'roty', 'rotz'))):
        for q in g:
            for d in dofs: n += 1; L.append('cp,%d,%s,%s' % (n, d, ','.join(map(str, q))))
    n = 0
    for q in ext:                                       # promedio nulo del desplazamiento axial y del tangencial
        cs = {a: (math.cos(math.radians(X[a-1][1])), math.sin(math.radians(X[a-1][1]))) for a, w in q}
        ec = [[(a, d, w) for a, w in q] for d in ('uz', 'uy')]
        if nt >= 32:                                    # tubo completo: tampoco se traslada de lado ni cabecea
            ec += [[t for a, w in q for t in ((a, 'ux', w*cs[a][0]), (a, 'uy', -w*cs[a][1]))], [t for a, w in q for t in ((a, 'ux', w*cs[a][1]), (a, 'uy', w*cs[a][0]))],
                   [(a, 'uz', w*cs[a][0]) for a, w in q], [(a, 'uz', w*cs[a][1]) for a, w in q]]
        for e in ec:
            e = [t for t in e if abs(t[2]) > 1e-9]; n += 1
            for i in range(0, len(e), 3): L.append('ce,%d,0,' % n + ','.join('%d,%s,%.6g' % t for t in e[i:i+3]))
    L += ['*dim,pb,table,5,1,1,time', '*taxis,pb(1),1,0,1,2,3,4'] + ['pb(%d,1,1)=%g' % (i+1, v) for i, v in enumerate((0, c['p'], c['p'], c['p'], 0.0133))]
    if c.get('masa'): L += ['mp,dens,%d,%g' % (m, d*c['masa']) for m, d in ((1, 1.45e-9), (2, 1.066e-9), (3, 8e-9))]
    L += ['allsel,all', 'csys,0', 'fini', '/solu', 'antype,%s' % ('trans' if c.get('masa') else 'static'), 'nlgeom,on', 'eqslv,sparse', 'cncheck,dmp', 'rescontrol,define,none,none']
    if c['semi']: L += ['semiimplicit']
    if c.get('masa'): L += ['trnopt,full', 'timint,off']      # los pasos 1 a 3 son estaticos
    L += ['nropt,full', 'esel,s,type,,4', 'ekill,all', 'esel,s,type,,10', 'sfe,all,1,pres,1,%pb%', 'allsel,all',
          'outres,erase', 'outres,all,none', 'outres,nsol,last', 'outres,rsol,last', 'outres,strs,last', 'outres,epel,last', 'outres,eppl,last', 'outres,cont,last',
          'autots,on', 'nsubst,20,20,20', 'time,1', 'solve',
          'esel,s,type,,4', 'ealive,all', 'allsel,all', 'nsubst,2,2,2', 'time,2', 'solve', 'nsubst,1,1,1', 'time,3', 'solve',
          'nsubst,%d,%d,%d' % c['sub'], 'time,4'] + ['outres,%s,-20' % s for s in ('nsol', 'rsol', 'strs', 'epel', 'eppl', 'cont')]
    if c.get('masa'): L += ['timint,on', 'tintp,quas', 'deltim,0.01,1e-7,0.0333']   # paso 4: dinamico implicito con masa escalada, para seguir los saltos
    elif not c['semi']: L += ['stabilize,constant,energy,0.1,no,0.2']
    if c['tol']: L += ['cnvtol,f,,%g,2' % c['tol'], 'cnvtol,m,,%g,2' % c['tol'], 'cnvtol,u,,0.05', 'neqit,%d' % (25 if c.get('masa') else 40)]
    L += ['solve', 'fini', '/post1', 'rsys,1', '*get,nm,node,0,num,max', '*dim,rr,array,nm,5', '*vfill,rr(1,1),ramp,1,1']
    for k in (1, 4):                                    # desplazamientos cilindricos y von Mises de cada nodo
        L += ['set,%s' % ('1,last' if k == 1 else 'last'), '*get,tt,active,0,set,time', 'allsel,all'] + ['*vget,rr(1,%d),node,1,u,%s' % (i+2, d) for i, d in enumerate('xyz')]
        L += ['esel,s,type,,1,2', 'esel,u,mat,,6', 'nsle,s', '*vget,rr(1,5),node,1,s,eqv', 'allsel,all',
              '*cfopen,%s_p%d,txt' % (nombre, k), '*vwrite,tt', "('TIEMPO ',F12.6)", '*vwrite,rr(1,1),rr(1,2),rr(1,3),rr(1,4),rr(1,5)', '(F9.0,4E16.7)', '*cfclos']
    L += ['/graphics,power', '/eshape,1', '/show,png', 'set,last', 'esel,s,type,,3', 'nsle,s', 'plnsol,s,eqv', '*get,sa,plnsol,0,max', 'plnsol,eppl,eqv', '*get,ea,plnsol,0,max', '/show,close',
          'allsel,all', '*cfopen,%s_alambre,txt' % nombre, '*vwrite,tt,sa,ea', '(3E16.7)', '*cfclos', 'fini', '/exit,nosave']
    open(nombre + '.inp', 'w', newline='\r\n').write('\n'.join(L) + '\n')
    return len(X), len(placa) + len(art), len(vigas), len(cp3), len(cp6)


if __name__ == '__main__':
    M = modelo()
    for n, c in CASOS.items(): print(n, 'nodos, solidos, vigas, acoples:', escribe(n, c, M))
    print('densa_tubo', escribe('densa_tubo', CASOS['densa_din'], modelo(cuartos=4)))
