# Análisis térmico y estructural de la mesa de una máquina WAAM durante la deposición de cordones

*Modelo transitorio en ANSYS Mechanical con fuente de calor móvil, verificado contra un modelo independiente en Python y extendido a las dos mesas de la máquina, al metal de aporte y al gas de protección.*

[Elementos Finitos](../..) / [ANSYS](..) / **Placa WAAM**

| | |
|---|---|
| **Autores** | David Santiago Pirateque Suárez<br>Jorge Nicolás Garzón Acevedo<br>David Steven Pinzón Hernández<br>David Santiago Pérez Martínez<br>Samuel Esteban Bermúdez Villarreal |
| **Tipo de análisis** | Térmico transitorio no lineal, con fuente de calor móvil y activación de elementos. Estructural estático: la mesa se carga con las temperaturas calculadas en el análisis térmico |
| **Herramientas** | ANSYS Student 2027 R1 (Workbench, SpaceClaim y Mechanical) y Python |
| **Versión en PDF** | [Informe técnico](Documentos/Informe%20t%C3%A9cnico.pdf) |

<div align="center">

<img alt="Temperatura en el sustrato y en el metal depositado durante el quinto cordón" src="Figuras/portada.png" width="720">

*Temperatura en el sustrato y en el metal depositado durante el quinto cordón, con 20 V y 128 A (ANSYS Mechanical).*

</div>

## Resumen

Se construyó en ANSYS Mechanical un modelo térmico transitorio de la deposición de seis cordones por arco sobre un sustrato de acero apoyado en la mesa de una máquina WAAM, y un modelo estructural de la mesa bajo esa carga térmica. Con una sola mesa, el modelo reproduce el de referencia en Python con diferencias de 0,5 % en la temperatura máxima de la mesa y de 1 a 3 % en esfuerzos y deflexiones. Con las dos mesas de la máquina y el sustrato sobre la junta, la temperatura máxima de la mesa no cambia (207,9 °C), pero la dilatación en el plano cierra hasta 0,80 mm de la holgura de 1 mm entre mesas. El modelo se extendió después al metal de aporte, con activación progresiva de los elementos del cordón detrás del arco, y se resolvió para tres condiciones de soldadura con alambre ER70S-6 de 0,8 mm y avance de 130 mm/min: 13 V y 40 A, 18 V y 60 A, y 20 V y 128 A. Entre el caso de menor y el de mayor potencia, la temperatura máxima de las mesas pasa de 87,9 a 180,5 °C y el tiempo total de enfriamiento entre pasadas hasta la temperatura de interpase de 120 °C pasa de 48 a 774 s, de modo que la duración de la secuencia queda determinada por el enfriamiento entre cordones y no por el tiempo de arco. Con las ranuras de sujeción incluidas en las mesas, las temperaturas máximas cambian menos de 1,5 °C, pero el enfriamiento es más lento y la suma de los tiempos de espera entre pasadas aumenta entre 0,4 % y 6,9 %, según la potencia del arco. Al aumentar la velocidad de avance de 130 a 180 mm/min con 18 V y 60 A, los tiempos de espera se reducen 37 %, pero el volumen depositado por unidad de tiempo prácticamente no cambia.

## Abstract

A transient thermal model of the arc deposition of six beads on a steel substrate resting on the table of a WAAM machine was built in ANSYS Mechanical, together with a structural model of the table under that thermal load. With a single table, the model reproduces an independent Python reference model within 0.5 % in the maximum table temperature and within 1 to 3 % in stresses and deflections. With the two tables of the machine and the substrate placed over the joint, the maximum table temperature is unchanged (207.9 °C), but in-plane thermal expansion closes up to 0.80 mm of the 1 mm gap between tables. The model was then extended to include the filler metal, with progressive activation of the bead elements behind the arc, and solved for three welding conditions with 0.8 mm ER70S-6 wire and a travel speed of 130 mm/min: 13 V and 40 A, 18 V and 60 A, and 20 V and 128 A. From the lowest to the highest arc power, the maximum table temperature rises from 87.9 to 180.5 °C and the total waiting time to reach the 120 °C interpass temperature rises from 48 to 774 s, so the duration of the sequence is governed by cooling between beads rather than by arc time. With the clamping slots included in the tables, maximum temperatures change by less than 1.5 °C, but cooling is slower and the total waiting time between passes increases by 0.4 % to 6.9 %, depending on arc power. Raising the travel speed from 130 to 180 mm/min at 18 V and 60 A shortens the waiting times by 37 %, but the volume deposited per unit time is practically unchanged.

## Contenido

1. [Introducción](#1-introducción)
2. [Formulación matemática](#2-formulación-matemática)
3. [Modelo en ANSYS](#3-modelo-en-ansys)
4. [Parte 1. Una mesa: verificación contra el modelo de referencia](#4-parte-1-una-mesa-verificación-contra-el-modelo-de-referencia)
5. [Parte 2. Dos mesas con el sustrato sobre la junta](#5-parte-2-dos-mesas-con-el-sustrato-sobre-la-junta)
6. [Partes 3 y 4. Cordones con metal de aporte](#6-partes-3-y-4-cordones-con-metal-de-aporte)
7. [Parte 5. Mesas con ranuras de sujeción](#7-parte-5-mesas-con-ranuras-de-sujeción)
8. [Parte 7. Variables del proceso](#8-parte-7-variables-del-proceso)
9. [Limitaciones](#9-limitaciones)
10. [Referencias](#referencias)

El trabajo continúa: la parte 6 (esfuerzos durante el proceso y esfuerzos residuales, con los sujetadores) y nuevas simulaciones de las variables del proceso están en desarrollo, y sus resultados se incorporarán a este informe.

## 1. Introducción

### 1.1 Descripción del problema

En la manufactura aditiva por arco y alambre (WAAM, *Wire Arc Additive Manufacturing*), una fuente de soldadura GMAW deposita cordones de acero, capa sobre capa, sobre una placa de sustrato. El sustrato descansa sobre la mesa de la máquina, una placa de acero A36 de 9,525 mm de espesor apoyada en niveladores. Parte del calor del arco pasa del sustrato a la mesa, que experimenta un calentamiento localizado, se dilata y se deforma. Interesan cuatro respuestas: la temperatura que alcanza la mesa, el tiempo de espera entre pasadas necesario para respetar la temperatura de interpase, los esfuerzos y la deflexión de la mesa, y el cierre de la holgura entre las dos mesas de la máquina.

El punto de partida es el cuaderno `WAAM_Analisis_Termico_Placas_V2`, de Jorge Nicolás Garzón Acevedo [1]: un modelo propio en Python con volúmenes finitos para la temperatura y elementos finitos de cáscara para la mesa. El cuaderno dejó pendiente su contraste con un programa comercial.

### 1.2 Objetivo y alcance

El objetivo es verificar ese modelo con ANSYS Mechanical y extenderlo hacia la condición real de la máquina. El trabajo se organiza en siete partes, cada una construida sobre la anterior:

1. **Una mesa.** Réplica del caso de referencia y comparación de temperaturas, tiempos de espera entre pasadas, esfuerzos y deflexiones.
2. **Dos mesas.** El sustrato se ubica sobre la junta entre las dos mesas, con las medidas y los apoyos del diseño de la máquina.
3. **Metal de aporte, parámetros de referencia.** Los cordones se depositan capa por capa mediante activación de elementos (20 V, 128 A, alambre ER70S-6 de 0,8 mm).
4. **Metal de aporte, rango de operación.** Los mismos cordones con 13 V y 40 A, y con 18 V y 60 A.
5. **Ranuras.** Se incluyen las ranuras de sujeción de la mesa.
6. **Esfuerzos residuales.** Análisis termomecánico elastoplástico del sustrato y de los cordones, con los sujetadores.
7. **Variables del proceso.** Efecto de la tensión, la corriente y la velocidad de avance.

Todos los modelos se construyeron por el flujo estándar de Workbench (Engineering Data, SpaceClaim y Mechanical), con la geometría completa y mediante rutinas de automatización que permiten repetir cada simulación.

### 1.3 Términos usados en el informe

- **Sustrato.** Placa de acero sobre la que se deposita el material.
- **Mesa.** Placa de la máquina sobre la que se apoya el sustrato; también se nombra como placa base. La máquina tiene dos mesas, separadas por una holgura de 1 mm que aquí se llama junta.
- **Arco.** Descarga eléctrica entre el alambre y la pieza, que produce el calor necesario para fundir el metal.
- **Metal de aporte.** Alambre que el arco funde y que forma el cordón.
- **Gas de protección.** Mezcla de argón y CO₂ que sale por la boquilla de la pistola y aísla del aire el metal fundido.
- **Cordón y capa.** Un cordón es la línea de metal que deja el arco al avanzar. En este trabajo los seis cordones se depositan uno sobre otro, de modo que cada cordón es una capa de una pared.
- **Pasada.** Recorrido del arco que deposita un cordón. En cada pasada el arco permanece encendido 69,2 s.
- **Temperatura de interpase.** Temperatura hasta la que debe enfriarse el último cordón antes de depositar el siguiente; aquí, 120 °C.
- **Tiempo de espera entre pasadas.** Tiempo que transcurre con el arco apagado desde que termina una pasada hasta que el cordón se enfría a la temperatura de interpase y puede empezar la siguiente.
- **Aporte térmico.** Energía que el arco entrega por cada milímetro de cordón: potencia neta dividida entre la velocidad de avance (J/mm).
- **Solidus y liquidus.** Temperaturas a las que el acero empieza a fundirse (1450 °C) y a la que queda completamente líquido (1520 °C).
- **Dilución.** Parte del metal fundido que proviene del sustrato y no del alambre, en porcentaje.
- **Deflexión.** Desplazamiento vertical de la mesa respecto a su posición inicial.
- **Esfuerzo de von Mises.** Valor único que resume los esfuerzos en un punto y se compara con el límite de fluencia del material para saber si este se deforma de manera permanente.
- **Límite de fluencia.** Esfuerzo a partir del cual el acero se deforma de manera permanente; 250 MPa en el acero A36 de la mesa.
- **Coeficiente de película.** Calor que pierde una superficie hacia el aire por unidad de área y por cada grado de diferencia de temperatura (W/m² °C).

## 2. Formulación matemática

### 2.1 Conducción transitoria

La temperatura $T(\mathbf{x},t)$ satisface el balance de energía

$$\rho\,\frac{\partial H}{\partial t} = \nabla\cdot\left(k(T)\,\nabla T\right) + q(\mathbf{x},t),$$

donde $H(T)$ es la entalpía específica, que incluye el calor latente de fusión, $k(T)$ la conductividad y $q$ la potencia volumétrica del arco. La integración temporal es implícita (Euler hacia atrás) con iteración de Newton-Raphson completa en cada paso.

### 2.2 Fuente de calor

El arco se representa con el doble elipsoide de Goldak [2], que se desplaza a la velocidad de avance $v$:

$$q(\xi,y,z)=\frac{6\sqrt{3}\,f\,Q}{a\,b\,c\,\pi\sqrt{\pi}}\exp\left(-\frac{3\xi^{2}}{a^{2}}-\frac{3y^{2}}{b^{2}}-\frac{3z^{2}}{c^{2}}\right),\qquad Q=\eta\,U\,I,$$

con $\xi$ la distancia al centro del arco en la dirección de avance. Delante del arco se usan $a_f$ = 4 mm y $f_f$ = 0,6; detrás, $a_r$ = 8 mm y $f_r$ = 1,4. El semiancho es $b$ = 4 mm y la profundidad $c$ = 5 mm. La eficiencia del arco es $\eta$ = 0,8. En el modelo discreto, la potencia se reparte entre los elementos ponderando con su volumen y se normaliza, de modo que la potencia aplicada es exactamente $Q$ en todos los pasos.

### 2.3 Pérdidas y contacto térmico

Las caras libres pierden calor por convección natural y radiación. Ambas se agrupan en un coeficiente de película equivalente, evaluado a la temperatura de la superficie:

$$h_{eq}(T)=h_c+\varepsilon\,\sigma\,\left(T^{2}+T_\infty^{2}\right)\left(T+T_\infty\right).$$

Entre el sustrato y la mesa se impone una conductancia de contacto de 1000 W/m² °C. En la junta entre las dos mesas, de 1 mm, la conductancia es de 30 W/m² °C.

### 2.4 Respuesta estructural

La mesa se analiza en régimen elástico lineal con deformación térmica $\boldsymbol{\varepsilon}^{th}=\alpha\,(T-T_{ref})\,\mathbf{I}$. Los apoyos solo trabajan a compresión: la mesa puede separarse de ellos, lo que vuelve no lineal el problema aunque el material sea lineal.

### 2.5 Hipótesis y simplificaciones

- En las partes 1 y 2 no se agrega metal: el calor del arco entra directamente al sustrato, igual que en el modelo de referencia.
- El contacto entre sustrato y mesa se mantiene cerrado, con conductancia uniforme.
- La mesa permanece en régimen elástico; la validez de esta hipótesis se comprueba con el esfuerzo máximo.
- No se modela el flujo del metal líquido. Su efecto sobre la conducción se aproxima duplicando la conductividad por encima de la temperatura de fusión.

## 3. Modelo en ANSYS

### 3.1 Geometría

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-geometria-oscuro.png">
  <img alt="Geometría de los modelos de las partes 1 y 2" src="Figuras/tabla-geometria.png">
</picture>

</div>

### 3.2 Material

Acero al carbono con propiedades dependientes de la temperatura según EN 1993-1-2 [3]: densidad de 7850 kg/m³, conductividad $k(T)$ y entalpía $H(T)$ con el calor latente de fusión. Para el análisis estructural: módulo de elasticidad de 200 GPa, coeficiente de Poisson de 0,29 y coeficiente de dilatación de 1,17 × 10⁻⁵ °C⁻¹ con referencia a 25 °C. El material se define una sola vez en Engineering Data y lo comparten todos los sistemas.

### 3.3 Malla y elementos

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-malla-oscuro.png">
  <img alt="Malla y tipos de elemento de los modelos de dos mesas" src="Figuras/tabla-malla.png">
</picture>

</div>

El sustrato lleva una malla estructurada de 100 × 60 × 8 elementos, de 2,5 mm en planta. Esa regularidad permite ubicar por índices los elementos que reciben el calor en cada paso. Los modelos respetan el límite de la licencia de estudiante.

### 3.4 Cargas y secuencia

- **Arco:** 20 V y 128 A, es decir, 2048 W netos, con avance de 130 mm/min.
- **Paso de tiempo:** 0,5 s con el arco encendido; adaptativo durante el enfriamiento.
- **Interpase:** cada pasada inicia cuando la temperatura de la línea del cordón desciende a 120 °C. El tiempo de espera entre pasadas no se impone: resulta del cálculo.
- **Enfriamiento final:** 1800 s después de la sexta pasada.
- **Estructural:** peso propio, peso de la pieza y campo de temperatura importado del análisis térmico en cuatro instantes (370 s, 370 s con la pieza, 620 s y fin de la sexta pasada).

La fuente móvil, el control de interpase y la activación de elementos se programaron en APDL, dentro de un objeto *Commands* del análisis térmico. Los archivos de comandos están en la carpeta [Modelo](Modelo): [arco e interpase](Modelo/arco-e-interpase.inp), [arco con metal de aporte](Modelo/arco-con-metal-de-aporte.inp) y [arco con metal de aporte y gas de protección](Modelo/arco-con-metal-de-aporte-y-gas.inp).

### 3.5 Flujo de trabajo en Workbench

El proyecto de Workbench tiene un sistema de análisis por cada caso: todos comparten el material definido en Engineering Data, cada uno tiene su geometría en SpaceClaim y su modelo en Mechanical, y los sistemas estructurales reciben las temperaturas del sistema térmico correspondiente.

## 4. Parte 1. Una mesa: verificación contra el modelo de referencia

### 4.1 Resultados térmicos

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-01-oscuro.png">
  <img alt="Tabla 1. Temperaturas máximas al terminar la sexta pasada" src="Figuras/tabla-01.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-02-oscuro.png">
  <img alt="Tabla 2. Tiempo de espera entre pasadas: tiempo que tarda el último cordón en enfriarse hasta la temperatura de interpase (120 °C)" src="Figuras/tabla-02.png">
</picture>

</div>

La temperatura de la mesa coincide dentro de 0,6 % en todos los puntos de control, y los tiempos de espera entre pasadas dentro de 1,2 % a partir de la segunda pasada. La mayor diferencia está en el máximo de la línea del cordón (1872 °C frente a 2185 °C), que depende de la discretización de la fuente y del tratamiento del metal líquido: el modelo de referencia duplica la conductividad de forma abrupta a 1500 °C y el de ANSYS reparte ese cambio entre 1400 y 1600 °C para que el esquema implícito converja. Esa diferencia local no se propaga a la mesa.

### 4.2 Resultados estructurales

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-03-oscuro.png">
  <img alt="Tabla 3. Mesa bajo el peso de la pieza" src="Figuras/tabla-03.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-04-oscuro.png">
  <img alt="Tabla 4. Mesa bajo el calor de la soldadura: esfuerzo de von Mises máximo" src="Figuras/tabla-04.png">
</picture>

</div>

El esfuerzo térmico, del orden de 200 MPa, es cien veces mayor que el debido al peso y queda por debajo del límite de fluencia del A36 (250 MPa), con un margen de 20 %. El modelo de referencia usa elementos de cáscara y entrega la deflexión del plano medio; el modelo sólido de ANSYS predice en ese plano un levantamiento de 0,0282 mm frente a 0,0276 mm (+2 %). En la cara superior el valor aumenta a 0,0390 mm porque se suma la dilatación de medio espesor.

## 5. Parte 2. Dos mesas con el sustrato sobre la junta

### 5.1 Resultados térmicos

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-05-oscuro.png">
  <img alt="Tabla 5. Efecto de pasar de una mesa a dos, con el sustrato sobre la junta" src="Figuras/tabla-05.png">
</picture>

</div>

La junta modifica de forma marginal la temperatura máxima, porque el calor entra a cada mesa por la huella del sustrato y no necesita cruzar la holgura. Las dos mesas responden de forma simétrica (diferencia de 0,0001 °C entre ellas). Al disponer del doble de masa de acero, el conjunto se enfría ligeramente más rápido en las últimas pasadas: el tiempo de espera tras la quinta pasada se reduce 9 s.

### 5.2 Resultados estructurales

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-06-oscuro.png">
  <img alt="Tabla 6. Dos mesas sobre sus niveladores" src="Figuras/tabla-06.png">
</picture>

</div>

El esfuerzo máximo se localiza en el borde de la junta, bajo el sustrato; fuera de la huella no pasa de 59,7 MPa. Es aproximadamente la mitad del obtenido con una sola mesa (114,6 frente a 201,3 MPa) porque el borde de la junta es libre y la zona de mayor temperatura puede dilatarse hacia la holgura.

### 5.3 Cierre de la junta

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-07-oscuro.png">
  <img alt="Tabla 7. Curvatura en el plano del borde de cada mesa y cierre de la holgura de 1 mm" src="Figuras/tabla-07.png">
</picture>

</div>

Este es el resultado de diseño más relevante de la parte 2: con seis pasadas la holgura no se cierra, pero se consume el 80 %. El valor es conservador, porque las mesas se modelaron libres de dilatarse en su plano; la fricción en los niveladores reduce el cierre. Con secuencias más largas o mayor aporte de calor las mesas entrarían en contacto, lo que justifica verificar la holgura de montaje.

*(Limitación: el modelo térmico de esta parte usó mesas de 390 mm de ancho y el estructural 380 mm; la diferencia está en el borde de menor temperatura, alejado de la junta.)*

## 6. Partes 3 y 4. Cordones con metal de aporte


### 6.1 Planteamiento

En las partes 1 y 2 el calor del arco entra directamente al sustrato. En el proceso real el arco funde el alambre y cada pasada deja un cordón sobre el anterior, de modo que la pieza crece mientras se calienta. Para representarlo, los cordones se incluyen en la geometría desde el inicio y su malla se activa de forma progresiva detrás del arco (técnica de nacimiento y muerte de elementos, comandos `EKILL` y `EALIVE`).

- **Geometría del cordón.** Seis capas apiladas de 150 mm de longitud, cada una dividida en doce tramos de 12,5 mm, con topología compartida con el sustrato.
- **Sección del cordón.** Se obtiene del balance de masa del alambre: $A = \dfrac{\pi d^{2}}{4}\,\dfrac{v_{a}}{v}$, con $d$ = 0,8 mm el diámetro del alambre, $v_a$ su velocidad de alimentación y $v$ = 130 mm/min la velocidad de avance.
- **Activación.** En cada paso de tiempo se activan las columnas de la capa en curso que ya quedaron detrás del frente del elipsoide de Goldak. Los nodos del metal aún no depositado se mantienen a temperatura ambiente.
- **Fuente de calor.** El elipsoide se centra en la cara superior de la capa que se deposita y reparte la potencia entre esa capa y el metal que tiene debajo.
- **Pérdidas del cordón.** Las caras libres del metal depositado pierden calor por convección y radiación mediante elementos `SURF152` propios, que se desactivan cuando una capa nueva las cubre.
- **Control de interpase.** La temperatura se vigila en la cara superior de la última capa depositada.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-08-oscuro.png">
  <img alt="Tabla 8. Casos con metal de aporte (alambre ER70S-6 de 0,8 mm, avance de 130 mm/min, gas de protección 75 % Ar + 25 % CO₂)" src="Figuras/tabla-08.png">
</picture>

</div>

La velocidad de alambre se tomó de la tabla de procedimientos típicos del fabricante para ER70S-6 de 0,8 mm en transferencia por cortocircuito, interpolada a cada corriente. La fuente de soldadura del laboratorio es una Furius Flex 255P de 250 A.

### 6.2 Verificación del modelo antes de resolver

Al dividir el sustrato en bloques alrededor del cordón, el método MultiZone aplicado a todos los cuerpos generó una malla con el número correcto de nodos y elementos, pero asoció de forma incorrecta las caras de uno de los bloques del sustrato. El contacto térmico con la mesa quedó aplicado en la cara superior de ese bloque y la convección en la inferior. El defecto no produce ningún error durante la solución y se detectó porque las dos mesas, que deben responder de forma simétrica, alcanzaban 184,5 °C y 129,3 °C.

Se adoptaron dos medidas:

1. **Mallado.** MultiZone se aplica solo a las mesas; el sustrato y los cordones se mallan con el método automático y divisiones impuestas en todas las aristas, lo que produce la misma malla estructurada de hexaedros con la asociación correcta.
2. **Comprobación automática.** Antes de resolver, la rutina escribe el archivo de entrada del solver y contabiliza los elementos de contacto bajo el sustrato (6000) y los de convección sobre él. Si los números no coinciden con los esperados, la simulación no se ejecuta.

Como verificación adicional, en cada simulación se comprueba que las dos mesas alcanzan la misma temperatura máxima.

### 6.3 Resultados: límite superior del rango (18 V y 60 A)

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-09-oscuro.png">
  <img alt="Tabla 9. Tiempo de espera entre pasadas: tiempo que tarda el último cordón en enfriarse hasta la temperatura de interpase (120 °C) y temperatura máxima del cordón al terminar cada pasada. Los instantes se cuentan desde el inicio de la primera pasada" src="Figuras/tabla-09.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-10-oscuro.png">
  <img alt="Tabla 10. Temperatura máxima que alcanza cada zona del modelo durante toda la secuencia de seis pasadas. La última fila es la temperatura que queda al final del enfriamiento" src="Figuras/tabla-10.png">
</picture>

</div>

Con 864 W netos, menos de la mitad de la potencia de referencia, la mesa no supera 121 °C y los tiempos de espera entre pasadas van de 14 a 59 s. El tiempo de espera entre pasadas crece de forma aproximadamente lineal con el número de pasadas (aproximadamente 11 s por pasada), porque el sustrato acumula calor. La temperatura máxima del cordón aumenta de la primera a la sexta pasada por dos razones: cada capa se deposita sobre metal a mayor temperatura y a mayor distancia del sustrato, que absorbe el calor del cordón.

<div align="center">
<img alt="18 V y 60 A, cordones 1 a 3 en Mechanical: al inicio, a la mitad y al final de la pasada" src="Figuras/aporte-superior-detalle-cordones-1-3.png">
</div>

**Figura 1.** Temperatura en el sustrato y en el metal depositado durante los cordones 1 a 3 con 18 V y 60 A (ANSYS Mechanical, escala fija de 25 a 2100 °C). Cada cordón se muestra al inicio, a la mitad y al final de la pasada. El metal aparece a medida que se activan sus elementos detrás del arco.

<div align="center">
<img alt="18 V y 60 A, cordones 4 a 6 en Mechanical: al inicio, a la mitad y al final de la pasada" src="Figuras/aporte-superior-detalle-cordones-4-6.png">
</div>

**Figura 2.** Cordones 4 a 6 con 18 V y 60 A, con la misma escala. El metal depositado alcanza 2094 °C al terminar la sexta pasada.

<div align="center">
<img alt="18 V y 60 A, temperatura de las dos mesas durante los cordones 1 a 3" src="Figuras/aporte-superior-mesas-cordones-1-3.png">
</div>

**Figura 3.** Temperatura en las dos mesas durante los cordones 1 a 3 con 18 V y 60 A (escala propia de 25 a 200 °C). El máximo al terminar cada pasada es de 71,7 °C en el primer cordón, 95,2 °C en el segundo y 109,2 °C en el tercero.

<div align="center">
<img alt="18 V y 60 A, temperatura de las dos mesas durante los cordones 4 a 6" src="Figuras/aporte-superior-mesas-cordones-4-6.png">
</div>

**Figura 4.** Temperatura en las dos mesas durante los cordones 4 a 6 con 18 V y 60 A (escala propia de 25 a 200 °C). La zona de mayor temperatura está centrada bajo el sustrato; el máximo al terminar cada pasada es de 116,6 °C en el cuarto cordón, 119,8 °C en el quinto y 120,5 °C en el sexto.

<div align="center">

<img alt="Deposición de los seis cordones con 18 V y 60 A" src="Videos/aporte-superior-detalle.gif" width="720">

</div>

**Video 1.** Deposición de los seis cordones con 18 V y 60 A, vista del sustrato y los cordones (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos, con una imagen por segundo mientras el arco está encendido: [sustrato y cordones](Videos/aporte-superior-detalle.mp4) · [las dos mesas](Videos/aporte-superior-mesas.mp4) · [todo el conjunto](Videos/aporte-superior-conjunto.mp4).

### 6.4 Resultados: parámetros de referencia (20 V y 128 A)

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-11-oscuro.png">
  <img alt="Tabla 11. Tiempo de espera entre pasadas: tiempo que tarda el último cordón en enfriarse hasta la temperatura de interpase (120 °C): modelo con metal de aporte frente al modelo sin metal de aporte de la parte 2. Los instantes se cuentan desde el inicio de la primera pasada" src="Figuras/tabla-11.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-12-oscuro.png">
  <img alt="Tabla 12. Temperatura máxima que alcanza cada zona del modelo durante toda la secuencia, con y sin metal de aporte. La última fila es la temperatura que queda al final del enfriamiento" src="Figuras/tabla-12.png">
</picture>

</div>

Todos los valores de la Tabla 12 son los máximos que Mechanical calcula en los nodos de la malla.

Al depositar el metal en lugar de calentar directamente el sustrato, la mesa alcanza una temperatura menor (180,5 °C frente a 212,7 °C) y la temperatura de la cara inferior del sustrato se reduce en 137 °C: el arco actúa cada vez más lejos del sustrato y una parte creciente del calor permanece en la pieza. Por la misma razón los tiempos de espera entre pasadas crecen con menor rapidez: a partir de la tercera pasada son menores que en el modelo sin metal de aporte, porque la pared depositada pierde calor por sus caras laterales. Las dos mesas responden de forma idéntica, como exige la simetría del modelo.

El máximo de 2913 °C en el cordón supera la temperatura de ebullición del acero y no es realista. Es una consecuencia conocida de los modelos de conducción pura con fuente de Goldak: toda la potencia se concentra en un volumen pequeño de metal recién activado y no se representan la convección del baño fundido ni la evaporación, que en el proceso real limitan esa temperatura. El máximo es local y no altera la temperatura de la mesa ni los tiempos de espera entre pasadas; se trata en la sección de limitaciones.

<div align="center">
<img alt="Vista de conjunto en Mechanical durante los cordones 1 a 3" src="Figuras/aporte-referencia-conjunto-cordones-1-3.png">
</div>

**Figura 5.** Temperatura en las dos mesas, el sustrato y el metal depositado durante los cordones 1 a 3 con 20 V y 128 A (ANSYS Mechanical, escala fija de 25 a 2100 °C). Con esta escala la mayor parte de la mesa está en el primer intervalo, de 25 a 100 °C.

<div align="center">
<img alt="Vista de conjunto en Mechanical durante los cordones 4 a 6" src="Figuras/aporte-referencia-conjunto-cordones-4-6.png">
</div>

**Figura 6.** Vista de conjunto durante los cordones 4 a 6 con 20 V y 128 A, con la misma escala. El calentamiento de las mesas se aprecia en las dos figuras siguientes, con escala propia.

<div align="center">
<img alt="20 V y 128 A, temperatura de las dos mesas durante los cordones 1 a 3" src="Figuras/aporte-referencia-mesas-cordones-1-3.png">
</div>

**Figura 7.** Temperatura en las dos mesas durante los cordones 1 a 3 con 20 V y 128 A (escala propia de 25 a 200 °C). La zona por encima de 30 °C cubre una parte creciente de la placa base.

<div align="center">
<img alt="20 V y 128 A, temperatura de las dos mesas durante los cordones 4 a 6" src="Figuras/aporte-referencia-mesas-cordones-4-6.png">
</div>

**Figura 8.** Temperatura en las dos mesas durante los cordones 4 a 6 con 20 V y 128 A (escala propia de 25 a 200 °C). El máximo al terminar cada pasada es de 177,5 °C en el cuarto cordón, 171,3 °C en el quinto y 164,2 °C en el sexto.

<div align="center">
<img alt="20 V y 128 A, cordones 1 a 3 en Mechanical: al inicio, a la mitad y al final de la pasada" src="Figuras/aporte-referencia-detalle-cordones-1-3.png">
</div>

**Figura 9.** Temperatura en el sustrato y en el metal depositado durante los cordones 1 a 3 con 20 V y 128 A (ANSYS Mechanical, escala fija de 25 a 2100 °C). Cada cordón se muestra al inicio, a la mitad y al final de la pasada, y cada capa se deposita en sentido contrario a la anterior.

<div align="center">
<img alt="20 V y 128 A, cordones 4 a 6 en Mechanical: al inicio, a la mitad y al final de la pasada" src="Figuras/aporte-referencia-detalle-cordones-4-6.png">
</div>

**Figura 10.** Cordones 4 a 6 con 20 V y 128 A, con la misma escala. Al comenzar cada pasada el sustrato supera 100 °C en la mayor parte de su superficie, y la zona entre 100 y 200 °C se extiende con cada capa.


<div align="center">

<img alt="Deposición de los seis cordones con 20 V y 128 A" src="Videos/aporte-referencia-detalle.gif" width="720">

</div>

**Video 2.** Deposición de los seis cordones con 20 V y 128 A, vista del sustrato y los cordones (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos, con una imagen por segundo mientras el arco está encendido: [sustrato y cordones](Videos/aporte-referencia-detalle.mp4) · [las dos mesas](Videos/aporte-referencia-mesas.mp4) · [todo el conjunto](Videos/aporte-referencia-conjunto.mp4).

### 6.5 Resultados: límite inferior del rango (13 V y 40 A)

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-13-oscuro.png">
  <img alt="Tabla 13. Tiempo de espera entre pasadas: tiempo que tarda el último cordón en enfriarse hasta la temperatura de interpase (120 °C) y temperatura máxima del cordón al terminar cada pasada. Los instantes se cuentan desde el inicio de la primera pasada" src="Figuras/tabla-13.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-14-oscuro.png">
  <img alt="Tabla 14. Temperatura máxima que alcanza cada zona del modelo durante toda la secuencia de seis pasadas. La última fila es la temperatura que queda al final del enfriamiento" src="Figuras/tabla-14.png">
</picture>

</div>

Con 416 W netos la secuencia completa dura 464 s, frente a 591 s con 864 W y 1189 s con 2048 W, porque la temperatura del cordón desciende a 120 °C en menos de 20 s después de cada pasada. Las dos mesas presentan el mismo resultado (87,9 °C), como exige la simetría del montaje, y la placa base no supera 90 °C en ningún instante.

La temperatura máxima calculada en el cordón no alcanza el intervalo de fusión del acero (1450 a 1520 °C en el modelo de material). Este valor no debe leerse como un criterio de fusión: el máximo nodal depende del tamaño de los elementos del cordón y de cómo se reparte la fuente de Goldak en ellos, y en el proceso real el metal llega fundido desde el alambre. Sí indica que, con la misma velocidad de avance, el límite inferior del rango transfiere al sustrato un aporte térmico reducido (192 J/mm frente a 399 J/mm con 18 V y 60 A y 945 J/mm con 20 V y 128 A), de modo que la unión entre capas dependería sobre todo del calor que trae el propio metal de aporte.

<div align="center">
<img alt="13 V y 40 A, cordones 1 a 3 en Mechanical" src="Figuras/aporte-inferior-detalle-cordones-1-3.png">
</div>

**Figura 11.** Temperatura en el sustrato y en el metal depositado durante los cordones 1 a 3 con 13 V y 40 A (ANSYS Mechanical, la misma escala de 25 a 2100 °C de los otros casos).

<div align="center">
<img alt="13 V y 40 A, cordones 4 a 6 en Mechanical" src="Figuras/aporte-inferior-detalle-cordones-4-6.png">
</div>

**Figura 12.** Cordones 4 a 6 con 13 V y 40 A, con la misma escala. La zona por encima de 100 °C se limita a una franja estrecha alrededor del cordón.

<div align="center">
<img alt="13 V y 40 A, temperatura de las dos mesas durante los cordones 1 a 3" src="Figuras/aporte-inferior-mesas-cordones-1-3.png">
</div>

**Figura 13.** Temperatura en las dos mesas durante los cordones 1 a 3 con 13 V y 40 A (escala propia de 25 a 200 °C). El máximo al terminar cada pasada es de 48,3 °C en el primer cordón, 61,3 °C en el segundo y 70,8 °C en el tercero.

<div align="center">
<img alt="13 V y 40 A, temperatura de las dos mesas durante los cordones 4 a 6" src="Figuras/aporte-inferior-mesas-cordones-4-6.png">
</div>

**Figura 14.** Temperatura en las dos mesas durante los cordones 4 a 6 con 13 V y 40 A (escala propia de 25 a 200 °C). El máximo de toda la secuencia es de 87,9 °C.



<div align="center">

<img alt="Deposición de los seis cordones con 13 V y 40 A" src="Videos/aporte-inferior-detalle.gif" width="720">

</div>

**Video 3.** Deposición de los seis cordones con 13 V y 40 A, vista del sustrato y los cordones (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos, con una imagen por segundo mientras el arco está encendido: [sustrato y cordones](Videos/aporte-inferior-detalle.mp4) · [las dos mesas](Videos/aporte-inferior-mesas.mp4) · [todo el conjunto](Videos/aporte-inferior-conjunto.mp4).

### 6.6 Comparación de los tres casos

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-15-oscuro.png">
  <img alt="Tabla 15. Casos con metal de aporte ordenados por potencia neta del arco. Todos con avance de 130 mm/min, seis cordones de 150 mm y temperatura de interpase de 120 °C" src="Figuras/tabla-15.png">
</picture>

</div>

El tiempo con el arco encendido es el mismo en los tres casos (seis pasadas de 69,2 s), de modo que la duración de la secuencia queda determinada por el tiempo de espera entre pasadas: pasa de 48,4 s en total con 416 W a 773,8 s con 2048 W. La temperatura máxima de las mesas crece con la potencia, pero menos que en proporción: al multiplicar la potencia por 4,9, el calentamiento de la mesa sobre el ambiente pasa de 62,9 a 155,5 °C, un factor de 2,5, porque con mayor potencia los tiempos de espera entre pasadas son mayores y la mesa dispone de más tiempo para disipar calor.

### 6.7 Efecto del gas de protección

El gas de protección (75 % Ar + 25 % CO₂, 14 L/min por una boquilla de 15 mm) aísla del aire el metal fundido y estabiliza el arco. Esos efectos no forman parte de un modelo de conducción de calor: quedan representados solo por la eficiencia del arco, que se mantiene en 0,8. Lo que el modelo sí puede incorporar es el enfriamiento por convección forzada que produce el chorro sobre las superficies que barre.

- **Coeficiente de película.** Se estima con la correlación de Martin [4] para un chorro redondo que incide sobre una placa. Con 14 L/min y boquilla de 15 mm la velocidad de salida es de 1,32 m/s (Re ≈ 1180) y el coeficiente medio resulta de 20,7 W/m² °C en un radio de 37,5 mm alrededor del eje de la pistola. Para 10 y 20 L/min resulta de 17,2 y 25,3 W/m² °C.
- **Aplicación en el modelo.** Mientras el arco está encendido, las superficies que quedan dentro de ese radio reciben el enfriamiento del gas además del natural. Sobre el sustrato se usa una segunda capa de elementos `SURF152` limitada a la franja que alcanza el chorro; sobre los cordones se modifica el coeficiente de las superficies que ya existen. Esta formulación mantiene el modelo por debajo del límite de tamaño de la licencia de estudiante.
- **Verificación.** Al iniciar la solución se comprueba que el coeficiente bajo el chorro sea el natural más el del gas (a 2000 °C, 623,1 y 643,8 W/m² °C). La simulación se comparó paso a paso con la de la sección 6.4, que usa la misma malla: mientras el arco está encendido el gas actúa sobre 1478 a 2156 superficies, y la temperatura del punto de control es entre 0,7 y 8,8 °C inferior a la obtenida sin gas en los 828 pasos con arco.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-16-oscuro.png">
  <img alt="Tabla 16. Tiempo de espera entre pasadas: tiempo que tarda el último cordón en enfriarse hasta la temperatura de interpase (120 °C) con y sin gas de protección, parámetros de referencia (20 V y 128 A)" src="Figuras/tabla-16.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-17-oscuro.png">
  <img alt="Tabla 17. Temperatura máxima que alcanza cada zona del modelo durante toda la secuencia, con y sin gas de protección" src="Figuras/tabla-17.png">
</picture>

</div>

Con el modelo adoptado, el gas de protección modifica de forma marginal el campo térmico: la temperatura máxima de las mesas disminuye 1,5 °C y la suma de los tiempos de espera entre pasadas se reduce en 15,6 s (2,0 %), de modo que el sexto cordón termina a los 1173,6 s en lugar de 1189,2 s. Tras 1800 s de enfriamiento la diferencia en las mesas es inferior a 0,2 °C. El resultado es coherente con los órdenes de magnitud: el coeficiente del chorro (20,7 W/m² °C) es pequeño frente a la pérdida natural por convección y radiación de las superficies a alta temperatura (623 W/m² °C a 2000 °C), y solo actúa en un radio de 37,5 mm mientras el arco está encendido. Las dos mesas responden de forma idéntica.

El efecto calculado corresponde únicamente al enfriamiento por convección del chorro. No se resolvieron otros caudales ni los casos de 13 V y 40 A y de 18 V y 60 A con gas.

<div align="center">
<img alt="20 V y 128 A con gas de protección, cordones 1 a 3 en Mechanical: al inicio, a la mitad y al final de la pasada" src="Figuras/aporte-gas-detalle-cordones-1-3.png">
</div>

**Figura 15.** Temperatura en el sustrato y en el metal depositado durante los cordones 1 a 3 con gas de protección (ANSYS Mechanical, escala fija de 25 a 2100 °C).

<div align="center">
<img alt="20 V y 128 A con gas de protección, cordones 4 a 6 en Mechanical: al inicio, a la mitad y al final de la pasada" src="Figuras/aporte-gas-detalle-cordones-4-6.png">
</div>

**Figura 16.** Temperatura en el sustrato y en el metal depositado durante los cordones 4 a 6 con gas de protección (ANSYS Mechanical, escala fija de 25 a 2100 °C). La distribución es prácticamente la misma que sin gas (Figura 10).

<div align="center">
<img alt="20 V y 128 A con gas de protección, temperatura de las dos mesas durante los cordones 1 a 3" src="Figuras/aporte-gas-mesas-cordones-1-3.png">
</div>

**Figura 17.** Temperatura en las dos mesas durante los cordones 1 a 3 con gas de protección (escala propia de 25 a 200 °C). El máximo al terminar cada pasada es de 127,5 °C en el primer cordón, 168,8 °C en el segundo y 178,5 °C en el tercero.

<div align="center">
<img alt="20 V y 128 A con gas de protección, temperatura de las dos mesas durante los cordones 4 a 6" src="Figuras/aporte-gas-mesas-cordones-4-6.png">
</div>

**Figura 18.** Temperatura en las dos mesas durante los cordones 4 a 6 con gas de protección (escala propia de 25 a 200 °C). El máximo al terminar cada pasada es de 176,2 °C en el cuarto cordón, 170,1 °C en el quinto y 163,1 °C en el sexto.

<div align="center">

<img alt="Deposición de los seis cordones con 20 V y 128 A y gas de protección" src="Videos/aporte-gas-detalle.gif" width="720">

</div>

**Video 4.** Deposición de los seis cordones con 20 V y 128 A y gas de protección, vista del sustrato y los cordones (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos, con una imagen por segundo mientras el arco está encendido: [sustrato y cordones](Videos/aporte-gas-detalle.mp4) · [las dos mesas](Videos/aporte-gas-mesas.mp4) · [todo el conjunto](Videos/aporte-gas-conjunto.mp4).

### 6.8 Zona fundida del sustrato y dilución

El modelo permite estimar qué parte del sustrato se funde bajo el primer cordón. Para ello se obtuvo en Mechanical la temperatura máxima que alcanza cada punto del sustrato durante toda la secuencia (resultado de temperatura con la opción *Maximum Over Time*) y se midió la zona que supera el intervalo de fusión del modelo de material: 1450 °C (solidus) y 1520 °C (liquidus). En cada sección transversal la dilución se calcula como

$$D=\frac{A_s}{A_s+A_c},$$

donde $A_s$ es el área fundida del sustrato y $A_c$ la sección del cordón. Los valores de la tabla son el promedio del tramo central del cordón, sin los 15 mm iniciales ni los 15 mm finales, y cada intervalo va del criterio de liquidus al de solidus.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-18-oscuro.png">
  <img alt="Tabla 18. Zona fundida del sustrato bajo el primer cordón y dilución estimada. El acero del modelo empieza a fundirse a 1450 °C (solidus) y queda completamente líquido a 1520 °C (liquidus)" src="Figuras/tabla-18.png">
</picture>

</div>

Con 20 V y 128 A el sustrato se funde en una franja de 5 a 6 mm de ancho, más angosta que el cordón (10 mm), y de aproximadamente 1 mm de profundidad, lo que corresponde a una dilución de 9 a 13 %. El gas de protección no cambia este resultado. Con 13 V y 40 A y con 18 V y 60 A el sustrato no alcanza el solidus: su temperatura máxima se sitúa 884 °C y 252 °C por debajo, de modo que el modelo no predice fusión del sustrato en el rango de operación de 13 a 18 V.

<div align="center">
<img alt="Temperatura máxima alcanzada en el sustrato: vista en planta y corte transversal para 13 V y 40 A, 18 V y 60 A, y 20 V y 128 A" src="Figuras/aporte-zona-fundida-tres-casos.png">
</div>

**Figura 19.** Temperatura máxima alcanzada en el sustrato durante toda la secuencia (ANSYS Mechanical, resultado *Maximum Over Time*): vista en planta y corte transversal a la mitad del cordón. Las bandas por encima de 1450 °C marcan la zona fundida, que solo aparece con 20 V y 128 A.

Estos valores son una estimación y deben leerse como orden de magnitud. La profundidad fundida es menor que el tamaño de un elemento del sustrato (1,59 mm en espesor y 2,5 mm en planta), de modo que resulta de interpolar entre dos capas de nodos. Además, el modelo es de conducción: no representa el impacto de las gotas ni la convección del baño fundido, que en el proceso real aumentan la penetración. Para usar la dilución como dato de diseño hay que calibrar la fuente de calor contra la macrografía de un cordón real.

## 7. Parte 5. Mesas con ranuras de sujeción

### 7.1 Planteamiento

Las mesas de la máquina tienen ranuras pasantes en las que se fijan los sujetadores del sustrato. Cada mesa tiene 12 ranuras de 130 mm de largo y 10 mm de ancho, paralelas a la junta y dispuestas en tres filas de cuatro; la fila más próxima queda a 18 mm del borde del sustrato. Las partes anteriores se resolvieron con mesas macizas. En esta parte se repiten los tres casos de la sección 6 (los mismos parámetros del arco, la misma secuencia de seis pasadas y la misma temperatura de interpase, sin gas de protección) con las ranuras incluidas en la geometría, para determinar cuánto modifican las temperaturas y los tiempos de espera entre pasadas. Los sujetadores se incorporan en la parte 6.

Las ranuras atraviesan todo el espesor de la mesa. Sus paredes pierden calor por convección natural y radiación, con los mismos coeficientes de la cara inferior de la mesa. La malla conserva el tamaño de elemento de la sección 6: 105 519 nodos y 85 264 elementos sólidos con el cordón de 10 mm de ancho, y 104 055 nodos y 83 824 elementos sólidos con el de 5 mm.

### 7.2 Resultados

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-19-oscuro.png">
  <img alt="Tabla 19. Efecto de las ranuras con 13 V y 40 A (416 W netos): resultados con mesas macizas y con mesas ranuradas" src="Figuras/tabla-19.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-20-oscuro.png">
  <img alt="Tabla 20. Efecto de las ranuras con 18 V y 60 A (864 W netos): resultados con mesas macizas y con mesas ranuradas" src="Figuras/tabla-20.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-21-oscuro.png">
  <img alt="Tabla 21. Efecto de las ranuras con 20 V y 128 A (2048 W netos): resultados con mesas macizas y con mesas ranuradas" src="Figuras/tabla-21.png">
</picture>

</div>

Las temperaturas máximas prácticamente no cambian. En el sustrato y en los cordones la diferencia es inferior a 1 °C en los tres casos, y en las mesas es de 0,6 a 1,4 °C. La razón es la posición de las ranuras: quedan fuera de la zona de apoyo del sustrato, de modo que el calor entra a la mesa por la misma superficie y el máximo se produce en la misma zona, bajo el cordón.

El efecto de las ranuras aparece en el enfriamiento. Cada ranura interrumpe el camino por el que el calor se reparte hacia el resto de la mesa, y la zona situada bajo el sustrato tarda más en enfriarse: al cabo de 1800 s de enfriamiento final, la temperatura máxima de las mesas es entre 1,4 y 3,9 °C mayor que con mesas macizas. Como cada pasada se inicia cuando el cordón desciende a 120 °C, ese enfriamiento más lento alarga los tiempos de espera entre pasadas. El aumento crece con la potencia del arco: 0,2 s (0,4 %) con 416 W, 2,4 s (1,4 %) con 864 W y 53,1 s (6,9 %) con 2048 W. Con 20 V y 128 A, el tiempo de espera después de la quinta pasada pasa de 225,1 a 248,6 s.

<div align="center">
<img alt="20 V y 128 A, temperatura de las dos mesas con ranuras durante los cordones 1 a 3" src="Figuras/ranuras-referencia-mesas-cordones-1-3.png">
</div>

**Figura 20.** Temperatura en las dos mesas con ranuras durante los cordones 1 a 3 con 20 V y 128 A (ANSYS Mechanical, escala de 25 a 200 °C). El máximo al terminar cada pasada es de 128,3 °C en el primer cordón, 170,3 °C en el segundo y 180,7 °C en el tercero.

<div align="center">
<img alt="20 V y 128 A, temperatura de las dos mesas con ranuras durante los cordones 4 a 6" src="Figuras/ranuras-referencia-mesas-cordones-4-6.png">
</div>

**Figura 21.** Temperatura en las dos mesas con ranuras durante los cordones 4 a 6 con 20 V y 128 A. El máximo de toda la secuencia es de 181,5 °C. La zona caliente rodea la primera fila de ranuras: el calor solo pasa hacia el resto de la mesa por el material que queda entre ellas.

<div align="center">
<img alt="18 V y 60 A, temperatura de las dos mesas con ranuras durante los cordones 4 a 6" src="Figuras/ranuras-superior-mesas-cordones-4-6.png">
</div>

**Figura 22.** Temperatura en las dos mesas con ranuras durante los cordones 4 a 6 con 18 V y 60 A (la misma escala de 25 a 200 °C). El máximo de toda la secuencia es de 122,0 °C.

<div align="center">
<img alt="13 V y 40 A, temperatura de las dos mesas con ranuras durante los cordones 4 a 6" src="Figuras/ranuras-inferior-mesas-cordones-4-6.png">
</div>

**Figura 23.** Temperatura en las dos mesas con ranuras durante los cordones 4 a 6 con 13 V y 40 A (la misma escala de 25 a 200 °C). El máximo de toda la secuencia es de 88,5 °C.

En consecuencia, las ranuras no modifican la exigencia térmica sobre la mesa, pero sí la duración del proceso cuando el aporte térmico es alto: con los parámetros de referencia, la secuencia de seis pasadas termina 53,1 s más tarde.

<div align="center">

<img alt="Temperatura de las dos mesas con ranuras durante la deposición de los seis cordones con 20 V y 128 A" src="Videos/ranuras-referencia-mesas.gif" width="720">

</div>

**Video 5.** Temperatura de las dos mesas con ranuras durante la deposición de los seis cordones con 20 V y 128 A (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos, con una imagen por segundo mientras el arco está encendido. 20 V y 128 A: [las dos mesas](Videos/ranuras-referencia-mesas.mp4), [sustrato y cordones](Videos/ranuras-referencia-detalle.mp4), [todo el conjunto](Videos/ranuras-referencia-conjunto.mp4); 18 V y 60 A: [las dos mesas](Videos/ranuras-superior-mesas.mp4), [sustrato y cordones](Videos/ranuras-superior-detalle.mp4), [todo el conjunto](Videos/ranuras-superior-conjunto.mp4); 13 V y 40 A: [las dos mesas](Videos/ranuras-inferior-mesas.mp4), [sustrato y cordones](Videos/ranuras-inferior-detalle.mp4), [todo el conjunto](Videos/ranuras-inferior-conjunto.mp4).

## 8. Parte 7. Variables del proceso

### 8.1 Variables y su representación en el modelo

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-22-oscuro.png">
  <img alt="Tabla 22. Variables del proceso WAAM-GMAW, valor usado en este trabajo y forma en que el modelo representa cada una" src="Figuras/tabla-22.png">
</picture>

</div>

El modelo es térmico y estructural: no representa la estabilidad del arco ni la porosidad, y la dilución solo se estima a partir de la zona fundida del sustrato (sección 6.8). Por tanto, no predice por sí solo la calidad del cordón.

El intervalo de bajo aporte térmico (13 V y 40 A) es el que el Grupo de Investigación en Soldadura y Ensayos No Destructivos emplea para depositar capas de sacrificio, que permiten retirar la pieza del sustrato sin mecanizado [5]. Ese método corresponde a otra investigación y no se analiza en este informe.

### 8.2 Tensión y corriente del arco

La tensión y la corriente determinan la potencia del arco. Las tres condiciones de soldadura de las secciones 6 y 7 cubren el intervalo de 416 a 2048 W netos con la misma velocidad de avance, de modo que sus resultados muestran el efecto de esas dos variables.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-23-oscuro.png">
  <img alt="Tabla 23. Efecto de la tensión y la corriente del arco con avance de 130 mm/min y mesas con ranuras" src="Figuras/tabla-23.png">
</picture>

</div>

Al aumentar la potencia aumentan todas las temperaturas, pero el efecto más marcado está en la duración del proceso. Entre 416 y 2048 W, la temperatura máxima de las mesas pasa de 88,5 a 181,5 °C y la suma de los tiempos de espera entre pasadas pasa de 48,6 a 826,9 s: el cordón tarda cada vez más en enfriarse hasta la temperatura de interpase, y con 20 V y 128 A el tiempo de espera es dos tercios de la duración total de la secuencia.

### 8.3 Velocidad de avance

La condición de 18 V y 60 A se resolvió de nuevo con un avance de 180 mm/min, que es la velocidad que se ha empleado en el equipo, y con las mesas con ranuras. La potencia del arco, la velocidad del alambre, la temperatura de interpase y la malla son las de la simulación con 130 mm/min (sección 7). Como la velocidad del alambre no cambia, a mayor avance se deposita menos metal por milímetro: la sección del cordón pasa de 12,6 a 9,1 mm² y la altura de cada capa, de 2,52 a 1,82 mm.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-24-oscuro.png">
  <img alt="Tabla 24. Efecto de la velocidad de avance con 18 V y 60 A (864 W netos) y mesas con ranuras" src="Figuras/tabla-24.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-25-oscuro.png">
  <img alt="Tabla 25. Tiempo de espera después de cada pasada (tiempo que tarda el último cordón en enfriarse hasta 120 °C) con las dos velocidades de avance" src="Figuras/tabla-25.png">
</picture>

</div>

Con el mismo arco, al avanzar más rápido entra menos energía por milímetro de cordón (288 J/mm frente a 399 J/mm). Todas las temperaturas disminuyen: la máxima de las mesas baja 7,2 °C y la máxima del sustrato, 167 °C. El cordón llega antes a la temperatura de interpase y los tiempos de espera entre pasadas se reducen 36,6 %. La secuencia de seis pasadas termina 180,6 s antes, de los cuales 115,4 s corresponden al menor tiempo de arco y 65,2 s a los menores tiempos de espera.

Esa reducción no equivale a una mayor productividad. Con 180 mm/min cada capa es más delgada y la pared de seis capas mide 10,9 mm de alto, en lugar de 15,1 mm. El volumen de metal depositado por unidad de tiempo es prácticamente el mismo en los dos casos: 19,8 mm³/s con 180 mm/min y 19,1 mm³/s con 130 mm/min. El avance mayor reduce la exigencia térmica sobre el sustrato y las mesas, y a cambio requiere más pasadas para alcanzar la misma altura de pieza.

<div align="center">
<img alt="18 V y 60 A con avance de 180 mm/min, cordones 1 a 3 en Mechanical" src="Figuras/velocidad-180-detalle-cordones-1-3.png">
</div>

**Figura 24.** Temperatura en el sustrato y en el metal depositado durante los cordones 1 a 3 con 18 V, 60 A y avance de 180 mm/min (ANSYS Mechanical, escala de 25 a 2100 °C). Cada pasada dura 50 s.

<div align="center">
<img alt="18 V y 60 A con avance de 180 mm/min, cordones 4 a 6 en Mechanical" src="Figuras/velocidad-180-detalle-cordones-4-6.png">
</div>

**Figura 25.** Cordones 4 a 6 con 18 V, 60 A y avance de 180 mm/min, con la misma escala. Al terminar la sexta pasada el metal depositado alcanza 1686 °C, frente a 2095 °C con 130 mm/min.

<div align="center">
<img alt="18 V y 60 A con avance de 180 mm/min, temperatura de las dos mesas con ranuras durante los cordones 4 a 6" src="Figuras/velocidad-180-mesas-cordones-4-6.png">
</div>

**Figura 26.** Temperatura en las dos mesas con ranuras durante los cordones 4 a 6 con 18 V, 60 A y avance de 180 mm/min (escala de 25 a 200 °C). El máximo de toda la secuencia es de 114,8 °C.

<div align="center">

<img alt="Deposición de los seis cordones con 18 V, 60 A y avance de 180 mm/min" src="Videos/velocidad-180-detalle.gif" width="720">

</div>

**Video 6.** Deposición de los seis cordones con 18 V, 60 A y avance de 180 mm/min, vista del sustrato y los cordones (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos, con una imagen por segundo mientras el arco está encendido: [sustrato y cordones](Videos/velocidad-180-detalle.mp4) · [las dos mesas](Videos/velocidad-180-mesas.mp4) · [todo el conjunto](Videos/velocidad-180-conjunto.mp4).

Esta parte cubre por ahora la potencia del arco, con tres condiciones, y una segunda velocidad de avance. Se están desarrollando más simulaciones para evaluar otras condiciones del proceso, y sus resultados se incorporarán a esta sección.

## 9. Limitaciones


- **Temperatura máxima en el cordón.** El modelo es de conducción con una fuente volumétrica de Goldak. El máximo nodal en el cordón depende del tamaño de los elementos y de la distribución de la fuente: con 20 V y 128 A alcanza 2913 °C, por encima de la temperatura de ebullición del acero, y con 13 V y 40 A es de 1303 °C, por debajo del intervalo de fusión. Esos valores no representan la temperatura real del baño. Las temperaturas lejos del arco (sustrato, cara inferior y mesas) no dependen de ese detalle local, como muestra la comparación de la parte 1.
- **Discretización del cordón.** El metal se activa por columnas completas de elementos, de 2,5 mm de largo, de modo que el cordón crece por tramos y no de forma continua.
- **Parámetros del proceso.** La velocidad de alambre se tomó de la tabla del fabricante y no de mediciones en el laboratorio.
- **Gas de protección.** Los resultados de las secciones 6.3 a 6.6 no incluyen el enfriamiento local por el chorro de gas; su efecto se cuantifica en la sección 6.7 solo para los parámetros de referencia.
- **Tamaño del modelo.** La licencia de estudiante limita el modelo a 128 000 elementos, lo que condiciona el tamaño de elemento en las mesas y en el cordón.

## Referencias

1. J. N. Garzón Acevedo, *WAAM_Analisis_Termico_Placas_V2*, cuaderno de Python con el modelo térmico y estructural de referencia, Universidad Nacional de Colombia, Bogotá, 2026.
2. J. Goldak, A. Chakravarti y M. Bibby, «A new finite element model for welding heat sources», *Metallurgical Transactions B*, vol. 15, n.º 2, pp. 299-305, 1984.
3. Comité Europeo de Normalización, *EN 1993-1-2: Eurocódigo 3. Proyecto de estructuras de acero. Parte 1-2: Reglas generales. Proyecto de estructuras sometidas al fuego*, Bruselas, 2005.
4. H. Martin, «Heat and mass transfer between impinging gas jets and solid surfaces», *Advances in Heat Transfer*, vol. 13, pp. 1-60, 1977.
5. D. S. Pérez Martínez, D. S. Pirateque Suárez, J. N. Garzón Acevedo y D. F. Ruiz Reyes, «Desarrollo de un método de remoción controlada para un sistema WAAM-GMAW en la Universidad Nacional de Colombia», Grupo de Investigación en Soldadura y Ensayos No Destructivos, Universidad Nacional de Colombia, Bogotá, 2026.
