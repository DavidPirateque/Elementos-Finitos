# Mechanical: placa densa con acero elastoplastico. Mismo modelo de 10_plasticidad.py; solo cambian ajustes numericos de convergencia
import traceback, os, System
DIR = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
LOG = open(DIR + r"\log_serie4.txt", "w")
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
def plasticidad():
    for k in [c for c in A.Children if "CommandSnippet" in str(c.GetType()) and c.Name.startswith("Plasticidad")]: k.Delete()
    k = A.AddCommandSnippet(); k.Name = "Plasticidad del acero 316L"
    k.StepSelectionMode = SequenceSelectionType.First
    k.Input = """! Acero 316L elastoplastico bilineal isotropo: fluencia 207 MPa, modulo tangente 692 MPa
fini
/prep7
esel,s,ename,,188
*get,_e1,elem,0,num,min
*get,_m1,elem,_e1,attr,mat
tb,biso,_m1,1
tbdata,1,207,692
tblist,biso,_m1
allsel,all
fini
/solu
"""
intenta("plasticidad del acero", plasticidad)
def lector(CASO):
    for k in [c for c in S.Children if "CommandSnippet" in str(c.GetType())]: k.Delete()
    k = S.AddCommandSnippet(); k.Name = "Esfuerzo y deformacion plastica del alambre"
    k.Input = """! Maximos en la seccion del alambre (BEAM188), leidos con la seccion expandida
/post1
/graphics,power
/eshape,1
/show,png
*dim,_r,array,4,4
*do,_i,1,4
  set,_i,last
  esel,s,ename,,188
  nsle,s
  plnsol,s,eqv
  *get,_a,plnsol,0,max
  plnsol,eppl,eqv
  *get,_b,plnsol,0,max
  _r(_i,1)=_i
  _r(_i,2)=_a
  _r(_i,3)=_b
*enddo
/show,close
allsel,all
my_svm=_r(4,2)
my_eppl=_r(4,3)
*vwrite,_r(1,1),_r(1,2),_r(1,3)
('ALAMBRE paso ',F4.0,' svm ',E14.6,' eppl ',E14.6)
"""
def alambre():
    for r in S.Children:
        if "CommandSnippet" in str(r.GetType()):
            log("  " + str([(p.Caption, p.StringValue) for p in r.VisibleProperties if "my_" in p.Caption.lower()]))
    d = System.IO.Path.Combine(A.WorkingDir, "solve.out")
    if os.path.exists(d):
        t = [l.strip() for l in open(d) if "ALAMBRE paso" in l and "svm" in l and "(" not in l]
        for l in t: log("  " + l)
        System.IO.File.Copy(d, DIR + r"\%s_solve.out" % CASO, True)
BASE = dict(circ=30, rad=3, ax=100, sesgo=False, stent="Acero 316L", placa="Placa calcificada", balon=0.1)
CASOS = [("placa_densa_plastico2", dict(placa="Placa densa", balon=0.35))]
# Rigidez del contacto: ANSYS la calcula con el modulo de la placa. FKN = 2.19/12 la deja en el valor absoluto del caso base, que convergio
MARCA = "! AJUSTE DE CONVERGENCIA PLACA DENSA"
def contacto_suave():
    k = [c for c in con.Children if "CommandSnippet" in str(c.GetType())][0]
    k.Input = k.Input.split(MARCA)[0].rstrip() + "\n" + MARCA + "\nrmodif,cid,3,0.1825\n"
    return k.Input
intenta("contacto con la rigidez del caso base", contacto_suave)
def pasos():
    s = A.AnalysisSettings
    s.SetMaximumSubsteps(4, 30000); s.SetInitialSubsteps(4, 60)
    for k in [c for c in A.Children if "CommandSnippet" in str(c.GetType()) and c.Name.startswith("Convergencia")]: k.Delete()
    k = A.AddCommandSnippet(); k.Name = "Convergencia de la placa densa"
    k.StepSelectionMode = SequenceSelectionType.ByNumber; k.StepNumber = 4
    k.Input = """! Paso 4: tolerancia de fuerza y momento de 2 % (antes 0.5 %) y hasta 40 iteraciones por subpaso
cnvtol,f,,0.02,2
cnvtol,m,,0.02,2
cnvtol,u,,0.05
neqit,40
"""
    return "ok"
intenta("pasos y tolerancias", pasos)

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
        intenta("lector del alambre", lambda: lector(CASO))
        A.WriteInputFile(DIR + r"\%s_ds.dat" % CASO)
        t0 = System.DateTime.Now
        A.Solve(True)
        log("solucion %s en %.1f min" % (S.ObjectState, (System.DateTime.Now - t0).TotalMinutes))
        for r in S.Children:
            try: log("%s | min %s | max %s | prom %s | %s" % (r.Name, r.Minimum, r.Maximum, r.Average, r.ObjectState))
            except: pass
        intenta("alambre", alambre)
        figuras(CASO)
    except: log("[ERROR] %s\n%s" % (CASO, traceback.format_exc()))
log("fin"); LOG.close()
