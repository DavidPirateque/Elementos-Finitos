# Iteraciones: placa densa

[Caso 25 - Stent](../../..) / [Reconstrucción independiente](../..) / [Iteraciones](..) / **Placa densa**

Placa calcificada, con E = 12 MPa y balón de 0,35 MPa.

**Estado: resuelta dentro de Mechanical (intento 9).** Los intentos 1 a 4 se corrieron en Mechanical y no convergieron. Los intentos 5 a 8 se corrieron en Mechanical APDL. El intento 7 definió el método con un cuarto de tubo y el 8 lo repitió con el tubo completo. El intento 9 lo llevó a Mechanical, con el tubo completo y la malla media.

| N.º | Modelo | Acero | Modificación | Descarga | Iteraciones | Tiempo | Resultado |
|---|---|---|---|---|---|---|---|
| 1 | Completo | Elástico | El mismo modelo de la placa normal | 88 % | 290 | 55 min | No convergió |
| 2 | Completo | Elástico | Contacto de Lagrange aumentado | 86 % | 322 | 47 min | No convergió |
| 3 | Completo | Elastoplástico | Acero elastoplástico | 59 % | 776 | 99 min | Interrumpida: avance despreciable |
| 4 | Completo | Elastoplástico | Contacto de menor rigidez, pasos más pequeños y tolerancia de 2 % | 61 % | 196 | 33 min | Interrumpida: avance decreciente |
| 5 | Cuarto | Elastoplástico | Igual al 4, en un cuarto de tubo | 59 % | 109 | 4 min | Interrumpida: misma inestabilidad |
| 6 | Cuarto | Elastoplástico | Método semi-implícito de ANSYS | 55 % | 99 | 5 min | Interrumpida: no pasó de la fase implícita |
| 7 | Cuarto | Elastoplástico | Cálculo dinámico en la descarga, tolerancia de 1 % | 100 % | 589 | 21 min | Convergió |
| 8 | Completo | Elastoplástico | Igual al 7, con el tubo completo | 100 % | 575 | 70 min | Convergió |
| **9** | **Completo** | **Elastoplástico** | **El método del 8, dentro de Mechanical** | **100 %** | **1161** | **160 min** | **Convergió** |

*Iteraciones del paso 4. Intentos 1 a 3 del 22 de diciembre de 2026 y su madrugada; intentos 4 a 8 del 23 de diciembre; intento 9 del 24 de diciembre.*

<div align="center">

![Avance de la descarga](avance.png)

</div>

## En Mechanical

<div align="center">

![Árbol del modelo resuelto en Mechanical](mechanical-arbol.png)

</div>

<div align="center">

![Von Mises con el stent implantado](mechanical-resuelto.jpg)

</div>

| Con el stent implantado | Intento 9, Mechanical | Intento 8, APDL | Diferencia |
|---|---|---|---|
| Desplazamiento máximo del vaso | 0,042 mm | 0,038 mm | +10 % |
| Desplazamiento máximo del stent | 0,232 mm | 0,215 mm | +8 % |
| Esfuerzo máximo en el alambre | 258 MPa | 256 MPa | +0,8 % |
| Deformación plástica máxima | 7,4 % | 7,0 % | +5 % |

El esfuerzo del alambre coincide. Los desplazamientos máximos cambian más; las dos corridas usan mallas distintas.

## Resultado del intento 8

| Con el stent implantado | Placa normal | Placa densa |
|---|---|---|
| Radio interno medio, sin stent | 1,635 mm | 1,607 mm |
| Radio interno medio, con stent | 1,722 mm | 1,624 mm |
| Caudal frente al vaso sin stent | +23 % | +4 % |
| Esfuerzo máximo en el alambre | 230 MPa | 256 MPa |
| Deformación plástica máxima del alambre | 2,5 % | 7,0 % |
| Desplazamiento máximo del stent | 0,076 mm | 0,215 mm |

*Tubo completo, con acero elastoplástico.*

<div align="center">

![Radio interno con las dos placas](../../Figuras/radio-placa-densa.png)

</div>

La placa densa comprime el stent: el radio final es cercano al del vaso sin stent. Coincide con la estimación del [fundamento teórico](../../Documentos/Fundamento%20te%C3%B3rico.pdf), que daba unos 1,62 mm antes de tener este resultado.

### Tubo completo frente al cuarto

| Resultado con la placa densa | Tubo completo | Cuarto de tubo |
|---|---|---|
| Radio interno medio | 1,624 mm | 1,624 mm |
| Desplazamiento máximo del vaso | 0,038 mm | 0,038 mm |
| Desplazamiento máximo del stent | 0,215 mm | 0,219 mm |
| Esfuerzo máximo en el alambre | 256 MPa | 256 MPa |
| Deformación plástica máxima | 7,0 % | 7,0 % |

## Conclusiones

- **La dificultad no proviene de la malla.** El cuarto de tubo dejó de avanzar en el mismo punto que el tubo completo, entre 59 y 61 % de la descarga.
- **Es una inestabilidad física.** Después de la fluencia, el alambre conserva poca rigidez y la descarga presenta inestabilidades locales, que un análisis estático no logra seguir.
- **Los ajustes numéricos reducen el tiempo, pero no resuelven la inestabilidad.** Con menor rigidez de contacto y otra tolerancia (intento 4), la corrida alcanzó el mismo punto unas 4 veces más rápido.
- **Los efectos de inercia permiten completar la descarga.** La energía cinética es despreciable frente a la de deformación (0,009 % al final), de modo que la solución es cuasiestática.

El modelo y la comprobación del cuarto de tubo están en [Modelo en APDL](../../Modelo%20en%20APDL). El script del intento 4 es [`11_placa_densa.py`](../../Modelo%20en%20ANSYS/11_placa_densa.py). Los valores de los intentos 1 a 6 son parciales y no se usan como resultado.
