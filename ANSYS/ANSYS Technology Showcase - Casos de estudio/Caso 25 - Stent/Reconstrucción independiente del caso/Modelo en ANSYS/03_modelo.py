# Mechanical (Ansys 2027 R1): materiales, contacto, malla, cargas y resultados del caso stent-placa-arteria
import math, traceback, os
DIR = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
LOG = open(DIR + r"\log_modelo.txt", "w")
def log(t):
    LOG.write(str(t) + "\n"); LOG.flush()
def paso(nombre):
    def deco(f):
        try:
            r = f(); log("[ok] %s %s" % (nombre, "" if r is None else r)); return r
        except:
            log("[ERROR] %s\n%s" % (nombre, traceback.format_exc()))
    return deco

# ---------- malla ----------
N_CIRC, N_RAD, N_AXIAL, SESGO, H_STENT = 30, 3, 100, 10.0, 0.09     # misma densidad que el Showcase

M = ExtAPI.DataModel.Project.Model
A = M.Analyses[0]
ExtAPI.Application.ActiveUnitSystem = MechanicalUnitSystem.StandardNMM
T = Transaction
geo = ExtAPI.DataModel.GeoData
def sel(ids):
    s = ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities)
    s.Ids = list(ids); return s
def q(v, u): return Quantity("%s [%s]" % (v, u))
B = {}

@paso("geometria")
def _():
    esc = 1000.0 if str(geo.Unit).lower() in ("m", "meter", "meters") else 1.0
    B["esc"] = esc
    solidos, lineas = [], []
    for a in geo.Assemblies:
        for p in a.Parts:
            for b in p.Bodies:
                (lineas if str(b.BodyType) == "GeoBodyWire" or b.Volume == 0 and len(b.Faces) == 0 else solidos).append(b)
    log("unidad %s, solidos %s, lineas %d" % (geo.Unit, [(s.Name, len(s.Faces), len(s.Edges)) for s in solidos], len(lineas)))
    for s in solidos:
        r = {}
        for f in s.Faces:
            if "Cylinder" in str(f.SurfaceType):
                r.setdefault(round(f.Radius*esc, 3), []).append(f.Id)
            else:
                r.setdefault("z%.1f" % (f.Centroid[2]*esc), []).append(f.Id)
        log("  %s %s" % (s.Name, r))
        B["placa" if 1.6 in r else "arteria"] = (s, r)
    B["lineas"] = lineas
    ed, v1, v2 = [], {}, {}
    for b in lineas:
        for e in b.Edges: ed.append(e.Id)
        for v in b.Vertices:
            z = v.Z*esc
            if abs(z - 0.75) < 1e-3: v1[v.Id] = 1
            if abs(z - 14.25) < 1e-3: v2[v.Id] = 1
    B["ed"], B["v1"], B["v2"] = ed, v1.keys(), v2.keys()
    return "aristas %d, vertices de extremo %d y %d" % (len(ed), len(v1), len(v2))

@paso("selecciones con nombre")
def _():
    pl, ar = B["placa"], B["arteria"]
    d = [("STENT", B["ed"]), ("LUMEN", pl[1][1.6]), ("ARTERIA_PROXIMAL", ar[1]["z-3.0"]), ("ARTERIA_DISTAL", ar[1]["z18.0"]),
         ("STENT_PROXIMAL", B["v1"]), ("STENT_DISTAL", B["v2"])]
    for n, ids in d:
        ns = M.AddNamedSelection(); ns.Name = n; ns.Location = sel(ids); B[n] = ns

@paso("materiales")
def _():
    M.Materials.Import(DIR + r"\scripts\materiales.xml")
    return [c.Name for c in M.Materials.Children]

def cuerpo(gb): return M.Geometry.GetBody(gb)
@paso("asignar materiales")
def _():
    p, a = cuerpo(B["placa"][0]), cuerpo(B["arteria"][0])
    p.Name, a.Name = "Placa", "Arteria"
    p.Material = "Placa calcificada"; a.Material = "Arteria Mooney-Rivlin"
    for b in B["lineas"]: cuerpo(b).Material = "Acero 316L"
    x = cuerpo(B["lineas"][0])
    return "%s | %s | %s | seccion %s area %s" % (p.Material, a.Material, x.Material, x.CrossSectionName, x.CrossSectionArea)

@paso("tecnologia de elemento")
def _():
    a = cuerpo(B["arteria"][0]).AddCommandSnippet(); a.Name = "SOLID185 mixto u-P"
    a.Input = "! Arteria casi incompresible: SOLID185, deformacion mejorada simplificada y formulacion mixta u-P\nET,matid,185\nKEYOPT,matid,2,3\nKEYOPT,matid,6,1\n"
    p = cuerpo(B["placa"][0]).AddCommandSnippet(); p.Name = "SOLID185 B-bar"
    p.Input = "! Placa elastica lineal: SOLID185 con integracion completa (B-bar)\nET,matid,185\nKEYOPT,matid,2,0\n"

@paso("contacto stent-placa")
def _():
    con = M.Connections
    for c in list(con.Children): c.Delete()
    c = con.AddContactRegion(); B["c"] = c
    c.SourceLocation = sel(B["ed"]); c.TargetLocation = sel(B["placa"][1][1.6])
    c.ContactType = ContactType.Frictionless
    c.Behavior = ContactBehavior.Asymmetric
    c.ContactFormulation = ContactFormulation.NormalLagrange
    try: c.TimeStepControls = ContactTimeStepControls.AutomaticBisection
    except: log("  sin control de paso de contacto")
    try: c.UpdateStiffness = UpdateContactStiffness.EachIteration
    except: log("  sin actualizacion de rigidez")
    c.Name = "Stent - lumen (sin friccion)"

@paso("malla")
def _():
    m = M.Mesh; B["m"] = m
    m.ElementOrder = ElementOrder.Linear
    pl, ar = B["placa"], B["arteria"]
    me = m.AddAutomaticMethod(); me.Location = sel([pl[0].Id, ar[0].Id]); me.Method = MethodType.Sweep; B["me"] = me
    try:
        me.SweepESizeType = 1
    except: log("  SweepESizeType: " + traceback.format_exc().splitlines()[-1])
    try: me.SweepNumberDivisions = N_AXIAL
    except: log("  SweepNumberDivisions: " + traceback.format_exc().splitlines()[-1])
    log("  " + str([(x.Caption, x.StringValue) for x in me.VisibleProperties]))
    caras = pl[1]["z-3.0"] + pl[1]["z18.0"] + ar[1]["z-3.0"] + ar[1]["z18.0"]
    fm = m.AddFaceMeshing(); fm.Location = sel(caras); fm.InternalNumberOfDivisions = N_RAD
    ids = {}
    for s in (pl[0], ar[0]):
        for e in s.Edges: ids[e.Id] = 1
    es = m.AddSizing(); es.Location = sel(ids.keys()); es.Type = SizingType.NumberOfDivisions; es.NumberOfDivisions = N_CIRC; es.Behavior = SizingBehavior.Hard
    st = m.AddSizing(); st.Location = sel(B["ed"]); st.Type = SizingType.ElementSize; st.ElementSize = q(H_STENT, "mm"); st.Behavior = SizingBehavior.Hard
    m.GenerateMesh()
    return "nodos %d elementos %d estado %s" % (m.Nodes, m.Elements, m.ObjectState)

@paso("pasos de carga")
def _():
    s = A.AnalysisSettings
    s.NumberOfSteps = 4
    s.LargeDeflection = True
    for i, (ini, mi, ma) in enumerate([(20, 20, 20), (2, 2, 2), (1, 1, 1), (300, 30, 3000)]):
        k = i + 1
        s.SetAutomaticTimeStepping(k, AutomaticTimeStepping.On)
        s.SetDefineBy(k, TimeStepDefineByType.Substeps)
        s.SetInitialSubsteps(k, ini); s.SetMinimumSubsteps(k, mi); s.SetMaximumSubsteps(k, ma)
    s.SolverType = SolverType.Direct
    s.SetStabilization(4, StabilizationType.Constant)
    s.SetStabilizationMethod(4, StabilizationMethod.Energy)
    s.SetStabilizationEnergyDissipationRatio(4, 0.1)
    for k, n in ((1, 5), (4, 20)):
        s.SetStoreResultsAt(k, TimePointsOptions.EquallySpacedPoints); s.SetStoreResultsAtValue(k, n)

@paso("restricciones de los extremos")
def _():
    for n in ("ARTERIA_PROXIMAL", "ARTERIA_DISTAL", "STENT_PROXIMAL", "STENT_DISTAL"):
        r = A.AddRemoteDisplacement(); r.Location = B[n]; r.Name = n.replace("_", " ").capitalize()
        r.Behavior = LoadBehavior.Deformable
        for c in (r.XComponent, r.YComponent, r.ZComponent): c.Output.DiscreteValues = [q(0, "mm")]
        for c in (r.RotationX, r.RotationY, r.RotationZ): c.Output.DiscreteValues = [q(0, "deg")]

@paso("presion")
def _():
    p = A.AddPressure(); p.Location = sel(B["placa"][1][1.6]); p.Name = "Presion en el lumen (balon y sangre)"
    p.Magnitude.Inputs[0].DiscreteValues = [q(t, "s") for t in (0, 1, 2, 3, 4)]
    p.Magnitude.Output.DiscreteValues = [q(v, "MPa") for v in (0, 0.1, 0.1, 0.1, 0.0133)]

@paso("nacimiento del contacto")
def _():
    k = A.AddContactStepControl(); k.Name = "Contacto apagado en el paso 1"
    k.ContactSelection = B["c"]
    for i in (1, 2, 3, 4): k.SetActivateAtLoadStep(i, i > 1)
    return str([(x.Caption, x.StringValue) for x in k.VisibleProperties])

@paso("resultados pedidos")
def _():
    S = A.Solution
    vaso = sel([B["placa"][0].Id, B["arteria"][0].Id]); art = sel([B["arteria"][0].Id]); stent = sel([b.Id for b in B["lineas"]])
    for t in (1, 4):
        for n, f, l in (("Desplazamiento del vaso", S.AddTotalDeformation, vaso), ("Von Mises vaso", S.AddEquivalentStress, vaso),
                        ("Von Mises arteria", S.AddEquivalentStress, art), ("Desplazamiento del stent", S.AddTotalDeformation, stent)):
            r = f(); r.Location = l; r.By = SetDriverStyle.Time; r.DisplayTime = q(t, "s"); r.Name = "%s - paso %d" % (n, t)

@paso("archivo de entrada")
def _():
    A.WriteInputFile(DIR + r"\stent_ds.dat")
log("fin"); LOG.close()
