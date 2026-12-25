# Taller 2: pórtico plano con elementos FRAME y TRUSS

Cálculo de una viga quebrada sobre dos barras verticales, con 10 kN/m de carga distribuida, en Python y ANSYS.

**[Informe (PDF)](Informe.pdf)** · **[Cuaderno con el código](Taller2.ipynb)**

<div align="center">

![Nodos, elementos, carga y apoyos](figuras/modelo.png)

</div>

| Resultado | Python | ANSYS | Error |
|---|---|---|---|
| Descenso del nodo 2 | 2,980 mm | 2,980 mm | 0,00 % |
| Reacción vertical, nodo 6 | 31 206,1 N | 31 205 N | < 0,01 % |
| Reacción vertical, nodo 5 | 12 170,8 N | 12 171 N | < 0,01 % |
| Reacción vertical, C | 1623,1 N | 1623,8 N | 0,04 % |

- Las reacciones suman los 45 000 N aplicados.
- Los 2,98 mm son el descenso de un nodo, no la deflexión máxima. Al dividir los tramos, la teoría lineal da más de 2 m en el vano: la comparación valida el ensamble, pero la viga de 20 mm fallaría con esa carga.

**Cambios sobre la entrega original.** El tramo C–D usaba en el código el área de las barras y no la de la viga. Al corregirlo solo cambia de forma apreciable el desplazamiento vertical de D. La sección sobre la deflexión en el vano es nueva.

## Autores

David Santiago Pirateque Suárez<br>
Samuel Esteban Bermudez Villarreal

Las funciones base parten de las guías del curso, del profesor David Felipe Torres Arce. La revisión se hizo con apoyo de Claude (Anthropic).
