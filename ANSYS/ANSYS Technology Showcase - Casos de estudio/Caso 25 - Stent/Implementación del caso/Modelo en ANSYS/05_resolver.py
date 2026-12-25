# Mechanical: resuelve la replica exacta, guarda resultados y figuras
import traceback, os, shutil, System
DIR = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
CASO = "replica_exacta"
LOG = open(DIR + r"\log_replica_exacta.txt", "w")
def limpia(t): return "".join([c if ord(c) < 128 else " " for c in str(t)])
def log(t): LOG.write(limpia(t) + "\n"); LOG.flush()
M = ExtAPI.DataModel.Project.Model; A = M.Analyses[0]; S = A.Solution
try:
    log("inicio")
    t0 = System.DateTime.Now
    A.Solve(True)
    log("solucion %s en %.1f min" % (S.ObjectState, (System.DateTime.Now - t0).TotalMinutes))
    for r in S.Children:
        try: log("%s | min %s | max %s | prom %s | %s" % (r.Name, r.Minimum, r.Maximum, r.Average, r.ObjectState))
        except: pass
    try: shutil.copy(os.path.join(A.WorkingDir, "solve.out"), DIR + r"\replica_exacta_solve.out")
    except: log("sin copia de solve.out")
    for r in S.Children:
        try:
            if "paso" in r.Name: r.ExportToTextFile(DIR + r"\figuras\%s_%s.txt" % (CASO, r.Name.replace(" ", "_").replace("-", "").replace("__", "_").lower()))
        except: log("sin datos de " + r.Name)
    for x in ExtAPI.Application.Messages:
        try: log("MENSAJE %s: %s" % (x.Severity, x.DisplayString))
        except: pass
except:
    log(traceback.format_exc())
log("fin"); LOG.close()
