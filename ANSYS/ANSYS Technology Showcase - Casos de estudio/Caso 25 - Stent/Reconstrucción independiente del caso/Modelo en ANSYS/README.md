# Modelo en ANSYS

Los scripts construyen el modelo completo, lo resuelven y exportan las figuras. Se probaron en ANSYS Student 2027 R1.

| Archivo | Dónde se corre | Qué hace |
|---|---|---|
| `01_geometria.py` | SpaceClaim | Dibuja la placa, la arteria y el stent. Lo llama `02`. |
| `02_proyecto.wbjn` | Workbench | Crea el proyecto y genera la geometría |
| `03_modelo.py` | Mechanical | Materiales, malla, contacto, cargas y resultados. Lo llama `04`. |
| `04_modelo.wbjn` | Workbench | Abre Mechanical y arma el modelo |
| `05_solucion.py` | Mechanical | Ajusta el contacto y los apoyos, y resuelve el caso base. Lo llama `06`. |
| `06_solucion.wbjn` | Workbench | Lanza la solución |
| `07_figuras.py` | Mechanical | Exporta las figuras y los datos |
| `08_mallas_y_extensiones.py` | Mechanical | Tres mallas, Nitinol y placa densa |
| `09_contacto_aumentado.py` | Mechanical | Placa densa y caso base con otra formulación de contacto |
| `10_plasticidad.py` | Mechanical | Caso base y placa densa con acero elastoplástico |
| `11_placa_densa.py` | Mechanical | Placa densa con ajustes de convergencia |
| `12_placa_densa_dinamica.py` | Mechanical | Pasa la descarga de la placa densa a cálculo dinámico |
| `13_resolver_placa_densa.py` | Mechanical | Resuelve ese caso y anota los resultados |
| `materiales.xml` | | Propiedades de los cinco materiales |

## Cómo correrlos

1. Cree una carpeta de trabajo y copie estos archivos dentro de una subcarpeta llamada `scripts`.
2. Cambie la variable `DIR`, al inicio de cada archivo, por la ruta de su carpeta de trabajo.
3. En Workbench, use *File > Scripting > Run Script File* con `02`, `04` y `06`, en ese orden.
4. En Mechanical, use *Automation > Run Macro* con los archivos `07` a `13`, en orden.

En un portátil de 4 núcleos, el caso base tarda unos 25 minutos, la malla fina cerca de 80 y el caso elastoplástico cerca de 65. La placa densa con cálculo dinámico tardó 160 minutos.
