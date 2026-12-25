# Mechanical: corrige el sistema cilindrico, limpia el arbol y exporta las figuras de la corrida actual
import traceback, os
DIR = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
CASO = "malla_media"
LOG = open(DIR + r"\log_arreglos.txt", "w")
def log(t): LOG.write(str(t) + "\n"); LOG.flush()
M = ExtAPI.DataModel.Project.Model; A = M.Analyses[0]; S = A.Solution
def intenta(nombre, f):
    try: log("[ok] %s %s" % (nombre, f() or ""))
    except: log("[ERROR] %s: %s" % (nombre, traceback.format_exc()))

def cilindrico():
    c = [x for x in M.CoordinateSystems.Children if x.Name.startswith("Cil")][0]
    c.OriginDefineBy = CoordinateSystemAlignmentType.Fixed
    c.OriginX = c.OriginY = c.OriginZ = Quantity("0 [mm]")
    return c.ObjectState
intenta("origen del sistema cilindrico", cilindrico)
def limpia():
    for r in list(A.Children):
        if "RemoteDisplacement" in str(r.GetType()) and r.Suppressed: r.Delete()
intenta("quitar los apoyos suprimidos", limpia)
intenta("evaluar resultados", lambda: S.EvaluateAllResults())
for r in S.Children:
    try: log("%s | min %s | max %s | prom %s | %s" % (r.Name, r.Minimum, r.Maximum, r.Average, r.ObjectState))
    except: log("%s | %s" % (r.Name, r.ObjectState))
for o in [M, M.Geometry, M.Materials, M.CoordinateSystems, M.Connections, M.Mesh, A] + list(A.Children):
    log("  estado %s: %s" % (o.Name, o.ObjectState))

G = ExtAPI.Graphics
CARPETA = DIR + r"\figuras"
if not os.path.isdir(CARPETA): os.makedirs(CARPETA)
gs = Ansys.Mechanical.Graphics.GraphicsImageExportSettings()
gs.CurrentGraphicsDisplay = False
gs.Width, gs.Height = 1600, 900
def foto(obj, nombre):
    obj.Activate()
    G.Camera.SetFit()
    G.ExportImage(CARPETA + "\\%s_%s.png" % (CASO, nombre), GraphicsImageExportFormat.PNG, gs)
def corte(si):
    G.SectionPlanes.Clear()
    if si:
        sp = Ansys.Mechanical.Graphics.SectionPlane()
        sp.Center = Ansys.Mechanical.Graphics.Point([0, 0, 7.5], "mm")
        sp.Direction = Vector3D(1, 0, 0); sp.Name = "Corte"; sp.Type = SectionPlaneType.AlongDirection; sp.Active = True
        G.SectionPlanes.Add(sp)
def vista(x, y, z):
    G.Camera.ViewVector = Vector3D(x, y, z); G.Camera.UpVector = Vector3D(0, 1, 0)
intenta("vista", lambda: vista(0.8, 0.45, 0.4))
intenta("corte", lambda: corte(True))
def exporta(r, nombre): r.ExportToTextFile(CARPETA + "\\%s_%s.txt" % (CASO, nombre))
def limpio(t):
    for a, b in ((" ", "_"), ("-", ""), ("__", "_")): t = t.replace(a, b)
    return t.lower()
intenta("figura de la malla", lambda: foto(M.Mesh, "malla_corte"))
for r in S.Children:
    if "paso" in r.Name and "stent" not in r.Name: intenta("figura " + r.Name, lambda: foto(r, limpio(r.Name)))
intenta("sin corte", lambda: corte(False))
intenta("figura de las cargas", lambda: foto(A, "cargas"))
for r in S.Children:
    if "stent" in r.Name: intenta("figura " + r.Name, lambda: foto(r, limpio(r.Name)))
for r in S.Children:
    if "paso" in r.Name: intenta("datos " + r.Name, lambda: exporta(r, limpio(r.Name)))
log("fin"); LOG.close()
