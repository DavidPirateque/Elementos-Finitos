"""Simulador del stent: arteria con placa (FEM 1D de cilindro.py) + stent como resorte radial.

    python simulador_stent.py            ventana con controles
    python simulador_stent.py --tabla    solo la comparación con ANSYS

La rigidez del resorte se calibró con dos corridas en ANSYS Mechanical (acero y Nitinol).
La proporción con el número de anillos no está comprobada con ANSYS.
El cuaderno 'Simulador del stent.ipynb' contiene el mismo modelo con la verificación y la comparación con ANSYS."""
import sys
import numpy as np
import cilindro as c

K0, HUECO, ALAMBRE = 1.244, 0.0076, 112.0   # MPa/mm, mm, MPa/(GPa·mm)
BASE = dict(E=200., d=0.10, n=10, Rs=1.75, Ep=2.19, nup=0.49, pB=100., pb=13.3)  # GPa, mm, -, mm, MPa, -, kPa, kPa


def curva(Ep, nup, Pmax, pasos=16):
    """Radio interno y esfuerzo de von Mises en la pared para presiones de 0 a Pmax (MPa)."""
    C = c.Cilindro(4, 2, E=Ep, nu=nup); P = np.linspace(0, Pmax, pasos + 1); r, vm = [c.RI], [0.]
    u = np.zeros(C.R.size); h = 1e-30
    for q in P[1:]:
        for _ in range(40):
            f = C.residuo(u, q)
            if np.abs(f).max() < 1e-10: break
            K = np.empty((u.size, u.size))
            for j in range(u.size):
                v = u.astype(complex); v[j] += 1j*h; K[:, j] = C.residuo(v, q).imag/h
            u = u - np.linalg.solve(K, f)
        else: raise RuntimeError('La arteria se abre demasiado: baja la presión del balón')
        _, Rg, _, _, _, s = C.campos(u, 0); m = np.sqrt(1.5*((s - s.mean(0))**2).sum(0)); x = Rg + u[:3] @ C.N
        r.append(c.RI + u[0]); vm.append(m[0] + (m[0] - m[1])/(x[0] - x[1])*(r[-1] - x[0]))
    return P, np.array(r), np.array(vm)


def corre(**k):
    q = {**BASE, **k}; pb = q['pb']/1000; P, r, vm = curva(q['Ep'], q['nup'], max(q['pB']/1000, 0.1))
    en = lambda p, y: np.interp(p, P, y)
    K = K0*q['E']/200*(q['d']/0.1)**4*q['n']/10; Rt = q['Rs'] + HUECO
    a, b = pb, P[-1]                                   # equilibrio: presión total = sangre + stent
    for _ in range(50):
        m = (a + b)/2
        if m - pb - K*max(0, Rt - en(m, r)) > 0: b = m
        else: a = m
    libre, final = en(pb, r), en(a, r); cede = max(0, Rt - final) if Rt > libre else 0.
    return dict(sin_stent=libre, balon=en(q['pB']/1000, r), radio=final, esfuerzo=en(a, vm), cede=cede,
                alambre=ALAMBRE*q['E']*cede*q['d']/0.1, caudal=(final/libre)**4, curva=(P, r), K=K, Rt=Rt, pb=pb)


def tabla():
    a, n = corre(), corre(E=75.)
    print(f"{'':34}{'Python':>9}{'ANSYS':>9}")
    for t, v, w in (('Balón: radio (mm)', a['balon'], 1.94), ('Acero: radio (mm)', a['radio'], 1.730), ('Nitinol: radio (mm)', n['radio'], 1.708),
                    ('Acero: esfuerzo máx. pared (MPa)', a['esfuerzo'], .199), ('Nitinol: esfuerzo máx. pared (MPa)', n['esfuerzo'], .167)):
        print(f'{t:34}{v:9.3f}{w:9.3f}')


def ventana(guardar=None):
    import matplotlib.pyplot as plt
    from matplotlib.widgets import Slider, Button
    f = plt.figure('Simulador del stent', figsize=(12, 7)); g = f.add_axes([.07, .42, .40, .50]); s = f.add_axes([.52, .42, .44, .50])
    S = {}
    for i, (k, t, a, b) in enumerate((('E', 'Rigidez del metal (GPa)', 20, 250), ('d', 'Grosor del alambre (mm)', .05, .2), ('n', 'Anillos', 4, 16), ('Rs', 'Radio del stent (mm)', 1.62, 1.92),
                                      ('Ep', 'Rigidez de la placa (MPa)', .5, 12), ('pB', 'Balón (kPa)', 30, 160), ('pb', 'Sangre (kPa)', 8, 24))):
        S[k] = Slider(f.add_axes([.24 + .47*(i//4), .27 - .06*(i % 4), .20, .03]), t, a, b, valinit=BASE[k], valstep=1 if k == 'n' else None, color='#c4182b')

    def pinta(_=None):
        try: o = corre(**{k: v.val for k, v in S.items()})
        except RuntimeError as e: g.set_title(str(e)); f.canvas.draw_idle(); return
        P, r = o['curva']; x = np.linspace(-10.5, 10.5, 400); z = .5 - .5*np.tanh((abs(x) - 8)/.7); y = o['sin_stent']*(1 - z) + o['radio']*z
        g.clear(); g.plot(r, P*1000, color='#c4182b', lw=2.5, label='Lo que pide la arteria')
        R = np.linspace(r[0], r[-1], 400); g.plot(R, 1000*(o['pb'] + o['K']*np.maximum(0, o['Rt'] - R)), color='#444', lw=2, label='Sangre + stent')
        g.plot(o['radio'], np.interp(o['radio'], r, P)*1000, 'o', ms=10, color='#2a0c12'); g.set(xlabel='Radio (mm)', ylabel='Presión (kPa)', ylim=(0, 1000*P[-1]), title='Donde se cruzan, queda la arteria'); g.legend(frameon=False)
        s.clear(); m = np.sqrt(y**2 + 2.1**2 - 1.6**2); w = np.sqrt(y**2 + 2.5**2 - 1.6**2)
        for q in (1, -1): s.fill_between(x, q*y, q*m, color='#e2b45c'); s.fill_between(x, q*m, q*w, color='#b23340')
        s.fill_between(x, -y, y, color='#f6d3cd'); u = np.linspace(-7.5, 7.5, 2000); n = int(S['n'].val)
        s.plot(u, (o['Rt'] - HUECO - o['cede'])*np.sin(u*np.pi*n/7.5), color='#5b6670', lw=20*S['d'].val)
        s.set(aspect='equal', xlabel='mm', title=f"Radio {o['radio']:.2f} mm   Sangre {100*(o['caudal']-1):+.0f} %   Pared {o['esfuerzo']:.3f} MPa   Alambre {o['alambre']:.0f} MPa"); f.canvas.draw_idle()
    for v in S.values(): v.on_changed(pinta)
    b = Button(f.add_axes([.71, .06, .20, .05]), 'Volver al caso del Showcase'); b.on_clicked(lambda e: [v.reset() for v in S.values()]); pinta()
    if guardar: f.savefig(guardar, dpi=110)
    else: plt.show()


if __name__ == '__main__':
    if '--tabla' in sys.argv: tabla()
    else: tabla(); ventana(sys.argv[2] if '--guardar' in sys.argv else None)
