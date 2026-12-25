# Examen 1: estructuras con elementos FRAME y TRUSS

Dos estructuras planas resueltas en Python y comparadas con ANSYS. El enunciado está reconstruido a partir de la solución entregada, porque el texto original no se conserva.

**[Informe (PDF)](Informe.pdf)** · **[Cuaderno con el código](Examen1.ipynb)**

<div align="center">

| Punto 1: marco | Punto 2: viga con dos barras |
|:---:|:---:|
| ![Marco](figuras/punto1.png) | ![Viga con dos barras](figuras/punto2.png) |

</div>

| Desplazamiento máximo en los nodos | Python | ANSYS | Error |
|---|---|---|---|
| Punto 1, nodo B | 0,062115 m | 0,062164 m | 0,08 % |
| Punto 2, nodo 3 | 97,424 m | 97,046 m | 0,39 % |

Son estructuras de ejercicio, con secciones muy pequeñas para la carga. Los desplazamientos del punto 2 están fuera de la teoría lineal: sirven para comprobar el método, no como diseño.

**Corrección sobre la entrega original.** En el punto 2 se había fijado de más el desplazamiento horizontal del nodo 2. También se corrigieron comentarios que no coincidían con el modelo.

## Autor

David Santiago Pirateque Suárez. Las funciones base parten de las guías del curso, del profesor David Felipe Torres Arce. La revisión se hizo con apoyo de Claude (Anthropic).
