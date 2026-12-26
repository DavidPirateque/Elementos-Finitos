# Meshing: malla del lumen por barrido, con capas finas en la pared. CASO lo pone 03_geometria_y_malla.wbjn antes de este texto
import traceback, System
DIR = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
LOG = open(DIR + r"\log_malla_flujo_%s.txt" % CASO, "w")
def log(t): LOG.write("".join([c if ord(c) < 128 else " " for c in (u"%s" % t)]) + "\n"); LOG.flush()
M = ExtAPI.DataModel.Project.Model; m = M.Mesh; geo = ExtAPI.DataModel.GeoData
def sel(ids):
    s = ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities); s.Ids = list(ids); return s
def opcion(o, propiedad, titulo, texto):
    # escoge el valor de una lista de opciones por el texto que muestra Meshing en sus propiedades
    vistos = []
    for v in range(8):
        try: setattr(o, propiedad, v)
        except: continue
        t = [p.StringValue for p in o.VisibleProperties if p.Caption == titulo]; vistos.append((v, t))
        if t and t[0].lower() == texto.lower(): return "%s = %d" % (texto, v)
    raise Exception("%s: %s" % (propiedad, vistos))
def intenta(n, f):
    try: log("[ok] %s %s" % (n, f() or "")); return True
    except: log("[ERROR] %s: %s" % (n, traceback.format_exc())); return False
try:
    esc = 1000.0 if str(geo.Unit).lower() in ("m", "meter", "meters") else 1.0
    b = [b for a in geo.Assemblies for p in a.Parts for b in p.Bodies][0]
    ent = [f for f in b.Faces if abs(f.Centroid[2]*esc + 3) < 1e-3]; sal = [f for f in b.Faces if abs(f.Centroid[2]*esc - 18) < 1e-3]
    par = [f for f in b.Faces if f.Id not in [x.Id for x in ent + sal]]
    log("caras: entrada %d, salida %d, pared %d; volumen %.4f" % (len(ent), len(sal), len(par), b.Volume*esc**3))
    for c in list(m.Children): c.Delete()
    for c in (list(M.NamedSelections.Children) if M.NamedSelections else []): c.Delete()
    for n, fs in (("inlet", ent), ("outlet", sal), ("wall-lumen", par)):
        ns = M.AddNamedSelection(); ns.Name = n; ns.Location = sel([f.Id for f in fs])
    intenta("preferencia CFD", lambda: setattr(m, "PhysicsPreference", MeshPhysicsPreferenceType.CFD))
    intenta("solver Fluent", lambda: setattr(m, "SolverPreference", MeshSolverPreferenceType.Fluent))
    intenta("tamano", lambda: setattr(m, "ElementSize", Quantity("0.12 [mm]")))
    def barrido():
        me = m.AddAutomaticMethod(); me.Location = sel([b.Id]); me.Method = MethodType.Sweep
        t = opcion(me, "SourceTargetSelection", "Src/Trg Selection", "Manual Source"); me.SourceLocation = sel([ent[0].Id])
        try: me.SweepESizeType = 1
        except: pass
        me.SweepNumberDivisions = 210
        return "%s %s" % (me.Method, t)
    intenta("barrido", barrido)
    def cara():
        s = m.AddSizing(); s.Location = sel([ent[0].Id]); s.Type = SizingType.ElementSize; s.ElementSize = Quantity("0.12 [mm]"); s.Behavior = SizingBehavior.Hard
        e = m.AddSizing(); e.Location = sel([x.Id for x in ent[0].Edges]); e.Type = SizingType.NumberOfDivisions; e.NumberOfDivisions = 120; e.Behavior = SizingBehavior.Hard
    intenta("tamano de la entrada", cara)
    def capas():
        i = m.AddInflation(); i.Location = sel([ent[0].Id]); i.BoundaryLocation = sel([x.Id for x in ent[0].Edges])
        t = opcion(i, "InflationOption", "Inflation Option", "Total Thickness"); i.MaximumLayers = 10; i.GrowthRate = 1.15; i.MaximumThickness = Quantity("0.4 [mm]")
        return t
    intenta("capas de pared", capas)
    def genera():
        m.GenerateMesh()
        if m.Elements == 0: raise Exception("sin elementos")
        return "%d nodos, %d elementos, %s" % (m.Nodes, m.Elements, m.ObjectState)
    if not intenta("malla", genera):
        for c in list(m.Children):
            if "Automatic" in str(c.GetType()) or "Inflation" in str(c.GetType()) or "Sizing" in str(c.GetType()): c.Delete()
        def tetra():
            i = m.AddInflation(); i.Location = sel([b.Id]); i.BoundaryLocation = sel([f.Id for f in par])
            t = opcion(i, "InflationOption", "Inflation Option", "Total Thickness"); i.MaximumLayers = 8; i.GrowthRate = 1.15; i.MaximumThickness = Quantity("0.35 [mm]")
        intenta("capas para tetraedros", tetra); intenta("malla de tetraedros", genera)
    for x in ExtAPI.Application.Messages:
        try: log("MENSAJE %s: %s" % (x.Severity, x.DisplayString))
        except: pass
except: log("[ERROR] %s" % traceback.format_exc())
log("fin"); LOG.close()
