"""Gráficas del informe. Uso: python graficas.py (escribe en ../Figuras)."""
import csv, os
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from cilindro import Cilindro

AZUL, NARANJA, AGUA = '#257de0', '#f47230', '#00b894'
TINTA, GRIS, REJ, EJE = '#191919', '#666666', '#e7e7e7', '#c2c2c2'
SAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Figuras')
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': TINTA, 'axes.labelcolor': GRIS,
                     'xtick.color': GRIS, 'ytick.color': GRIS, 'axes.edgecolor': EJE, 'figure.dpi': 200,
                     'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': REJ,
                     'grid.linewidth': .7, 'axes.axisbelow': True, 'axes.titleweight': 'bold', 'axes.titlesize': 11,
                     'axes.titlelocation': 'left', 'xtick.major.size': 0, 'ytick.major.size': 0})
coma = lambda f: (lambda v, _=None: (f % v).replace('.', ','))
punto = dict(marker='o', ms=8, mec='white', mew=1.6)

# Convergencia de malla en ANSYS (paso 4)
nodos = np.array([11888, 26398, 64984])
fig, ax = plt.subplots(1, 2, figsize=(9, 3.7))
for a, y, ref, tit, lim, f, ticks in ((ax[0], [.15923, .15073, .14677], .151238, 'Desplazamiento máximo (mm)', (.135, .172), '%.3f', [.14, .15, .16, .17]),
                               (ax[1], [.21339, .21467, .22373], None, 'Esfuerzo de von Mises máximo (MPa)', (.19, .24), '%.3f', [.19, .20, .21, .22, .23, .24])):
    ref and a.axhline(ref, color=GRIS, lw=1.5, ls=(0, (4, 2.7)))
    if ref: a.text(75000, ref, 'Archivo de ANSYS ' + coma(f)(ref), va='bottom', ha='right', color=GRIS, fontsize=9)
    a.plot(nodos, y, color=AZUL, lw=2, **punto)
    for n, v in zip(nodos, y): a.annotate(coma(f)(v), (n, v), xytext=(-4 if n < 20000 else 0, -17), textcoords='offset points', ha='center', fontsize=9)
    a.set(title=tit, xlabel='Nodos de la malla', ylim=lim, xlim=(0, 75000)); a.grid(axis='x', visible=False)
    a.set_xticks([0, 20000, 40000, 60000]); a.xaxis.set_major_formatter(lambda v, _: f'{v:,.0f}'.replace(',', '.')); a.yaxis.set_major_formatter(coma('%.2f')); a.set_yticks(ticks)
fig.tight_layout(w_pad=3); fig.savefig(SAL + '/grafica-convergencia-malla.png'); plt.close(fig)

# Presión del balón contra radio del lumen: modelo 1D y ANSYS
def curva(E, nu, pmax, n):
    c, P = Cilindro(6, 2, E, nu), np.linspace(0, pmax, n)
    return P, np.array([1.6 + (c.resolver(p, pasos=max(4, int(200*p)))[0] if p else 0) for p in P])
fig, a = plt.subplots(figsize=(7.4, 4.2))
a.axhline(1.75, color=GRIS, lw=1.5, ls=(0, (4, 2.7))); a.text(.4, 1.755, 'Radio del stent 1,75 mm', ha='right', va='bottom', color=GRIS, fontsize=9)
for (E, nu, pm, n), col, nom, (pa, ra), xy in (((2.19, .49, .12, 25), AZUL, 'Placa de referencia, E = 2,19 MPa', (.1, 1.938), (.127, 1.985)),
                                               ((12., .30, .4, 33), NARANJA, 'Placa densa, E = 12 MPa', (.35, 1.822), (.205, 1.685))):
    P, r = curva(E, nu, pm, n); a.plot(P, r, color=col, lw=2, solid_capstyle='round'); a.plot([pa], [ra], color=col, ls='', **punto)
    a.text(*xy, nom, fontsize=9.5)
a.plot([], [], color=GRIS, lw=2, label='Modelo 1D en Python'); a.plot([], [], color=GRIS, ls='', label='ANSYS, zona central', **punto)
a.legend(frameon=False, loc='upper right', fontsize=9, bbox_to_anchor=(1, .82))
a.set(title='Radio interno del vaso según la presión del balón (mm)', xlabel='Presión (MPa)', xlim=(0, .41), ylim=(1.6, 2.05))
a.xaxis.set_major_formatter(coma('%.2f')); a.yaxis.set_major_formatter(coma('%.2f')); a.grid(axis='x', visible=False)
fig.tight_layout(); fig.savefig(SAL + '/presion-radio.png'); plt.close(fig)

# Convergencia h y p del modelo 1D
ref = Cilindro(16, 3).resolver(.1)[0]
fig, a = plt.subplots(figsize=(6.4, 4))
for p, col, ns in ((1, AZUL, (1, 2, 4, 8, 16)), (2, NARANJA, (1, 2, 4, 8, 16)), (3, AGUA, (1, 2, 4))):
    e = [100*abs(Cilindro(n, p).resolver(.1)[0] - ref)/ref for n in ns]; x = [2*n for n in ns]
    print('p =', p, ['%d: %.1e %%' % q for q in zip(x, e)])
    a.loglog(x, e, color=col, lw=2, **punto)
    a.annotate({1: 'Lineal', 2: 'Cuadrático', 3: 'Cúbico'}[p], (x[-1], e[-1]), xytext=(9, 0), textcoords='offset points', va='center')
a.set(title='Error del desplazamiento interno (%)', xlabel='Elementos en el espesor', xticks=[2, 4, 8, 16, 32], xlim=(1.7, 75), yticks=[1e-8, 1e-6, 1e-4, 1e-2, 1])
a.set_xticklabels(['2', '4', '8', '16', '32']); a.set_yticklabels(['10⁻⁸', '10⁻⁶', '10⁻⁴', '0,01', '1']); a.minorticks_off(); a.grid(axis='x', visible=False)
fig.tight_layout(); fig.savefig(SAL + '/convergencia-1d.png')
plt.close(fig)

# Radio interno a lo largo del vaso con el stent implantado (resultados de ANSYS)
filas = list(csv.DictReader(open(os.path.join(SAL, '..', 'Resultados', 'radio_eje.csv')), delimiter=';'))
sin = 1.6 + Cilindro(8, 2).resolver(.0133)[0]
def radio(casos, nombre):
    fig, a = plt.subplots(figsize=(8.2, 3.9))
    a.axvspan(0, 15, color='#f4f4f4', lw=0); a.text(7.5, 1.762, 'Longitud del stent', ha='center', va='center', color=GRIS, fontsize=9)
    a.axhline(sin, color=GRIS, lw=1.5, ls=(0, (4, 2.7))); a.text(7.5, sin + .003, 'Sin stent ' + coma('%.3f')(sin), ha='center', va='bottom', color=GRIS, fontsize=9)
    for caso, col, nom in casos:
        f = [r for r in filas if r['caso'] == caso]; z = [float(r['z_mm']) for r in f]
        a.fill_between(z, [float(r['radio_min_mm']) for r in f], [float(r['radio_max_mm']) for r in f], color=col, alpha=.12, lw=0)
        a.plot(z, [float(r['radio_medio_mm']) for r in f], color=col, lw=2, label=nom)
    a.legend(frameon=False, loc='lower center', ncol=len(casos), fontsize=9)
    a.set(title='Radio interno a presión sanguínea (mm)', xlabel='Posición a lo largo del vaso (mm)', xlim=(-3, 18), ylim=(1.59, 1.77), xticks=range(-3, 19, 3))
    a.yaxis.set_major_formatter(coma('%.2f')); a.grid(axis='x', visible=False)
    fig.tight_layout(); fig.savefig(SAL + '/' + nombre); plt.close(fig)

radio((('acero', AZUL, 'Acero 316L'), ('nitinol', NARANJA, 'Nitinol')), 'radio-eje.png')
radio((('acero', AZUL, 'Acero elástico'), ('acero_plastico', AGUA, 'Acero elastoplástico')), 'radio-plasticidad.png')

# Las dos placas, con acero elastoplastico. El radio sin stent es el del modelo 1D a presion sanguinea
fig, a = plt.subplots(figsize=(8.2, 3.9))
a.axvspan(0, 15, color='#f4f4f4', lw=0)
for caso, col, nom, r0 in (('acero_plastico', AZUL, 'Placa de referencia', sin), ('placa_densa', NARANJA, 'Placa densa', 1.607)):
    f = [r for r in filas if r['caso'] == caso]; z = [float(r['z_mm']) for r in f]
    a.fill_between(z, [float(r['radio_min_mm']) for r in f], [float(r['radio_max_mm']) for r in f], color=col, alpha=.12, lw=0)
    a.plot(z, [float(r['radio_medio_mm']) for r in f], color=col, lw=2, label=nom); a.axhline(r0, color=col, lw=1.2, ls=(0, (4, 2.7)))
a.plot([], [], color=GRIS, lw=1.2, ls=(0, (4, 2.7)), label='Sin stent')
a.legend(frameon=False, loc='upper center', ncol=3, fontsize=9)
a.set(title='Radio interno con el stent implantado, acero elastoplástico (mm)', xlabel='Posición a lo largo del vaso (mm)', xlim=(-3, 18), ylim=(1.585, 1.79), xticks=range(-3, 19, 3), yticks=[1.6, 1.65, 1.7, 1.75])
a.yaxis.set_major_formatter(coma('%.2f')); a.grid(axis='x', visible=False)
fig.tight_layout(); fig.savefig(SAL + '/radio-placa-densa.png'); plt.close(fig)
