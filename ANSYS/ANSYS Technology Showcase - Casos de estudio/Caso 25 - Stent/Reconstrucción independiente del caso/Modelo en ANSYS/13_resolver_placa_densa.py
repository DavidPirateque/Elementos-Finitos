# Mechanical: resuelve el caso que dejo listo 17_densa_dinamica.py y anota los resultados
import traceback, os, System
DIR = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
LOG = open(DIR + r"\log_serie6.txt", "w")
def log(t): LOG.write("".join(c if ord(c) < 128 else "?" for c in (u"%s" % t)) + "\n"); LOG.flush()
A = ExtAPI.DataModel.Project.Model.Analyses[0]; S = A.Solution
try:
    t0 = System.DateTime.Now; log("inicio")
    A.Solve(True)
    log("solucion %s en %.1f min" % (S.ObjectState, (System.DateTime.Now - t0).TotalMinutes))
    for r in S.Children:
        try: log("%s | min %s | max %s | prom %s | %s" % (r.Name, r.Minimum, r.Maximum, r.Average, r.ObjectState))
        except: pass
        if "BeamTool" in str(r.GetType()):
            for v in r.Children:
                try: log("  viga %s | min %s | max %s" % (v.Name, v.Minimum, v.Maximum))
                except: pass
    d = System.IO.Path.Combine(A.WorkingDir, "solve.out")
    if os.path.exists(d):
        for l in open(d):
            if "ALAMBRE paso" in l and "svm" in l and "(" not in l: log("  " + l.strip())
        System.IO.File.Copy(d, DIR + r"\placa_densa_dinamica_solve.out", True)
except: log("[ERROR] " + traceback.format_exc())
log("fin"); LOG.close()
