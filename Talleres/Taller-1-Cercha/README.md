# Taller 1: cercha plana con elementos TRUSS 2D

Cálculo de una cercha de 12 nodos y 21 barras con el método matricial de la rigidez en Python, comparado con ANSYS.

**[Informe (PDF)](Informe.pdf)** · **[Cuaderno con el código](Taller1.ipynb)**

<div align="center">

![Deformada y fuerza en cada barra](figuras/resultados.png)

</div>

| Resultado | Python | ANSYS |
|---|---|---|
| Deformación máxima, nodo 4 | 4,2952 mm | 4,2952 mm |
| Deformación promedio | 3,0583 mm | 3,0583 mm |

- Los apoyos empujan hacia adentro con 3833 N, como en un arco. La cuerda superior trabaja a compresión y las verticales a tracción.
- Las seis barras de la cuerda superior superan su carga crítica de pandeo. El modelo lineal no detecta esa falla.

**Corrección sobre la entrega original.** La matriz de rotación tenía los signos del seno invertidos. La deformación total no cambiaba, pero las fuerzas en las barras inclinadas sí. El equilibrio de los nodos permitió detectarlo.

## Autores

David Santiago Pirateque Suárez<br>
Samuel Esteban Bermudez Villarreal

Las funciones base parten de las guías del curso, del profesor David Felipe Torres Arce. La revisión se hizo con apoyo de Claude (Anthropic).
