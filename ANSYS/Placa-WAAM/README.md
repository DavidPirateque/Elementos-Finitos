# Placa de sustrato de una máquina WAAM

*Análisis térmico transitorio y estructural en ANSYS, comparado con un modelo propio en Python*

[Elementos Finitos](../..) / [ANSYS](..) / **Placa WAAM**

Jorge Nicolás Garzón Acevedo (modelo en Python)<br>
David Santiago Pirateque Suárez (réplica en ANSYS)

<div align="center">

![Temperatura en ANSYS y en el modelo de Nicolás](figuras/ciclos-termicos.png)

</div>

## El problema

En la manufactura aditiva por arco (WAAM), un arco de soldadura deposita cordones de metal sobre una placa de sustrato. El calor pasa a la placa base de la máquina, que se calienta, se dobla y se fatiga. Interesa saber cuánto se calienta cada placa y cuánto hay que esperar entre un cordón y el siguiente.

Nicolás resolvió el problema en el cuaderno [`WAAM_Analisis_Termico_Placas_V2`](https://colab.research.google.com/drive/1rCn8NyhKHtOa6XfGVTZq2cEKR8C96ruy) y dejó pendiente contrastarlo con ANSYS. Aquí se hace esa comparación.

| | Modelo de Nicolás | Réplica |
|---|---|---|
| **Temperatura** | Volúmenes finitos 3D, esquema explícito, pasos de 0,04 s | Elementos finitos (SOLID70), esquema implícito, pasos de 0,5 s |
| **Placa base** | Elementos finitos propios: cáscara Q4 con teoría de Mindlin | SHELL181 |
| **Contacto entre placas** | Conductancia de 1000 W/m²K | CONTA174 con la misma conductancia |
| **Apoyos** | Resortes que solo empujan, por conjunto activo | COMBIN39 con la misma ley |

## Datos comunes

- **Sustrato:** acero, 250 × 150 × 12,7 mm, con celdas de 2,5 mm y 8 capas.
- **Placa base:** acero A36, 990 × 390 × 9,525 mm, con celdas de 5 mm y 4 capas.
- **Arco:** 20 V, 128 A y eficiencia de 0,8, es decir, 2048 W. Avanza a 130 mm/min y su calor se reparte con el doble elipsoide de Goldak.
- **Material:** conductividad y calor específico según la temperatura (EN 1993-1-2), con calor latente de fusión.
- **Pérdidas:** convección y radiación en las caras libres.
- **Única diferencia en el material:** la conductividad se duplica de golpe a 1500 °C para imitar el metal líquido. En ANSYS ese salto se repartió entre 1400 y 1600 °C, porque el cálculo implícito no convergía.
- **Secuencia:** 6 cordones de 150 mm sobre la misma línea. Cada uno empieza cuando el anterior baja a 120 °C.

## Resultados térmicos

| Resultado, 6 pasadas | ANSYS | Nicolás | Diferencia |
|---|---|---|---|
| Temperatura máxima de la placa base | 207,3 °C | 208,4 °C | −0,5 % |
| Pico en la cara inferior del sustrato | 491 °C | 504 °C | −2,6 % |
| Mayor diferencia entre las caras de la placa base | 19,3 °C | 20,0 °C | −3,5 % |
| Borde de la placa base al final | 29,8 °C | 29,9 °C | −0,3 % |

| Espera hasta 120 °C | Pasada 1 | Pasada 2 | Pasada 3 | Pasada 4 | Pasada 5 |
|---|---|---|---|---|---|
| ANSYS | 51,4 s | 113,5 s | 181,1 s | 228,7 s | 257,8 s |
| Nicolás | 49,4 s | 112,2 s | 180,9 s | 229,0 s | 258,2 s |

<div align="center">

![Mapa de temperatura al terminar la sexta pasada](figuras/mapa-temperatura.png)

*Al terminar el sexto cordón. La mitad de arriba es de ANSYS y la de abajo, del modelo de Nicolás.*

</div>

### El punto del arco

En el metal fundido, ANSYS da entre 250 y 300 °C menos. Se probaron dos causas en la primera pasada:

| Temperatura máxima en la línea del cordón, entre los segundos 9 y 12 | Valor |
|---|---|
| ANSYS, paso de 0,5 s | 1785 °C |
| ANSYS, paso de 0,25 s | 1798 °C |
| Volúmenes finitos, malla fina de 1,25 mm, promediada en 2,5 mm | unos 1970 °C |
| Volúmenes finitos, malla de 2,5 mm | unos 2050 °C |

El paso de tiempo cambia poco. Lo que pesa es la malla: el arco concentra el calor en unos 4 mm y una celda de 2,5 mm no alcanza a representar el pico. La malla fina queda entre los dos modelos. Esas temperaturas tampoco son físicas, porque ninguno resuelve el movimiento del metal líquido, y el error casi desaparece fuera de esa zona.

## Resultados de la placa base

Para comparar solo la parte mecánica, los dos modelos usan las mismas temperaturas, las del cuaderno.

| Caso | Resultado | ANSYS | Nicolás |
|---|---|---|---|
| Peso de la placa y de una pieza de 107,6 kg | Hundimiento máximo | 0,0165 mm | 0,0165 mm |
| | Von Mises máximo | 1,94 MPa | 1,94 MPa |
| Lo mismo, con el borde exterior apoyado | Hundimiento máximo | 0,0048 mm | 0,0048 mm |
| Calor a los 370 s, el instante más exigente | Levantamiento máximo | 0,0276 mm | 0,0276 mm |
| | Von Mises máximo | 203,7 MPa | 203,7 MPa |
| Calor a los 370 s y peso de la pieza | Von Mises máximo | 204,2 MPa | 204,2 MPa |
| Calor a los 620 s | Von Mises máximo | 201,4 MPa | 201,4 MPa |
| Calor a los 1250 s | Von Mises máximo | 193,3 MPa | 193,3 MPa |

<div align="center">

![Deformación y esfuerzo a los 370 segundos](figuras/placa-base.png)

*Deformación vertical y esfuerzo de von Mises a los 370 s.*

</div>

## Conclusiones

- **El modelo de Nicolás queda verificado.** Dos métodos distintos dan casi la misma temperatura en las placas, y dos programas de elementos finitos dan el mismo esfuerzo.
- **El calor manda sobre el peso.** El peso de la pieza produce unos 2 MPa; el calor, unos 204 MPa. La fluencia del A36 es de 250 MPa.
- **El criterio de 120 °C controla la acumulación.** La espera crece de 50 a 258 s, pero el máximo de la placa base se estabiliza cerca de 207 °C.

Esto verifica los cálculos, no los valida: falta medir con termopares, como propone el cuaderno.

## Archivos

| Carpeta | Contenido |
|---|---|
| [`modelo-ansys`](modelo-ansys) | `placa.py` escribe el modelo térmico y `placa_base.py`, el de la placa base |
| [`resultados`](resultados) | Historia de temperatura, resumen por pasada y máximos de la placa base |
| [`figuras`](figuras) | Imágenes de esta página |

```
python placa.py 6 0.5 placa
MAPDL.exe -b -np 4 -j placa -i placa.inp -o placa.out
```

Se resolvió en ANSYS Student 2027 R1. El modelo térmico usa la mitad de las placas, por simetría, y tardó 90 minutos en un portátil. `placa_base.py` necesita las temperaturas de la placa base cada 10 s. Se guardan al final del cuaderno de Nicolás con `pickle.dump(SN['campos'], open('campos.pkl', 'wb'))`.

El cuaderno de Nicolás parte de un modelo 2D anterior de Samuel Esteban Bermudez Villarreal. La réplica en ANSYS se desarrolló con apoyo de Claude (Anthropic).
