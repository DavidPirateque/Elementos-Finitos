# Iteraciones: placa densa

[Stent](../..) / [Iteraciones](..) / **Placa densa**

Placa calcificada, con E = 12 MPa y balón de 0,35 MPa.

**Estado: convergió en el intento 7**, con un cuarto de tubo y cálculo dinámico. Falta repetirlo con el tubo completo.

| N.º | Modelo | Acero | Qué se cambió | Descarga | Iteraciones | Tiempo | Cómo terminó |
|---|---|---|---|---|---|---|---|
| 1 | Completo | Elástico | El mismo modelo de la placa normal | 88 % | 290 | 55 min | Dejó de converger |
| 2 | Completo | Elástico | Contacto de Lagrange aumentado | 86 % | 322 | 47 min | Dejó de converger |
| 3 | Completo | Elastoplástico | Acero que cede | 59 % | 776 | 99 min | Se detuvo a mano: casi no avanzaba |
| 4 | Completo | Elastoplástico | Contacto más suave, pasos más pequeños y tolerancia de 2 % | 61 % | 196 | 33 min | Se detuvo a mano: se estaba frenando |
| 5 | Cuarto | Elastoplástico | Lo mismo del 4 en un cuarto de tubo | 59 % | 109 | 4 min | Se detuvo a mano: misma zona difícil |
| 6 | Cuarto | Elastoplástico | Método semi-implícito de ANSYS | 55 % | 99 | 5 min | Se detuvo a mano: seguía en la fase implícita |
| **7** | **Cuarto** | **Elastoplástico** | **Cálculo dinámico en la descarga, tolerancia de 1 %** | **100 %** | **589** | **21 min** | **Convergió** |

*Iteraciones del paso 4. Intentos 1 a 3 del 22 de diciembre de 2026 y su madrugada; intentos 4 a 7 del 23 de diciembre.*

![Avance de la descarga](avance.png)

## Resultado

| Con el stent puesto | Placa normal | Placa densa |
|---|---|---|
| Radio interno medio, sin stent | 1,635 mm | 1,607 mm |
| Radio interno medio, con stent | 1,720 mm | 1,624 mm |
| Caudal frente al vaso sin stent | +22 % | +4 % |
| Esfuerzo máximo en el alambre | 228 MPa | 256 MPa |
| Deformación plástica máxima del alambre | 2,2 % | 7,0 % |
| Desplazamiento máximo del stent | 0,074 mm | 0,219 mm |

*Las dos columnas son del cuarto de tubo, con acero elastoplástico.*

![Radio interno con las dos placas](../../figuras/radio-placa-densa.png)

La placa densa aplasta el stent: el vaso queda casi igual que si no lo tuviera. Coincide con la estimación del [fundamento teórico](../../documentos/Teoria.pdf), que daba unos 1,62 mm antes de tener este resultado.

## Qué se aprendió

- **No era la malla ni el computador.** El cuarto de tubo se frenó en el mismo punto que el tubo completo, entre 59 y 61 % de la descarga.
- **Era la física.** Cuando el alambre cede, casi no gana resistencia y se aplasta a saltos. Un cálculo estático necesita que cada paso esté cerca del anterior, y en un salto no lo está.
- **Los ajustes numéricos ayudaron con el tiempo, no con el salto.** Con un contacto más suave y otra tolerancia (intento 4), la corrida llegó al mismo punto unas 4 veces más rápido, pero se frenó igual.
- **La inercia lo resolvió.** Con el cálculo dinámico, el salto tiene una trayectoria que se puede seguir. La energía cinética es muy pequeña frente a la de deformación (0,009 % al final), así que el resultado se puede leer como estático.

El modelo y la comprobación del cuarto de tubo están en [`modelo-apdl`](../../modelo-apdl). El script del intento 4 es [`11_placa_densa.py`](../../modelo-ansys/11_placa_densa.py). Los valores de los intentos 1 a 6 son parciales y no se usan como resultado.
