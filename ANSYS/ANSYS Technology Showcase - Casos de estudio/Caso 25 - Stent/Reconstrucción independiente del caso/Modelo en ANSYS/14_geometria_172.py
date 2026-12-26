# Python Script, API Version = V271
# Geometria parametrica del caso stent-placa-arteria con el diseno propuesto: alambre de 0,13 mm y radio nominal de 1,72 mm (SpaceClaim, Ansys 2027 R1)
# Medidas en mm (la API trabaja en metros). Eje del vaso = Z.
import math, traceback, System
from System.Collections.Generic import List
import SpaceClaim.Api.V271 as api
from SpaceClaim.Api.V271 import Part, Component, DesignBody, DesignCurve, Window
from SpaceClaim.Api.V271.Geometry import *
from SpaceClaim.Api.V271.Modeler import Body

DIR = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
LOG = open(DIR + r"\log_geometria_rec_172.txt", "w")
def log(t):
    LOG.write(str(t) + "\n"); LOG.flush()
MM = 1e-3
def compartir(parte):
    # topologia compartida: los cuerpos de la parte quedan unidos nodo a nodo
    t = parte.ShareTopology.GetType()
    log("ShareTopology: %s = %s" % (t, parte.ShareTopology))
    if t.IsEnum:
        log(list(System.Enum.GetNames(t)))
        parte.ShareTopology = System.Enum.Parse(t, "Share")
    else:
        parte.ShareTopology = True

# ---------- parametros ----------
R_PLACA, R_ARTERIA, R_EXT = 1.6, 2.1, 2.5   # radios: lumen, interfaz placa-arteria, exterior
Z0, Z1 = -3.0, 18.0                         # el vaso sobresale 3 mm a cada lado del stent
R_STENT, D_ALAMBRE = 1.72, 0.13             # diseno propuesto en la implementacion del caso
N_ANILLOS, PASO = 10, 1.5                   # 10 anillos cada 1.5 mm -> 15 mm
N_CORONAS = 8
Z_A, Z_B = 0.30, 1.20                       # tramo recto del puntal dentro de cada anillo
TH_A, TH_B = 4.5, 18.0                      # grados en Z_A y Z_B
N_UNIONES = 4                               # soldaduras entre anillos vecinos

# ---------- media corona desarrollada (theta en grados, z) ----------
s_a = math.radians(TH_A) * R_STENT
m = (math.radians(TH_B - TH_A) * R_STENT) / (Z_B - Z_A)
RHO = s_a * math.sqrt(1 + m*m)              # radio del arco tangente a los puntales
ZC = Z_A + m * s_a
def media_onda(n_arco=6, n_recta=8):
    """de la punta inferior (theta=0) a la superior (theta=22.5)"""
    p = []
    fin = math.asin(s_a / RHO)
    for i in range(n_arco + 1):
        a = fin * i / n_arco
        p.append((math.degrees(RHO*math.sin(a)/R_STENT), ZC - RHO*math.cos(a)))
    for i in range(1, n_recta):
        t = float(i) / n_recta
        p.append((TH_A + t*(TH_B-TH_A), Z_A + t*(Z_B-Z_A)))
    q = [(22.5 - th, 1.5 - z) for th, z in p[:n_arco+1]]
    return p + q[::-1]
ONDA = media_onda()
MITAD = len(ONDA) // 2

def P(th, z, r=R_STENT):
    a = math.radians(th)
    return Point.Create(r*math.cos(a)*MM, r*math.sin(a)*MM, z*MM)

try:
    doc = Window.ActiveWindow.Document
    raiz = doc.MainPart
    for c in list(raiz.Components): c.Delete()   # permite volver a correr el script
    for p in list(doc.Parts):
        if p != raiz:
            try: p.Delete()
            except: pass
    log("punta z = %.4f" % (ZC - RHO))

    # ---------- vaso ----------
    vaso = Part.Create(doc, "Vaso")
    Component.Create(raiz, vaso)
    marco = Frame.Create(Point.Create(0, 0, Z0*MM), Direction.DirX, Direction.DirY)
    plano = Plane.Create(marco)
    def tubo(ri, re):
        c = Body.ExtrudeProfile(CircleProfile(plano, re*MM, PointUV.Origin, 0.0), (Z1-Z0)*MM)
        h = Body.ExtrudeProfile(CircleProfile(plano, ri*MM, PointUV.Origin, 0.0), (Z1-Z0)*MM)
        c.Subtract(System.Array[Body]([h]))
        return c
    DesignBody.Create(vaso, "Placa", tubo(R_PLACA, R_ARTERIA))
    DesignBody.Create(vaso, "Arteria", tubo(R_ARTERIA, R_EXT))
    compartir(vaso)
    log("vaso ok")
except:
    log(traceback.format_exc())

try:
    # ---------- stent ----------
    stent = Part.Create(doc, "Stent")
    Component.Create(raiz, stent)
    curvas = []
    def curva(lista, nombre):
        pts = List[Point]()
        for p in lista: pts.Add(p)
        seg = CurveSegment.Create(NurbsCurve.CreateFromKnotPoints(False, pts)) if len(lista) > 2 else CurveSegment.Create(lista[0], lista[1])
        c = DesignCurve.Create(stent, seg)
        c.Name = nombre
        curvas.append(c)
    for k in range(N_ANILLOS):
        fase = 0.0 if k % 2 == 0 else 22.5  # anillos vecinos punta con punta
        for j in range(2*N_CORONAS):
            base = fase + 22.5*j
            pts = ONDA if j % 2 == 0 else [(22.5-th, z) for th, z in ONDA][::-1]
            q = [P(base + th, k*PASO + z) for th, z in pts]
            n = "A%02d_%02d" % (k+1, j+1)
            if k in (0, N_ANILLOS-1):       # vertice a media altura para la restriccion de los extremos
                curva(q[:MITAD+1], n + "a"); curva(q[MITAD:], n + "b")
            else:
                curva(q, n)
    zp = ONDA[0][1]
    for k in range(N_ANILLOS-1):
        fase = 0.0 if k % 2 == 0 else 22.5
        for j in range(N_UNIONES):
            th = fase + 22.5 + 90.0*j + (45.0 if (k // 2) % 2 else 0.0)
            curva([P(th, k*PASO + 1.5 - zp), P(th, (k+1)*PASO + zp)], "U%02d_%d" % (k+1, j+1))
    log("curvas: %d" % len(curvas))
except:
    log(traceback.format_exc())

try:
    perfil = Part.CreateBeamProfile(doc, "Alambre", CircleProfile(Plane.PlaneXY, D_ALAMBRE/2*MM, PointUV.Origin, 0.0))
    log("perfil ok")
except:
    log(traceback.format_exc())
try:
    n = 0
    for c in list(curvas):
        api.Beam.Create(perfil, c); n += 1
    log("vigas (API): %d" % n)
except:
    log(traceback.format_exc())
    try:
        sel = Selection.Create(curvas)
        r = Beam.Create(sel, perfil)
        log("vigas (comando): %s" % r.Success)
    except:
        log(traceback.format_exc())
try:
    compartir(stent)
except:
    log(traceback.format_exc())
log("fin"); LOG.close()
