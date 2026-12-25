# Simulador en Python

[Elementos Finitos](../../../..) / [ANSYS](../../..) / [ANSYS Technology Showcase: casos de estudio](../..) / [Caso 25 - Stent](..) / **Simulador en Python**

Modelo propio de una dimensión que acompaña las simulaciones del caso en ANSYS Mechanical.

- **El vaso.** La arteria con placa se resuelve como un tubo de dos capas bajo presión interna: método de Galerkin, grandes deformaciones, elementos de Lagrange y Newton-Raphson, con los mismos materiales de ANSYS.
- **El stent.** Se agrega como un resorte radial, calibrado con dos corridas de ANSYS (acero 316L y Nitinol).

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DavidPirateque/Elementos-Finitos/blob/main/ANSYS/ANSYS%20Technology%20Showcase%20-%20Casos%20de%20estudio/Caso%2025%20-%20Stent/Simulador%20en%20Python/Simulador%20del%20stent.ipynb)

## Archivos

| Archivo | Contenido |
|---|---|
| [`Simulador del stent.ipynb`](Simulador%20del%20stent.ipynb) | Cuaderno completo: planteamiento, código, verificación, comparación con ANSYS y controles interactivos. Se ejecuta en Colab sin instalar nada |
| `cilindro.py` | Modelo de elementos finitos del vaso |
| `simulador_stent.py` | El mismo modelo con el stent, en una ventana de escritorio con controles |

## Qué verifica el cuaderno

| Comprobación | Resultado |
|---|---|
| Esfuerzo de la arteria contra la derivada de la energía de deformación | Error relativo de 6 × 10⁻¹⁵ |
| Solución exacta de Lamé para dos capas, con presión pequeña | Diferencia de 0,0002 % |
| Expansión radial con el balón, contra ANSYS (tres placas) | Diferencia de −1,4 a −2,2 % |
| Radio del lumen con el stent implantado, contra ANSYS (alambre sin fluencia) | Diferencia de hasta 0,3 % |

## Intervalo de validez

El resorte que representa el stent es elástico. El modelo es aplicable mientras el alambre no entre en fluencia. Cuando la deformación plástica del alambre en ANSYS supera 3 %, el modelo sobreestima el radio del lumen entre 2 y 3 %, y no es aplicable.

## Ejecución local

```
pip install numpy pandas matplotlib
python simulador_stent.py            # ventana con controles
python simulador_stent.py --tabla    # solo la comparación con ANSYS
```
