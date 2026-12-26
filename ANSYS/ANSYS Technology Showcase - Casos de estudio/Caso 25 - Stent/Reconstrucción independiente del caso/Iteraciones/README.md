# Iteraciones

[Elementos Finitos](../../../../..) / [ANSYS](../../../..) / [ANSYS Technology Showcase: casos de estudio](../../..) / [Caso 25 - Stent](../..) / [Reconstrucción independiente](..) / **Iteraciones**

Registro de todas las corridas del modelo, también las que no convergieron: qué se modificó en cada una, qué avance alcanzó y qué se concluye.

| Carpeta | Corridas | Estado |
|---|---|---|
| [Placa normal](Placa%20normal) | 8, con la placa de la Showcase (E = 2,19 MPa) | Convergió |
| [Placa densa](Placa%20densa) | 8, con una placa calcificada (E = 12 MPa) | Convergió con el tubo completo |

## Cómo leer las tablas

- **Descarga:** es el paso 4, cuando se retira el balón y el vaso se apoya sobre el stent. Concentra la dificultad numérica, porque el contacto cambia de estado en muchos puntos a la vez. Al 100 % la solución está completa.
- **Iteración:** cada corrección de Newton-Raphson hasta alcanzar el equilibrio de fuerzas.
- **`avance.png`:** porcentaje de la descarga según las iteraciones. Un tramo horizontal indica iteraciones sin avance de la carga.
- **`historial.csv`:** los mismos datos subpaso por subpaso, con punto y coma como separador.

Todas las corridas son de ANSYS Student 2027 R1 en un portátil de 4 núcleos.
