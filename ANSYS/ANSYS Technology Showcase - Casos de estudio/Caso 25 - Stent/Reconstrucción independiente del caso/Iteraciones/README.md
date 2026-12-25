# Iteraciones

[Elementos Finitos](../../../../..) / [ANSYS](../../../..) / [ANSYS Technology Showcase: casos de estudio](../../..) / [Caso 25 - Stent](../..) / [Reconstrucción independiente](..) / **Iteraciones**

Registro de todas las corridas del modelo, también las que no convergieron: qué se cambió en cada una, hasta dónde llegó y qué se aprendió.

| Carpeta | Corridas | Estado |
|---|---|---|
| [Placa normal](Placa%20normal) | 8, con la placa de la Showcase (E = 2,19 MPa) | Convergió |
| [Placa densa](Placa%20densa) | 8, con una placa calcificada (E = 12 MPa) | Convergió con el tubo completo |

## Cómo leer las tablas

- **Descarga:** es el paso 4, cuando se retira el balón y el vaso se cierra sobre el stent. Es la parte difícil, porque el contacto cambia de estado en muchos puntos a la vez. Al 100 % la solución está completa.
- **Iteración:** cada vez que ANSYS corrige la solución hasta que las fuerzas quedan en equilibrio.
- **`avance.png`:** porcentaje de la descarga según las iteraciones. Si la curva se aplana, la corrida gasta iteraciones sin avanzar.
- **`historial.csv`:** los mismos datos subpaso por subpaso, con punto y coma como separador.

Todas las corridas son de ANSYS Student 2027 R1 en un portátil de 4 núcleos.
