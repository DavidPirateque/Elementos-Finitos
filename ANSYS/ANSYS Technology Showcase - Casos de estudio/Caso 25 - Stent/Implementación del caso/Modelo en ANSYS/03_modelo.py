# Mechanical (Ansys 2027 R1): materiales, contacto, malla, cargas y resultados del caso stent-placa-arteria
import math, traceback, os, System
DIR = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
LOG = open(DIR + r"\log_modelo_exacto.txt", "w")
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
N_CIRC, N_RAD, N_AXIAL, SESGO = 30, 3, 100, 10.0      # la malla del Showcase
N_RECTA, N_ARCO, SESGO_RECTA = 6, 5, 3.3127               # elementos por puntal y por corona

M = ExtAPI.DataModel.Project.Model                          # el bloque abierto: la replica exacta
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
    ed, rectas, arcos = [], [], []
    for b in lineas:
        for e in b.Edges:
            ed.append(e.Id); (rectas if e.Length*esc > 0.6 else arcos).append(e.Id)
    B["ed"], B["rectas"], B["arcos"] = ed, rectas, arcos
    return "aristas %d: %d puntales y %d coronas" % (len(ed), len(rectas), len(arcos))

@paso("selecciones con nombre")
def _():
    pl, ar = B["placa"], B["arteria"]
    d = [("STENT", B["ed"]), ("LUMEN", pl[1][1.6]), ("ARTERIA_PROXIMAL", ar[1]["z-3.0"]), ("ARTERIA_DISTAL", ar[1]["z18.0"])]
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
    k = c.AddCommandSnippet(); k.Name = "Contacto igual al del Showcase"
    k.Input = """! CONTA177 y TARGE170 con las mismas opciones y constantes reales del archivo del Showcase
et,cid,177
et,tid,170
keyopt,cid,2,3
keyopt,cid,7,1
keyopt,cid,10,2
r,cid,0,0,1.0,1.0,0,0
rmore,0,0,1.0e20,0,1.0,0
rmore,0,0,1.0,0.05,1.0,0.5
rmore,0,1.0,1.0,0,0,0
"""

@paso("malla")
def _():
    m = M.Mesh; B["m"] = m
    m.ElementOrder = ElementOrder.Quadratic                 # vigas BEAM189, de 3 nodos
    pl, ar = B["placa"], B["arteria"]
    me = m.AddAutomaticMethod(); me.Location = sel([pl[0].Id, ar[0].Id]); me.Method = MethodType.Sweep; B["me"] = me
    me.ElementOrder = ElementOrder.Linear                   # placa y arteria: SOLID185, de 8 nodos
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
    def valor(o, titulo):
        for p in o.VisibleProperties:
            if p.Caption == titulo: return " ".join(str(p.StringValue).split())
    def fino_en_las_puntas(o, atributo, titulo):
        for v in System.Enum.GetValues(BiasType):
            try: setattr(o, atributo, v)
            except: continue
            if valor(o, titulo) == "_ ___ _____ ___ _": return v
        raise Exception("no encontre el sesgo en %s: %s" % (titulo, [(p.Caption, p.StringValue) for p in o.VisibleProperties]))
    log("  sesgo del vaso %s" % fino_en_las_puntas(me, "SweepBiasType", "Sweep Bias Type")); me.SweepBiasValue = SESGO
    st = m.AddSizing(); st.Location = sel(B["rectas"]); st.Type = SizingType.NumberOfDivisions; st.NumberOfDivisions = N_RECTA; st.Behavior = SizingBehavior.Hard
    st.Name = "Puntales del stent"
    try: log("  sesgo del puntal %s" % fino_en_las_puntas(st, "BiasType", "Bias Type")); st.BiasFactor = SESGO_RECTA
    except: log(traceback.format_exc()); log([(x.Caption, x.StringValue) for x in st.VisibleProperties])
    sa = m.AddSizing(); sa.Location = sel(B["arcos"]); sa.Type = SizingType.NumberOfDivisions; sa.NumberOfDivisions = N_ARCO; sa.Behavior = SizingBehavior.Hard
    sa.Name = "Coronas del stent"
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
    for n in ("ARTERIA_PROXIMAL", "ARTERIA_DISTAL"):
        r = A.AddRemoteDisplacement(); r.Location = B[n]; r.Name = n.replace("_", " ").capitalize()
        r.Behavior = LoadBehavior.Deformable
        for c in (r.XComponent, r.YComponent, r.ZComponent): c.Output.DiscreteValues = [q(0, "mm")]
        for c in (r.RotationX, r.RotationY, r.RotationZ): c.Output.DiscreteValues = [q(0, "deg")]

@paso("extremos del stent y uniones entre anillos")
def _():
    u = A.AddCommandSnippet(); u.Name = "36 uniones rigidas entre anillos (Showcase)"
    u.StepSelectionMode = SequenceSelectionType.First
    u.Input = open(DIR + r"\scripts\uniones_showcase.txt").read()
    k = A.AddCommandSnippet(); k.Name = "Extremos del stent: MPC distribuido"
    k.StepSelectionMode = SequenceSelectionType.First
    k.Input = """! Restriccion MPC de fuerza distribuida (RBE3) en la mitad de los 16 puntales de cada anillo extremo.
! Deja expandir el stent en direccion radial e impide su movimiento de cuerpo rigido.
fini
/prep7
*dim,_zp,array,2
_zp(1)=0.75,14.25
*do,_i,1,2
  _t=900+2*_i
  _p=900000+_i
  n,_p,0,0,_zp(_i)
  et,_t,170
  keyopt,_t,2,1
  keyopt,_t,4,111111
  et,_t+1,175
  keyopt,_t+1,12,5
  keyopt,_t+1,4,1
  keyopt,_t+1,2,2
  r,_t
  mat,_t
  real,_t
  numstr,elem,900000+100*_i
  type,_t
  tshape,pilo
  e,_p
  tshape
  type,_t+1
  cmsel,s,STENT
  nsel,r,loc,z,_zp(_i)-1e-4,_zp(_i)+1e-4
  *get,_nn,node,0,count
  _n=0
  *do,_j,1,_nn
    _n=ndnext(_n)
    e,_n
  *enddo
  allsel,all
  d,_p,all,0
*enddo
fini
/solu
cncheck,auto
"""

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
    cs = M.CoordinateSystems.AddCoordinateSystem(); cs.Name = "Cilindrico del vaso"
    cs.CoordinateSystemType = Ansys.ACT.Interfaces.Analysis.CoordinateSystemTypeEnum.Cylindrical
    cs.OriginDefineBy = CoordinateSystemAlignmentType.Fixed
    cs.OriginX = cs.OriginY = cs.OriginZ = q(0, "mm")
    for t in (1, 4):
        r = S.AddDirectionalDeformation(); r.Location = B["LUMEN"]; r.CoordinateSystem = cs; r.NormalOrientation = NormalOrientationType.XAxis
        r.By = SetDriverStyle.Time; r.DisplayTime = q(t, "s"); r.Name = "Expansion radial del lumen - paso %d" % t
    for t in (1, 4):
        for n, f, l in (("Desplazamiento del vaso", S.AddTotalDeformation, vaso), ("Von Mises vaso", S.AddEquivalentStress, vaso),
                        ("Von Mises arteria", S.AddEquivalentStress, art), ("Desplazamiento del stent", S.AddTotalDeformation, stent)):
            r = f(); r.Location = l; r.By = SetDriverStyle.Time; r.DisplayTime = q(t, "s"); r.Name = "%s - paso %d" % (n, t)

@paso("archivo de entrada")
def _():
    A.WriteInputFile(DIR + r"\replica_exacta_ds.dat")
log("fin"); LOG.close()
