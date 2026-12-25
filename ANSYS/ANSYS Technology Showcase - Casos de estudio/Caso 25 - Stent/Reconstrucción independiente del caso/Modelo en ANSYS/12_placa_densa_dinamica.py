# Mechanical: placa densa con acero elastoplastico, descarga dinamica implicita con masa escalada (metodo de los intentos 7 y 8)
import traceback
DIR = r"D:\Proyecto - Elementos Finitos\Stent desde cero"
LOG = open(DIR + r"\log_serie5.txt", "w")
def log(t): LOG.write(str(t) + "\n"); LOG.flush()
M = ExtAPI.DataModel.Project.Model; A = M.Analyses[0]; S = A.Solution
def quita(*n):
    for c in [c for c in A.Children if "CommandSnippet" in str(c.GetType()) and c.Name.startswith(n)]: c.Delete()
try:
    quita("Convergencia", "Dinamica")
    k = A.AddCommandSnippet(); k.Name = "Dinamica: masa y arranque"
    k.StepSelectionMode = SequenceSelectionType.First
    k.Input = """! Los pasos 1 a 3 se resuelven como estaticos (timint,off). Densidades por 1e4 para que la inercia frene los saltos del paso 4
fini
/prep7
mp,dens,1,1.45e-5
mp,dens,2,1.066e-5
mp,dens,3,8e-5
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
    log([(c.Name) for c in A.Children])
    A.WriteInputFile(DIR + r"\placa_densa_dinamica_ds.dat")
    log("archivo escrito; solucion: %s" % S.ObjectState)
except: log("[ERROR] " + traceback.format_exc())
log("fin"); LOG.close()
