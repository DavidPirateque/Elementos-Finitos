# Fluent (consola de Python): flujo laminar permanente de sangre, con perfil parabolico a la entrada, para tres caudales
import traceback, os, math, time
D = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
CASO = open(D + r"\scripts\caso_flujo.txt").read().strip()
L = open(D + r"\log_fluent_%s.txt" % CASO, "w")
def log(t): L.write(str(t) + "\n"); L.flush()
def intenta(n, f):
    try: r = f(); log("[ok] %s %s" % (n, "" if r is None else r)); return True
    except Exception: log("[ERROR] %s: %s" % (n, traceback.format_exc()[-900:])); return False
log("caso " + CASO)
try: st = solver.settings
except Exception: st = settings
RO, MU = 1060.0, 0.0035                                     # sangre newtoniana: kg/m3 y Pa s
R0 = {"sin_stent": 1.5941e-3, "implementacion": 1.5941e-3, "reconstruccion": 1.5938e-3}[CASO]
AREA = math.pi * R0**2
CAUDALES = [30.0, 60.0, 90.0]                               # ml/min
def transcribe():
    a = D.replace("\\", "/") + "/consola_fluent_%s.txt" % CASO
    try: solver.tui.file.stop_transcript()
    except Exception: pass
    if os.path.exists(a): os.remove(a)
    solver.tui.file.start_transcript(a)
intenta("transcripcion", transcribe)
intenta("laminar", lambda: setattr(st.setup.models.viscous, "model", "laminar"))
def sangre():
    a = st.setup.materials.fluid["air"]
    a.density.value = RO; a.viscosity.value = MU
    return "%s %s" % (a.density(), a.viscosity())
intenta("sangre", sangre)
intenta("condiciones", lambda: str(st.setup.boundary_conditions.get_state())[:1500])
def entrada(q):
    v = 2 * q * 1e-6 / 60 / AREA                              # velocidad en el eje del perfil parabolico, m/s
    e = "max(0 [m/s], %.8f [m/s] * (1 - (x^2 + y^2) / (%.7f [m])^2))" % (v, R0)
    st.setup.boundary_conditions.velocity_inlet["inlet"].momentum.velocity_magnitude.value = e
    return e
def metodos():
    m = st.solution.methods
    m.p_v_coupling.flow_scheme = "Coupled"
    for eq in st.solution.monitor.residual.equations.get_object_names():
        st.solution.monitor.residual.equations[eq].absolute_criteria = 1e-6
    return "%s" % m.p_v_coupling.flow_scheme()
intenta("metodos", metodos)
def limpia(grupo):
    for n in list(grupo.get_object_names()): del grupo[n]
def planos():
    g = st.results.surfaces.iso_surface; limpia(g)
    for n, campo, v in (("z00", "z-coordinate", 0.0), ("z15", "z-coordinate", 0.015), ("eje", "x-coordinate", 0.0)):
        g.create(n)
        if n == "z00": log("  plano: %s" % g[n].get_state())
        g[n].field = campo; g[n].iso_values = [v]
        log("  %s %s" % (n, g[n].get_state()))
REP = [("p00", "surface-areaavg", "pressure", "z00"), ("p15", "surface-areaavg", "pressure", "z15"), ("pent", "surface-areaavg", "pressure", "inlet"),
       ("t00", "surface-massavg", "total-pressure", "z00"), ("t15", "surface-massavg", "total-pressure", "z15"),
       ("wss_prom", "surface-areaavg", "wall-shear", "wall-lumen"), ("wss_max", "surface-facetmax", "wall-shear", "wall-lumen"), ("wss_min", "surface-facetmin", "wall-shear", "wall-lumen"),
       ("vmax", "surface-facetmax", "velocity-magnitude", "eje")]
hechos = []
def reportes():
    f = st.solution.report_definitions.flux
    for n, b in (("q_ent", "inlet"), ("q_sal", "outlet")):
        def uno():
            if n not in f.get_object_names(): f.create(n)
            f[n].report_type = "flux-massflow"; f[n].boundaries = [b]
        if intenta("  reporte " + n, uno): hechos.append(n)
    g = st.solution.report_definitions.surface
    for n, tipo, campo, sup in REP:
        def uno():
            if n not in g.get_object_names(): g.create(n)
            g[n].report_type = tipo; g[n].field = campo; g[n].surface_names = [sup]
        if intenta("  reporte " + n, uno): hechos.append(n)
def planos_tui():
    for n, c, v in (("z00", "z-coordinate", "0"), ("z15", "z-coordinate", "0.015"), ("eje", "x-coordinate", "0")): solver.tui.surface.iso_surface(c, n, "()", "()", v, "()")
def imagenes():
    g = st.results.graphics
    def tam():
        g.picture.use_window_resolution = False; g.picture.x_resolution = 2400; g.picture.y_resolution = 1100
    intenta("  tamano", tam)
    def limpio():
        e = preferences.Graphics.GraphicsEffects; n = [k for k in dir(e) if not k.startswith("_")]; log("  efectos %s" % n)
        for k in n:
            if k.endswith("Enabled") and any(z in k for z in ("Grid", "Reflec", "Shadow")): intenta("   " + k, lambda: setattr(e, k, False))
    intenta("  fondo limpio", limpio)
    for n, campo, sup in (("velocidad", "velocity-magnitude", "eje"), ("presion", "pressure", "eje"), ("esfuerzo_pared", "wall-shear", "wall-lumen")):
        def uno():
            if n not in g.contour.get_object_names(): g.contour.create(n)
            g.contour[n].field = campo; g.contour[n].surfaces_list = [sup]; g.contour[n].display()
            g.views.restore_view(view_name="right" if sup == "eje" else "isometric"); g.views.auto_scale()
            intenta("  acerca", lambda: g.views.camera.zoom(factor=2.6 if sup == "eje" else 1.8))
            g.picture.save_picture(file_name=D + r"\figuras\flujo_%s_%s.png" % (CASO, n))
        intenta("  imagen " + n, uno)
def valor(n):
    r = st.solution.report_definitions.compute(report_defs=[n])
    return float(r[0][n][0])
def iteracion():
    for f in (lambda: solver.scheme_eval.scheme_eval("(%rpgetvar 'iteration)"), lambda: solver.scheme.eval("(%rpgetvar 'iteration)"), lambda: solver.rp_vars("iteration")):
        try: return f()
        except Exception: pass
    return "?"
def itera(q):
    # avanza en tandas y termina cuando la caida de presion, el esfuerzo en la pared y el balance de masa dejan de cambiar
    ant = None; quietas = 0; t0 = time.time()
    for k in range(1, 601):
        st.solution.run_calculation.iterate(iter_count=5)
        if k % 5: continue
        a = (valor("p00") - valor("p15"), valor("wss_prom")); qe = valor("q_ent"); des = abs(qe + valor("q_sal")) / abs(qe)
        cam = max(abs(x - y) / abs(x) for x, y in zip(a, ant)) if ant else 1.0
        log("    tanda %d iteracion %s: dP %.5f Pa, pared %.5f Pa, masa %.1e, cambio %.1e, %d s" % (k, iteracion(), a[0], a[1], des, cam, time.time() - t0))
        quietas = quietas + 1 if cam < 2e-5 and des < 1e-5 else 0
        ant = a
        if quietas >= 2: return "ESTABLE en %d tandas" % k
        if time.time() - t0 > 2400: break
    raise Exception("no se estabilizo")
def guarda(q):
    base = D.replace("\\", "/") + "/flujo_%s_%g" % (CASO, q)
    for x in (".cas.h5", ".dat.h5"):
        if os.path.exists(base + x): os.remove(base + x)
    st.file.write(file_type="case-data", file_name=base + ".cas.h5")
def borra_reportes():
    limpia(st.solution.report_definitions.surface); limpia(st.solution.report_definitions.flux)
intenta("borrar reportes anteriores", borra_reportes)
ok = True
for q in CAUDALES:
    ok = intenta("entrada %g ml/min" % q, lambda: entrada(q)) and ok
    ok = intenta("inicializacion", lambda: st.solution.initialization.hybrid_initialize()) and ok      # la expresion de la entrada se compila al inicializar
    if q == CAUDALES[0]:
        if not intenta("planos", planos): intenta("planos por consola", planos_tui)
        intenta("reportes", reportes)
    ok = intenta("CONVERGENCIA %g" % q, lambda: itera(q)) and ok
    if not ok: break
    for n in hechos: intenta("RES %g %s" % (q, n), lambda: valor(n))
    intenta("guardar %g" % q, lambda: guarda(q))
    if q == 60.0: intenta("imagenes", imagenes)
log("fin ok" if ok else "fin con errores")
L.close()
