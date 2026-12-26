# Modelo de flujo en Fluent

[Elementos Finitos](../../../..) / [ANSYS](../../..) / [ANSYS Technology Showcase: casos de estudio](../..) / [Caso 25 - Stent](..) / **Modelo de flujo en Fluent**

Flujo laminar y permanente de sangre en el lumen deformado que calcula Mechanical. Comprueba el aumento de caudal que se estima con la ley de Poiseuille. Los resultados están en la [sección 6.8 de la implementación](../Implementaci%C3%B3n%20del%20caso#68-flujo-de-sangre-en-ansys-fluent) y en la [sección 6.6 de la reconstrucción](../Reconstrucci%C3%B3n%20independiente%20del%20caso#66-flujo-de-sangre-en-ansys-fluent).

| Archivo | Dónde se corre | Función |
|---|---|---|
| `01_lumen.py` | SpaceClaim | Construye el sólido del lumen a partir de sus secciones. Lo llama `03`. |
| `02_malla.py` | Meshing | Malla de hexaedros por barrido, con diez capas junto a la pared. Lo llama `03`. |
| `03_geometria_y_malla.wbjn` | Workbench | Crea un bloque *Fluid Flow (Fluent)* por geometría, con su sólido y su malla |
| `04_fluent.py` | Fluent | Material, condiciones de contorno, solución con tres caudales, reportes e imágenes. Lo llama `05`. |
| `05_resolver.wbjn` | Workbench | Abre Fluent en cada bloque y corre `04` |
| `06_ajuste.py` | Fluent | Deja el caso configurado a 60 ml/min. Lo llama `07`. |
| `07_actualizar.wbjn` | Workbench | Actualiza *Setup*, *Solution* y *Results* de cada bloque desde Workbench |
| `casos_fluent.txt` | | Geometrías que resuelven `05` y `07` |
| `lumen_sin_stent.txt` | | Secciones del vaso sin stent, en mm |
| `lumen_implementacion.txt` | | Secciones del lumen con el diseño propuesto, según la implementación |
| `lumen_reconstruccion.txt` | | Secciones del lumen con el diseño propuesto, según la reconstrucción |

## Uso

1. Copie estos archivos en una subcarpeta llamada `scripts`, dentro de su carpeta de trabajo.
2. Cambie las variables `DIR`, `S` y `D`, al inicio de cada archivo, por la ruta de su carpeta de trabajo.
3. En Workbench, use *File > Scripting > Run Script File* con `03`, `05` y `07`, en ese orden.

Se probó en ANSYS Student 2027 R1. En un portátil de 4 núcleos, cada geometría toma cerca de 25 minutos con los tres caudales. La actualización desde Workbench repite la solución a 60 ml/min y da el mismo resultado.
