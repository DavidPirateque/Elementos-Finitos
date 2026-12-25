# Iteraciones: placa normal

[Caso 25 - Stent](../../..) / [Reconstrucción independiente](../..) / [Iteraciones](..) / **Placa normal**

Placa de la Showcase, con E = 2,19 MPa y balón de 0,1 MPa.

**Estado: convergió.** El resultado que se compara con la Showcase es el de la corrida 6.

| N.º | Qué se cambió | Descarga | Tiempo | Desplazamiento máximo del vaso | Radio interno medio |
|---|---|---|---|---|---|
| 1 | Primera corrida de prueba | No llegó | – | – | – |
| 2 | Contacto en el eje del alambre y extremos del stent con restricción distribuida, como en la Showcase | 100 % | 43 min | 0,151 mm | 1,731 mm |
| 3 | Malla más densa hacia los extremos | 100 % | 25 min | 0,150 mm | – |
| 4 | Stent de Nitinol | 100 % | 39 min | 0,129 mm | 1,709 mm |
| 5 | Malla gruesa, 11.888 nodos | 100 % | 12 min | 0,159 mm | 1,741 mm |
| 6 | Malla fina, 64.984 nodos | 100 % | 78 min | 0,147 mm | 1,726 mm |
| 7 | Contacto de Lagrange aumentado en lugar de Lagrange normal | 100 % | 23 min | 0,151 mm | 1,731 mm |
| 8 | Acero elastoplástico | 100 % | 64 min | 0,141 mm | 1,722 mm |
| 9 | Lo mismo de la 8 en un [cuarto de tubo](../../Modelo%20en%20APDL) | 100 % | 3 min | 0,140 mm | 1,721 mm |

Corridas 1 a 8 del 22 de diciembre de 2026; corrida 9 del 23. Las corridas 2, 3, 4, 7 y 8 usan la malla media, de 26.398 nodos.

<div align="center">

![Avance de la descarga](avance.png)

*De las corridas 1 a 5 no se conservó el historial completo. La corrida 9 no está en la gráfica.*

</div>

## Qué se aprendió

- **Contacto y apoyos (corrida 2).** Con el mismo contacto y los mismos apoyos de la Showcase, la solución llegó al final.
- **Malla (corridas 5, 2 y 6).** Al refinar, el desplazamiento pasa de 0,159 a 0,151 y a 0,147 mm: se estabiliza.
- **Tipo de contacto (corrida 7).** El desplazamiento y el radio cambian menos de 0,1 %. Se siguió usando porque suele converger mejor.
- **Plasticidad (corrida 8).** Necesitó más del doble de iteraciones en la descarga, más de la mitad en el último 10 %.
- **Cuarto de tubo (corrida 9).** Da casi lo mismo que el tubo completo en 3 minutos. Sirvió para probar rápido los ajustes de la [placa densa](../Placa%20densa).
