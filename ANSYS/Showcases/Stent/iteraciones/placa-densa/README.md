# Iteraciones: placa densa

[Stent](../..) / [Iteraciones](..) / **Placa densa**

Placa calcificada, con E = 12 MPa y balón de 0,35 MPa. Malla media, de 26.398 nodos.

**Estado: todavía no converge.** El intento 4 está en curso.

| N.º | Acero | Contacto | Subpasos máximos | Tolerancia | Descarga | Iteraciones | Tiempo | Cómo terminó |
|---|---|---|---|---|---|---|---|---|
| 1 | Elástico | Lagrange normal | 3.000 | 0,5 % | 88 % | 290 | 55 min | Dejó de converger |
| 2 | Elástico | Lagrange aumentado | 3.000 | 0,5 % | 86 % | 322 | 47 min | Dejó de converger |
| 3 | Elastoplástico | Lagrange aumentado | 3.000 | 0,5 % | 59 % | 776 | 99 min | Se detuvo a mano: casi no avanzaba |
| 4 | Elastoplástico | Lagrange aumentado, más suave | 30.000 | 2 % | En curso | – | – | – |

*Iteraciones del paso 4. Intentos 1 y 2 del 22 de diciembre de 2026, intento 3 de esa noche e intento 4 del 23 de diciembre.*

![Avance de la descarga](avance.png)

## Qué se cambió y por qué

**Intento 1. Mismo modelo de la placa normal.** Solo cambian la placa y la presión del balón. Falló porque los puntos de contacto entre el alambre y la placa se abrían y se cerraban sin estabilizarse.

**Intento 2. Otra formulación de contacto.** El contacto de Lagrange aumentado permite una penetración pequeña y suele converger mejor. Llegó casi al mismo punto, así que ese no era el único problema. El alambre ya iba en unos 1.790 MPa, un esfuerzo que el acero 316L no resiste.

**Intento 3. Acero elastoplástico.** El alambre cede a partir de 207 MPa, como el acero real. Desde el 53 % de la descarga el contacto volvió a oscilar y el paso bajó hasta el mínimo permitido. A ese ritmo faltaban más de 15 horas.

**Intento 4. Ajustes numéricos.** La geometría, los materiales y las cargas no cambian.

- **Contacto más suave.** ANSYS calcula la rigidez del contacto con el módulo de la placa, y la placa densa es 5,5 veces más rígida. Se multiplicó por 0,1825 (2,19/12) para dejarla en el valor de la placa normal, que sí convergió.
- **Pasos más pequeños.** Hasta 30.000 subpasos en lugar de 3.000, con un máximo de 40 iteraciones en cada uno.
- **Tolerancia de fuerza y momento.** Pasó de 0,5 % a 2 %. Es menos estricta y se tendrá en cuenta al presentar el resultado.

El script es [`11_placa_densa.py`](../../modelo-ansys/11_placa_densa.py).

Los valores de los intentos 1, 2 y 3 son parciales y no se usan como resultado.
