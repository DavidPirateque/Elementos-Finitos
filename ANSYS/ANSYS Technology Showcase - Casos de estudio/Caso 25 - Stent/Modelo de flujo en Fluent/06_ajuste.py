# Fluent (consola de Python): deja el caso listo para actualizarlo desde Workbench, a 60 ml/min
import traceback, os, math, time
D = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
CASO = open(D + r"\scripts\caso_flujo.txt").read().strip()
L = open(D + r"\log_ajuste_%s.txt" % CASO, "w")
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
intenta("entrada", lambda: entrada(60.0))
intenta("inicializacion", lambda: st.solution.initialization.hybrid_initialize())
def iteraciones():
    r = st.solution.run_calculation
    for f in (lambda: setattr(r, "iter_count", 300), lambda: r.parameters.set_state({"iter_count": 300}), lambda: solver.tui.solve.set.number_of_iterations(300)):
        intenta("  ajuste de iteraciones", f)
    return str(r.get_state())[:600]
intenta("iteraciones", iteraciones)
log("fin")
L.close()
