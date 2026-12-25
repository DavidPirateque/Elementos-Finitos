# Modelo 1D en Python

Resuelve la etapa del balón como un cilindro de dos capas bajo presión interna, con el método de Galerkin y grandes deformaciones.

| Archivo | Qué hace |
|---|---|
| `cilindro.py` | Modelo de elementos finitos: elementos lineales, cuadráticos y cúbicos |
| `comprobaciones.py` | Verifica el esfuerzo de la arteria y el modelo 1D contra soluciones exactas |
| `graficas.py` | Genera las gráficas del informe en la carpeta **Figuras** |

```
pip install numpy matplotlib
python cilindro.py
python comprobaciones.py
python graficas.py
```
