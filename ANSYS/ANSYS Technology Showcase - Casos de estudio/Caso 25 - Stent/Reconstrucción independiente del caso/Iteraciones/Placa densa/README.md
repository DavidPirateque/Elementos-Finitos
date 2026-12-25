# Iteraciones: placa densa

[Caso 25 - Stent](../../..) / [Reconstrucción independiente](../..) / [Iteraciones](..) / **Placa densa**

Placa calcificada, con E = 12 MPa y balón de 0,35 MPa.

**Estado: resuelta dentro de Mechanical (intento 9).** Los intentos 1 a 4 se corrieron en Mechanical y no convergieron. Los intentos 5 a 8 se corrieron por fuera, directamente en el motor de cálculo (APDL). Ahí el intento 7 encontró el método con un cuarto de tubo y el 8 lo repitió con el tubo completo. El intento 9 lo llevó a Mechanical, con el tubo completo y la malla media.

| N.º | Modelo | Acero | Qué se cambió | Descarga | Iteraciones | Tiempo | Cómo terminó |
|---|---|---|---|---|---|---|---|
| 1 | Completo | Elástico | El mismo modelo de la placa normal | 88 % | 290 | 55 min | Dejó de converger |
| 2 | Completo | Elástico | Contacto de Lagrange aumentado | 86 % | 322 | 47 min | Dejó de converger |
| 3 | Completo | Elastoplástico | Acero que cede | 59 % | 776 | 99 min | Se detuvo a mano: casi no avanzaba |
| 4 | Completo | Elastoplástico | Contacto más suave, pasos más pequeños y tolerancia de 2 % | 61 % | 196 | 33 min | Se detuvo a mano: se estaba frenando |
| 5 | Cuarto | Elastoplástico | Lo mismo del 4 en un cuarto de tubo | 59 % | 109 | 4 min | Se detuvo a mano: misma zona difícil |
| 6 | Cuarto | Elastoplástico | Método semi-implícito de ANSYS | 55 % | 99 | 5 min | Se detuvo a mano: seguía en la fase implícita |
| 7 | Cuarto | Elastoplástico | Cálculo dinámico en la descarga, tolerancia de 1 % | 100 % | 589 | 21 min | Convergió |
| 8 | Completo | Elastoplástico | Lo mismo del 7 con el tubo completo | 100 % | 575 | 70 min | Convergió |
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

![Von Mises con el stent puesto](mechanical-resuelto.jpg)

</div>

| Con el stent puesto | Intento 9, Mechanical | Intento 8, APDL | Diferencia |
|---|---|---|---|
| Desplazamiento máximo del vaso | 0,042 mm | 0,038 mm | +10 % |
| Desplazamiento máximo del stent | 0,232 mm | 0,215 mm | +8 % |
| Esfuerzo máximo en el alambre | 258 MPa | 256 MPa | +0,8 % |
| Deformación plástica máxima | 7,4 % | 7,0 % | +5 % |

El esfuerzo del alambre coincide. Los desplazamientos máximos cambian más; las dos corridas usan mallas distintas.

## Resultado del intento 8

| Con el stent puesto | Placa normal | Placa densa |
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

La placa densa aplasta el stent: el vaso queda casi igual que si no lo tuviera. Coincide con la estimación del [fundamento teórico](../../Documentos/Fundamento%20te%C3%B3rico.pdf), que daba unos 1,62 mm antes de tener este resultado.

### Tubo completo frente al cuarto

| Resultado con la placa densa | Tubo completo | Cuarto de tubo |
|---|---|---|
| Radio interno medio | 1,624 mm | 1,624 mm |
| Desplazamiento máximo del vaso | 0,038 mm | 0,038 mm |
| Desplazamiento máximo del stent | 0,215 mm | 0,219 mm |
| Esfuerzo máximo en el alambre | 256 MPa | 256 MPa |
| Deformación plástica máxima | 7,0 % | 7,0 % |

## Qué se aprendió

- **No era la malla ni el computador.** El cuarto de tubo se frenó en el mismo punto que el tubo completo, entre 59 y 61 % de la descarga.
- **Era la física.** Cuando el alambre cede, casi no gana resistencia y se aplasta a saltos. Un cálculo estático necesita que cada paso esté cerca del anterior, y en un salto no lo está.
- **Los ajustes numéricos ayudaron con el tiempo, no con el salto.** Con un contacto más suave y otra tolerancia (intento 4), la corrida llegó al mismo punto unas 4 veces más rápido, pero se frenó igual.
- **La inercia lo resolvió.** Con el cálculo dinámico, el salto tiene una trayectoria que se puede seguir. La energía cinética es muy pequeña frente a la de deformación (0,009 % al final), así que el resultado se puede leer como estático.

El modelo y la comprobación del cuarto de tubo están en [Modelo en APDL](../../Modelo%20en%20APDL). El script del intento 4 es [`11_placa_densa.py`](../../Modelo%20en%20ANSYS/11_placa_densa.py). Los valores de los intentos 1 a 6 son parciales y no se usan como resultado.
