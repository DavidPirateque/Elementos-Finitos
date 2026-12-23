# Mechanical: iguala el contacto y los apoyos a los del Technology Showcase, refina la malla si se pide y resuelve
import traceback, os
DIR = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
CASO = "01_replica"                       # nombre de la corrida
N_CIRC, N_RAD, N_AXIAL, SESGO = 30, 3, 100, 10.0
CONTACTO_EN_EJE = True                    # True: contacto en el eje del alambre (Showcase). False: en su superficie
LOG = open(DIR + r"\log_%s.txt" % CASO, "w")
def log(t): LOG.write(str(t) + "\n"); LOG.flush()
M = ExtAPI.DataModel.Project.Model; A = M.Analyses[0]; S = A.Solution
hijos = lambda o, t: [c for c in o.Children if t in str(c.GetType())]

try:
    c = hijos(M.Connections, "ContactRegion") or [x for g in M.Connections.Children for x in g.Children]
    c = c[0]
    for s in list(c.Children): s.Delete()
    k = c.AddCommandSnippet(); k.Name = "Contacto como en el Showcase"
    k.Input = ("! CONTA177: contacto linea-superficie en el eje del alambre, rigidez actualizada en cada iteracion\n"
               "KEYOPT,cid,3,0\nKEYOPT,cid,11,%d\nKEYOPT,cid,10,2\n" % (0 if CONTACTO_EN_EJE else 1))
    log("contacto ok")
    for r in hijos(A, "RemoteDisplacement"):
        if r.Name.lower().startswith("stent"): r.Suppressed = True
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
    log("apoyos ok")
    m = M.Mesh
    log([str(x) for x in dir(BiasType) if not x.startswith("_")][:12])
    me = hijos(m, "AutomaticMethod")[0]
    me.SweepNumberDivisions = N_AXIAL
    if SESGO:
        for nombre in dir(BiasType):
            try:
                v = getattr(BiasType, nombre)
                if int(v) == 4: me.SweepBiasType = v; break
            except: pass
        try: me.SweepBiasValue = SESGO
        except: log(traceback.format_exc().splitlines()[-1])
    log([(x.Caption, x.StringValue) for x in me.VisibleProperties][-4:])
    hijos(m, "FaceMeshing")[0].InternalNumberOfDivisions = N_RAD
    hijos(m, "Sizing")[0].NumberOfDivisions = N_CIRC
    m.GenerateMesh()
    log("malla: %d nodos, %d elementos" % (m.Nodes, m.Elements))
    s = A.AnalysisSettings
    s.SetInitialSubsteps(4, 30)            # el paso automatico lo reduce solo cuando el contacto lo exige
    try:
        if not [r for r in S.Children if r.Name.startswith("Expansion radial")]:
            cs = M.CoordinateSystems.AddCoordinateSystem(); cs.Name = "Cilindrico del vaso"
            cs.CoordinateSystemType = Ansys.ACT.Interfaces.Analysis.CoordinateSystemTypeEnum.Cylindrical
            ns = [n for n in M.NamedSelections.Children if n.Name == "LUMEN"][0]
            for t in (1, 4):
                r = S.AddDirectionalDeformation(); r.Location = ns; r.CoordinateSystem = cs
                r.NormalOrientation = NormalOrientationType.XAxis
                r.By = SetDriverStyle.Time; r.DisplayTime = Quantity("%d [s]" % t); r.Name = "Expansion radial del lumen - paso %d" % t
    except: log("expansion radial: " + traceback.format_exc())
    A.WriteInputFile(DIR + r"\%s_ds.dat" % CASO)
    log("resolviendo...")
    A.Solve(True)
    log("estado de la solucion: %s" % S.ObjectState)
    for r in S.Children:
        try: log("%s | min %s | max %s | prom %s | %s" % (r.Name, r.Minimum, r.Maximum, r.Average, r.ObjectState))
        except: log("%s | %s" % (r.Name, r.ObjectState))
    gs = Ansys.Mechanical.Graphics.GraphicsImageExportSettings()
    gs.Width, gs.Height = 1600, 900
    if not os.path.isdir(DIR + r"\figuras"): os.makedirs(DIR + r"\figuras")
    for i, r in enumerate(S.Children):
        try:
            r.Activate(); ExtAPI.Graphics.Camera.SetFit()
            ExtAPI.Graphics.ExportImage(DIR + r"\figuras\%s_%02d.png" % (CASO, i), GraphicsImageExportFormat.PNG, gs)
        except: log("sin imagen de %s: %s" % (r.Name, traceback.format_exc().splitlines()[-1]))
except:
    log(traceback.format_exc())
log("fin"); LOG.close()
