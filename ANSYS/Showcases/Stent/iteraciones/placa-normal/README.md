# Iteraciones: placa normal

[Stent](../..) / [Iteraciones](..) / **Placa normal**

Placa del Showcase, con E = 2,19 MPa y balón de 0,1 MPa.

**Estado: convergió.** El resultado que se compara con el Showcase es el de la corrida 6.

| N.º | Qué se cambió | Descarga | Tiempo | Desplazamiento máximo del vaso | Radio interno medio |
|---|---|---|---|---|---|
| 1 | Primera corrida de prueba | No llegó | – | – | – |
| 2 | Contacto en el eje del alambre y extremos del stent con restricción distribuida, como en el Showcase | 100 % | 43 min | 0,151 mm | 1,731 mm |
| 3 | Malla más densa hacia los extremos | 100 % | 25 min | 0,150 mm | – |
| 4 | Stent de Nitinol | 100 % | 39 min | 0,129 mm | 1,709 mm |
| 5 | Malla gruesa, 11.888 nodos | 100 % | 12 min | 0,159 mm | 1,741 mm |
| 6 | Malla fina, 64.984 nodos | 100 % | 78 min | 0,147 mm | 1,726 mm |
| 7 | Contacto de Lagrange aumentado en lugar de Lagrange normal | 100 % | 23 min | 0,151 mm | 1,731 mm |
| 8 | Acero elastoplástico | 100 % | 64 min | 0,141 mm | 1,722 mm |

Corridas del 22 de diciembre de 2026. Las corridas 2, 3, 4, 7 y 8 usan la malla media, de 26.398 nodos.

![Avance de la descarga](avance.png)

*De las corridas 1 a 5 no se conservó el historial completo.*

## Qué se aprendió

- **Contacto y apoyos (corrida 2).** Con el mismo contacto y los mismos apoyos del Showcase, la solución llegó al final.
- **Malla (corridas 5, 2 y 6).** Al refinar, el desplazamiento pasa de 0,159 a 0,151 y a 0,147 mm: se estabiliza.
- **Tipo de contacto (corrida 7).** El desplazamiento y el radio cambian menos de 0,1 %. Se siguió usando porque suele converger mejor.
- **Plasticidad (corrida 8).** Necesitó más del doble de iteraciones en la descarga, más de la mitad en el último 10 %.
