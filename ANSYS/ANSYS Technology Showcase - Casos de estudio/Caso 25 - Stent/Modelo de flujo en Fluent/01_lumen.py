# Python Script, API Version = V271
# Solido del lumen deformado (SpaceClaim, Ansys 2027 R1). El caso se lee de caso_flujo.txt; las secciones, de lumen_<caso>.txt, en mm
import traceback, System
from System.Collections.Generic import List, ICollection
from SpaceClaim.Api.V271 import Part, DesignBody, Window
from SpaceClaim.Api.V271.Geometry import *
from SpaceClaim.Api.V271.Modeler import Body
S = r"D:\Proyecto - Elementos Finitos\Stent desde cero\scripts"
CASO = open(S + r"\caso_flujo.txt").read().strip()
LOG = open(r"D:\Proyecto - Elementos Finitos\Stent desde cero\log_lumen_%s.txt" % CASO, "w")
def log(t): LOG.write(str(t) + "\n"); LOG.flush()
MM = 1e-3
try:
    raiz = Window.ActiveWindow.Document.MainPart
    for b in list(raiz.Bodies): b.Delete()
    perfiles = List[ICollection[ITrimmedCurve]]()
    for l in open(S + r"\lumen_%s.txt" % CASO):
        pts = List[Point]()
        for p in l.split():
            x, y, z = [float(v) * MM for v in p.split(",")]; pts.Add(Point.Create(x, y, z))
        c = List[ITrimmedCurve](); c.Add(CurveSegment.Create(NurbsCurve.CreateFromKnotPoints(True, pts))); perfiles.Add(c)
    log("secciones %d" % perfiles.Count)
    # superficie de la pared por secciones, cerrada con una tapa plana en cada extremo
    cuerpo = Body.LoftProfiles(perfiles, False, False)
    log("pared: caras %d, cerrado %s" % (cuerpo.Faces.Count, cuerpo.IsClosed))
    if not cuerpo.IsClosed:
        tapas = List[Body]()
        for c, z in ((perfiles[0], -3.0), (perfiles[perfiles.Count - 1], 18.0)):
            tapas.Add(Body.CreatePlanarBody(Plane.Create(Frame.Create(Point.Create(0, 0, z * MM), Direction.DirX, Direction.DirY)), c))
        cuerpo.Stitch(tapas, 1e-6, None)
    d = DesignBody.Create(raiz, "Lumen", cuerpo)
    log("volumen %.5f mm3, caras %d, cerrado %s" % (cuerpo.Volume * 1e9, cuerpo.Faces.Count, cuerpo.IsClosed))
except: log(traceback.format_exc())
log("fin"); LOG.close()
