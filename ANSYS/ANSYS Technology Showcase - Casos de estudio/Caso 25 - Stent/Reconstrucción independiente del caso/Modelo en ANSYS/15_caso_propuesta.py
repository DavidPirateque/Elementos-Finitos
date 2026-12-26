# Mechanical: ajusta, resuelve y documenta un caso. CASO, EXACTO y P los pone 16_diseno_propuesto.wbjn antes de este texto
import traceback, os, System
DIR = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
LOG = open(DIR + r"\log_caso_%s.txt" % CASO, "w")
def log(t): LOG.write("".join([c if ord(c) < 128 else " " for c in (u"%s" % t)]) + "\n"); LOG.flush()
M = ExtAPI.DataModel.Project.Model; A = M.Analyses[0]; S = A.Solution
def intenta(nombre, f):
    try: log("[ok] %s %s" % (nombre, f() or ""))
    except: log("[ERROR] %s: %s" % (nombre, traceback.format_exc()))
log("=== %s %s" % (CASO, P))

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
circ = [z for z in hijos(m, "Sizing") if z.Type == SizingType.NumberOfDivisions and "stent" not in z.Name.lower()][0]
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
def herramienta_viga():
    if [r for r in S.Children if "BeamTool" in str(r.GetType())]: return "ya existia"
    b = S.AddBeamTool(); b.Name = "Esfuerzo en el alambre del stent"
    return [(c.Name) for c in b.Children]
def sin_promediar():
    # el Showcase publica el maximo por elemento, sin promediar entre elementos vecinos
    if [r for r in S.Children if "sin promediar" in r.Name]: return "ya existia"
    b = [r for r in S.Children if r.Name == "Von Mises vaso - paso 4"][0]
    r = S.AddEquivalentStress(); r.Location = b.Location; r.By = SetDriverStyle.Time; r.DisplayTime = Quantity("4 [s]")
    r.Name = "Von Mises vaso sin promediar - paso 4"
    r.DisplayOption = ResultAveragingType.Unaveraged
    return r.DisplayOption
def vigas():
    for b in S.Children:
        if "BeamTool" in str(b.GetType()):
            for r in b.Children:
                try: log("  viga %s | min %s | max %s" % (r.Name, r.Minimum, r.Maximum))
                except: pass
def plasticidad():
    for k in [c for c in A.Children if "CommandSnippet" in str(c.GetType()) and c.Name.startswith("Plasticidad")]: k.Delete()
    k = A.AddCommandSnippet(); k.Name = "Plasticidad del alambre"
    k.StepSelectionMode = SequenceSelectionType.First
    k.Input = """! Alambre elastoplastico bilineal isotropo: fluencia y modulo tangente en MPa (%s)
fini
/prep7
esel,s,ename,,188,189
*get,_ne,elem,0,count
*dowhile,_ne
  *get,_e1,elem,0,num,min
  *get,_m1,elem,_e1,attr,mat
  tb,biso,_m1,1
  tbdata,1,%s
  esel,u,mat,,_m1
  *get,_ne,elem,0,count
*enddo
tblist,biso
allsel,all
fini
/solu
""" % (P["stent"], P["plast"])
def densa():
    # el metodo que hizo converger la placa densa en la reconstruccion (12_placa_densa_dinamica.py), sobre la replica exacta
    placa.Material = P["placa"]
    pres.Magnitude.Output.DiscreteValues = [Quantity("%s [MPa]" % v) for v in (0, P["pB"], P["pB"], P["pB"], 0.0133)]
    k = [c for c in con.Children if "CommandSnippet" in str(c.GetType())][0]
    k.Input = k.Input + "! Placa densa: Lagrange aumentado y rigidez de contacto reducida\nkeyopt,cid,2,0\nrmodif,cid,3,%s\nrmodif,cid,4,0.1\n" % P["fkn"]
    a = A.AnalysisSettings; a.SetInitialSubsteps(4, 60); a.SetMinimumSubsteps(4, 30); a.SetMaximumSubsteps(4, 30000)
    k = A.AddCommandSnippet(); k.Name = "Dinamica: masa y arranque"
    k.StepSelectionMode = SequenceSelectionType.First
    k.Input = """! Los pasos 1 a 3 se resuelven como estaticos (timint,off). Densidades por 1e4 para que la inercia frene los saltos del paso 4
fini
/prep7
mp,dens,1,1.45e-5
mp,dens,2,1.066e-5
esel,s,ename,,188,189
*get,_ne,elem,0,count
*dowhile,_ne
  *get,_e1,elem,0,num,min
  *get,_m1,elem,_e1,attr,mat
  mp,dens,_m1,8e-5
  esel,u,mat,,_m1
  *get,_ne,elem,0,count
*enddo
allsel,all
fini
/solu
antype,trans
trnopt,full
nlgeom,on
nropt,full
timint,off
"""
    k = A.AddCommandSnippet(); k.Name = "Dinamica: descarga del paso 4"
    k.StepSelectionMode = SequenceSelectionType.ByNumber; k.StepNumber = 4
    k.Input = """! Paso 4: dinamico implicito cuasiestatico, sin estabilizacion artificial, tolerancia de 1 %
stabilize,off
timint,on
tintp,quas
deltim,0.01,1e-7,0.0333
cnvtol,f,,0.01,2
cnvtol,m,,0.01,2
cnvtol,u,,0.05
neqit,25
"""
def lector(CASO):
    for k in [c for c in S.Children if "CommandSnippet" in str(c.GetType())]: k.Delete()
    k = S.AddCommandSnippet(); k.Name = "Esfuerzo y deformacion plastica del alambre"
    k.Input = """! Maximos en la seccion del alambre (BEAM188 o BEAM189), leidos con la seccion expandida
/post1
/graphics,power
/eshape,1
/show,png
*dim,_r,array,4,4
*do,_i,1,4
  set,_i,last
  esel,s,ename,,188,189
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

def contacto_y_apoyos():
    # los mismos ajustes de 05_solucion.py
    for s in list(con.Children): s.Delete()
    k = con.AddCommandSnippet(); k.Name = "Contacto como en el Showcase"
    k.Input = ("! CONTA177: contacto linea-superficie en el eje del alambre, rigidez actualizada en cada iteracion\n"
               "KEYOPT,cid,3,0\nKEYOPT,cid,11,0\nKEYOPT,cid,10,2\n")
    for r in hijos(A, "RemoteDisplacement"):
        if r.Name.lower().startswith("stent"): r.Delete()
    for r in hijos(A, "CommandSnippet"): r.Delete()
    k = A.AddCommandSnippet(); k.Name = "Extremos del stent: MPC distribuido"
    k.StepSelectionMode = SequenceSelectionType.First
    k.Input = """! Restriccion MPC de fuerza distribuida (RBE3) en los 16 puntales de cada anillo extremo.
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
  *if,_i,eq,1,then
    cmsel,s,STENT_PROXIMAL
  *else
    cmsel,s,STENT_DISTAL
  *endif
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
    A.AnalysisSettings.SetInitialSubsteps(4, 30)
def expansion():
    cs = M.CoordinateSystems.AddCoordinateSystem(); cs.Name = "Cilindrico del vaso"
    cs.CoordinateSystemType = Ansys.ACT.Interfaces.Analysis.CoordinateSystemTypeEnum.Cylindrical
    cs.OriginDefineBy = CoordinateSystemAlignmentType.Fixed
    cs.OriginX = cs.OriginY = cs.OriginZ = Quantity("0 [mm]")
    ns = [n for n in M.NamedSelections.Children if n.Name == "LUMEN"][0]
    for t in (1, 4):
        r = S.AddDirectionalDeformation(); r.Location = ns; r.CoordinateSystem = cs; r.NormalOrientation = NormalOrientationType.XAxis
        r.By = SetDriverStyle.Time; r.DisplayTime = Quantity("%d [s]" % t); r.Name = "Expansion radial del lumen - paso %d" % t
def latidos():
    # dos pasos mas: presion maxima y minima de un latido (120 y 80 mmHg)
    s = A.AnalysisSettings; s.NumberOfSteps = 6
    for k in (5, 6):
        s.SetAutomaticTimeStepping(k, AutomaticTimeStepping.On); s.SetDefineBy(k, TimeStepDefineByType.Substeps)
        s.SetInitialSubsteps(k, 10); s.SetMinimumSubsteps(k, 5); s.SetMaximumSubsteps(k, 3000)
        s.SetStoreResultsAt(k, TimePointsOptions.EquallySpacedPoints); s.SetStoreResultsAtValue(k, 1)
    pres.Magnitude.Inputs[0].DiscreteValues = [Quantity("%d [s]" % t) for t in range(7)]
    pres.Magnitude.Output.DiscreteValues = [Quantity("%s [MPa]" % v) for v in (0, P["pB"], P["pB"], P["pB"], 0.0133, 0.0160, 0.0107)]
    cs = [c for c in M.CoordinateSystems.Children if c.Name == "Cilindrico del vaso"][0]
    ns = [r for r in S.Children if r.Name == "Expansion radial del lumen - paso 4"][0].Location
    for t in (5, 6):
        r = S.AddDirectionalDeformation(); r.Location = ns; r.CoordinateSystem = cs; r.NormalOrientation = NormalOrientationType.XAxis
        r.By = SetDriverStyle.Time; r.DisplayTime = Quantity("%d [s]" % t); r.Name = "Expansion radial del lumen - paso %d" % t
    k = S.AddCommandSnippet(); k.Name = "Esfuerzos del alambre en un latido"
    k.Input = """! Esfuerzo en cada punto de la seccion del alambre, con la presion maxima (paso 5) y la minima (paso 6)
/post1
/page,1000000,240,1000000,240
/format,,e,16,6
*do,_i,5,6
  set,_i,last
  esel,s,ename,,188,189
  nsle,s
  /output,latido_%_i%,txt
  prssol,s,comp
  /output
  *do,_k,1,10
    etable,L%_k%,smisc,30+_k
  *enddo
  /output,latido_smisc_%_i%,txt
  pretab,L1,L2,L3,L4,L5
  pretab,L6,L7,L8,L9,L10
  /output
*enddo
allsel,all
"""
    return "%d pasos" % s.NumberOfSteps
def copia_latidos():
    n = 0
    for i in (5, 6):
        for a in ("latido_%d.txt" % i, "latido_smisc_%d.txt" % i):
            System.IO.File.Copy(System.IO.Path.Combine(A.WorkingDir, a), DIR + r"\%s_%s" % (CASO, a), True); n += 1
    return "%d archivos" % n
def viga_paso4():
    for b in S.Children:
        if "BeamTool" in str(b.GetType()):
            for r in b.Children: r.By = SetDriverStyle.Time; r.DisplayTime = Quantity("4 [s]")
try:
    if P["resolver"]:
        if not EXACTO:
            intenta("contacto y apoyos", contacto_y_apoyos); intenta("expansion radial", expansion)
        if P["aumentado"]: intenta("contacto de Lagrange aumentado", contacto)
        if P["plastico"]:
            intenta("plasticidad del alambre", plasticidad); intenta("lector del alambre", lambda: lector(CASO))
        if P["densa"]: intenta("placa densa", densa)
        intenta("herramienta de vigas", herramienta_viga)
        intenta("esfuerzo sin promediar", sin_promediar)
        intenta("latidos", latidos); intenta("vigas en el paso 4", viga_paso4)
        for b in stent: b.Material = P["stent"]
        circ.NumberOfDivisions = P["circ"]; fm.InternalNumberOfDivisions = P["rad"]; me.SweepNumberDivisions = P["ax"]
        log("sesgo: %s" % sesgo(P["sesgo"]))
        m.GenerateMesh(); log("malla: %d nodos, %d elementos" % (m.Nodes, m.Elements))
        A.WriteInputFile(DIR + r"\caso_%s_ds.dat" % CASO)
        t0 = System.DateTime.Now; log("resolviendo desde %s" % t0.ToString("HH:mm"))
        A.Solve(True)
        log("solucion %s en %.1f min" % (S.ObjectState, (System.DateTime.Now - t0).TotalMinutes))
    else:
        intenta("herramienta de vigas", herramienta_viga); intenta("esfuerzo sin promediar", sin_promediar); intenta("evaluar", lambda: S.EvaluateAllResults())
        log("solucion %s" % S.ObjectState)
    for r in S.Children:
        try: log("%s | min %s | max %s | prom %s | %s" % (r.Name, r.Minimum, r.Maximum, r.Average, r.ObjectState))
        except: pass
    vigas()
    if P["plastico"]: intenta("alambre", alambre)
    intenta("copia de los latidos", copia_latidos)
    try: System.IO.File.Copy(System.IO.Path.Combine(A.WorkingDir, "solve.out"), DIR + r"\caso_%s_solve.out" % CASO, True)
    except: log("sin copia de solve.out")
    for o in [M, M.Geometry, M.Materials, M.CoordinateSystems, M.Connections, M.Mesh, A] + list(A.Children) + list(S.Children):
        try: log("  estado %s: %s" % (o.Name, o.ObjectState))
        except: pass
    figuras("caso_" + CASO)
    intenta("arbol", lambda: S.Activate())
    for x in ExtAPI.Application.Messages:
        try: log("MENSAJE %s: %s" % (x.Severity, x.DisplayString))
        except: pass
except: log("[ERROR] %s" % traceback.format_exc())
log("fin"); LOG.close()
