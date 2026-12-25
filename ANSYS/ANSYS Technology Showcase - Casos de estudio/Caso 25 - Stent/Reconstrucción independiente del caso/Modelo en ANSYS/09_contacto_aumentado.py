# Mechanical: placa densa con contacto de Lagrange aumentado y caso base de control con el mismo contacto
import traceback, os, System
DIR = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
LOG = open(DIR + r"\log_serie2.txt", "w")
def log(t): LOG.write(str(t) + "\n"); LOG.flush()
M = ExtAPI.DataModel.Project.Model; A = M.Analyses[0]; S = A.Solution
def intenta(nombre, f):
    try: log("[ok] %s %s" % (nombre, f() or ""))
    except: log("[ERROR] %s: %s" % (nombre, traceback.format_exc()))

G = ExtAPI.Graphics
CARPETA = DIR + r"\figuras"
if not os.path.isdir(CARPETA): os.makedirs(CARPETA)
gs = Ansys.Mechanical.Graphics.GraphicsImageExportSettings()
gs.CurrentGraphicsDisplay = False
gs.Width, gs.Height = 1600, 900
def foto(obj, nombre, CASO):
    obj.Activate()
    G.Camera.SetFit()
    G.ExportImage(CARPETA + "\\%s_%s.png" % (CASO, nombre), GraphicsImageExportFormat.PNG, gs)
def corte(si):
    G.SectionPlanes.Clear()
    if si:
        sp = Ansys.Mechanical.Graphics.SectionPlane()
        sp.Center = Ansys.Mechanical.Graphics.Point([0, 0, 7.5], "mm")
        sp.Direction = Vector3D(-1, 0, 0); sp.Name = "Corte"; sp.Type = SectionPlaneType.AlongDirection; sp.Active = True
        G.SectionPlanes.Add(sp)
def vista(x, y, z):
    G.Camera.ViewVector = Vector3D(x, y, z); G.Camera.UpVector = Vector3D(0, 1, 0)
def exporta(r, nombre, CASO): r.ExportToTextFile(CARPETA + "\\%s_%s.txt" % (CASO, nombre))
def limpio(t):
    for a, b in ((" ", "_"), ("-", ""), ("__", "_")): t = t.replace(a, b)
    return t.lower()

hijos = lambda o, x: [c for c in o.Children if x in str(c.GetType())]
m = M.Mesh
me, fm = hijos(m, "AutomaticMethod")[0], hijos(m, "FaceMeshing")[0]
circ = [z for z in hijos(m, "Sizing") if z.Type == SizingType.NumberOfDivisions][0]
pres = hijos(A, "Pressure")[0]
def cuerpos(o):
    r = []
    for c in o.Children:
        if str(c.GetType()).endswith(".Body"): r.append(c)
        else: r += cuerpos(c)
    return r
C = cuerpos(M.Geometry)
placa = [c for c in C if c.Name == "Placa"][0]
stent = [c for c in C if c.Name not in ("Placa", "Arteria")]
def prop(o, titulo):
    for p in o.VisibleProperties:
        if p.Caption == titulo: return p.StringValue
def sesgo(grueso_en_el_centro):
    if not grueso_en_el_centro:
        busca = "No Bias"
    else:
        busca = "_   ___   _____   ___   _"          # elementos finos en los extremos, como el Showcase
    for v in System.Enum.GetValues(BiasType):
        try: me.SweepBiasType = v
        except: continue
        if " ".join(str(prop(me, "Sweep Bias Type")).split()) == " ".join(busca.split()):
            if grueso_en_el_centro: me.SweepBiasValue = 10.0
            return prop(me, "Sweep Bias Type")
    raise Exception("no encontre el sesgo " + busca)

def escala_real():
    rp = G.ViewOptions.ResultPreference
    rp.DeformationScaling = getattr(Ansys.Mechanical.DataModel.MechanicalEnums.Graphics.DeformationScaling, "True")
    rp.DeformationScaleMultiplier = 1.0
intenta("escala real de la deformacion", escala_real)
def figuras(CASO):
    intenta("vista", lambda: vista(0.8, 0.45, 0.4)); intenta("corte", lambda: corte(True))
    intenta("malla", lambda: foto(m, "malla_corte", CASO))
    for r in S.Children:
        if "paso" in r.Name and "stent" not in r.Name: intenta(r.Name, lambda: foto(r, limpio(r.Name), CASO))
    corte(False)
    for r in S.Children:
        if "paso" in r.Name:
            if "stent" in r.Name: intenta(r.Name, lambda: foto(r, limpio(r.Name), CASO))
            intenta("datos", lambda: exporta(r, limpio(r.Name), CASO))
con = [x for g in M.Connections.Children for x in ([g] if "ContactRegion" in str(g.GetType()) else list(g.Children)) if "ContactRegion" in str(x.GetType())][0]
def contacto():
    con.ContactFormulation = ContactFormulation.AugmentedLagrange
    return con.ContactFormulation
intenta("contacto de Lagrange aumentado", contacto)
def herramienta_viga():
    if [r for r in S.Children if "BeamTool" in str(r.GetType())]: return "ya existia"
    b = S.AddBeamTool(); b.Name = "Esfuerzo en el alambre del stent"
    return [(c.Name) for c in b.Children]
intenta("herramienta de vigas", herramienta_viga)
def vigas():
    for b in S.Children:
        if "BeamTool" in str(b.GetType()):
            for r in b.Children:
                try: log("  viga %s | min %s | max %s" % (r.Name, r.Minimum, r.Maximum))
                except: pass
BASE = dict(circ=30, rad=3, ax=100, sesgo=False, stent="Acero 316L", placa="Placa calcificada", balon=0.1)
CASOS = [("placa_densa", dict(placa="Placa densa", balon=0.35)),
         ("base_aumentado", dict())]
for CASO, cambios in CASOS:
    try:
        d = dict(BASE); d.update(cambios)
        log("\n=== %s %s" % (CASO, d))
        for b in stent: b.Material = d["stent"]
        placa.Material = d["placa"]
        pres.Magnitude.Output.DiscreteValues = [Quantity("%s [MPa]" % v) for v in (0, d["balon"], d["balon"], d["balon"], 0.0133)]
        circ.NumberOfDivisions = d["circ"]; fm.InternalNumberOfDivisions = d["rad"]; me.SweepNumberDivisions = d["ax"]
        log("sesgo: %s" % sesgo(d["sesgo"]))
        m.GenerateMesh(); log("malla: %d nodos, %d elementos" % (m.Nodes, m.Elements))
        A.WriteInputFile(DIR + r"\%s_ds.dat" % CASO)
        t0 = System.DateTime.Now
        A.Solve(True)
        log("solucion %s en %.1f min" % (S.ObjectState, (System.DateTime.Now - t0).TotalMinutes))
        for r in S.Children:
            try: log("%s | min %s | max %s | prom %s | %s" % (r.Name, r.Minimum, r.Maximum, r.Average, r.ObjectState))
            except: pass
        vigas()
        figuras(CASO)
    except: log("[ERROR] %s\n%s" % (CASO, traceback.format_exc()))
log("fin"); LOG.close()
