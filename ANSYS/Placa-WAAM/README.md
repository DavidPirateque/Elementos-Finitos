# Análisis térmico y estructural de la mesa de una máquina WAAM durante la deposición de cordones

*Modelo transitorio en ANSYS Mechanical con fuente de calor móvil, verificado contra un modelo independiente en Python y extendido a las dos mesas de la máquina, al metal de aporte y al gas de protección.*

[Elementos Finitos](../..) / [ANSYS](..) / **Placa WAAM**

| | |
|---|---|
| **Autores** | David Santiago Pirateque Suárez<br>Jorge Nicolás Garzón Acevedo<br>David Steven Pinzón Hernández<br>David Santiago Pérez Martínez<br>Samuel Esteban Bermúdez Villarreal |
| **Tipo de análisis** | Térmico transitorio no lineal, con fuente de calor móvil y activación de elementos. Estructural estático, cargado con las temperaturas del análisis térmico: elástico en las partes 1 y 2, y con deformación permanente del acero en la parte 6 |
| **Herramientas** | ANSYS Student 2027 R1 (Workbench, SpaceClaim y Mechanical) y Python |
| **Versión en PDF** | [Informe técnico](Documentos/Informe%20t%C3%A9cnico.pdf) |

<div align="center">

<img alt="Temperatura en el sustrato y en el metal depositado durante el quinto cordón" src="Figuras/portada.png" width="720">

*Temperatura en el sustrato y en el metal depositado durante el quinto cordón, con 20 V y 128 A (ANSYS Mechanical).*

</div>

<div align="center">

https://github.com/user-attachments/assets/74691017-5c6c-4b3a-b14e-7f640058ee26

**[Descargar el video completo](Videos/video-completo.mp4?raw=true)** (4 min 49 s). Explica paso a paso el proceso, el modelo y los resultados de las siete partes.

</div>

## Resumen

Se construyó en ANSYS Mechanical un modelo térmico transitorio de la deposición de seis cordones por arco sobre un sustrato de acero apoyado en la mesa de una máquina WAAM, y un modelo estructural de la mesa bajo esa carga térmica. Con una sola mesa, el modelo reproduce el de referencia en Python con diferencias de 0,5 % en la temperatura máxima de la mesa y de 1 a 3 % en esfuerzos y deflexiones. Con las dos mesas de la máquina y el sustrato sobre la junta, la temperatura máxima de la mesa no cambia (207,9 °C), pero la dilatación en el plano cierra hasta 0,80 mm de la holgura de 1 mm entre mesas. El modelo se extendió después al metal de aporte, con activación progresiva de los elementos del cordón detrás del arco, y se resolvió para tres condiciones de soldadura con alambre ER70S-6 de 0,8 mm y avance de 130 mm/min: 13 V y 40 A, 18 V y 60 A, y 20 V y 128 A. Entre el caso de menor y el de mayor potencia, la temperatura máxima de las mesas pasa de 87,9 a 180,5 °C y el tiempo total de enfriamiento entre pasadas hasta la temperatura de interpase de 120 °C pasa de 48 a 774 s, de modo que la duración de la secuencia queda determinada por el enfriamiento entre cordones y no por el tiempo de arco. Con las ranuras de sujeción incluidas en las mesas, las temperaturas máximas cambian menos de 1,5 °C, pero el enfriamiento es más lento y la suma de los tiempos de espera entre pasadas aumenta entre 0,4 % y 6,9 %, según la potencia del arco. Al aumentar la velocidad de avance de 130 a 180 mm/min con 18 V y 60 A, los tiempos de espera se reducen 37 %, pero el volumen depositado por unidad de tiempo prácticamente no cambia. Por último, se calcularon los esfuerzos de todo el conjunto con 18 V y 60 A, con el sustrato fijado por cuatro sujetadores a las mesas con ranuras. Al soltar la pieza fría, los cordones conservan una tracción residual de 314 MPa en promedio, el 79 % de su límite de fluencia, y el sustrato queda curvado 0,47 mm en sus 250 mm de largo. En las mesas el esfuerzo máximo, 265 MPa, se debe sobre todo al apriete de los sujetadores y no al calor de la soldadura.

## Abstract

A transient thermal model of the arc deposition of six beads on a steel substrate resting on the table of a WAAM machine was built in ANSYS Mechanical, together with a structural model of the table under that thermal load. With a single table, the model reproduces an independent Python reference model within 0.5 % in the maximum table temperature and within 1 to 3 % in stresses and deflections. With the two tables of the machine and the substrate placed over the joint, the maximum table temperature is unchanged (207.9 °C), but in-plane thermal expansion closes up to 0.80 mm of the 1 mm gap between tables. The model was then extended to include the filler metal, with progressive activation of the bead elements behind the arc, and solved for three welding conditions with 0.8 mm ER70S-6 wire and a travel speed of 130 mm/min: 13 V and 40 A, 18 V and 60 A, and 20 V and 128 A. From the lowest to the highest arc power, the maximum table temperature rises from 87.9 to 180.5 °C and the total waiting time to reach the 120 °C interpass temperature rises from 48 to 774 s, so the duration of the sequence is governed by cooling between beads rather than by arc time. With the clamping slots included in the tables, maximum temperatures change by less than 1.5 °C, but cooling is slower and the total waiting time between passes increases by 0.4 % to 6.9 %, depending on arc power. Raising the travel speed from 130 to 180 mm/min at 18 V and 60 A shortens the waiting times by 37 %, but the volume deposited per unit time is practically unchanged. Finally, the stresses of the whole assembly were computed for 18 V and 60 A, with the substrate held on the slotted tables by four clamps. Once the cold part is released, the beads keep an average residual tensile stress of 314 MPa, 79 % of their yield strength, and the substrate is left bowed by 0.47 mm over its 250 mm length. The maximum stress in the tables, 265 MPa, comes mainly from clamp tightening rather than from welding heat.

## Contenido

1. [Introducción](#1-introducción)
2. [Formulación matemática](#2-formulación-matemática)
3. [Modelo en ANSYS](#3-modelo-en-ansys)
4. [Parte 1. Una mesa: verificación contra el modelo de referencia](#4-parte-1-una-mesa-verificación-contra-el-modelo-de-referencia)
5. [Parte 2. Dos mesas con el sustrato sobre la junta](#5-parte-2-dos-mesas-con-el-sustrato-sobre-la-junta)
6. [Partes 3 y 4. Cordones con metal de aporte](#6-partes-3-y-4-cordones-con-metal-de-aporte)
7. [Parte 5. Mesas con ranuras de sujeción](#7-parte-5-mesas-con-ranuras-de-sujeción)
8. [Parte 6. Esfuerzos durante el proceso y esfuerzos residuales](#8-parte-6-esfuerzos-durante-el-proceso-y-esfuerzos-residuales)
9. [Parte 7. Variables del proceso](#9-parte-7-variables-del-proceso)
10. [Limitaciones](#10-limitaciones)
11. [Referencias](#referencias)

En el futuro se explorarán más variables del proceso, como otras velocidades de avance, la velocidad del alambre y la temperatura de interpase.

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
6. **Esfuerzos.** Esfuerzos durante el proceso y esfuerzos residuales de las mesas, el sustrato y los cordones, con los sujetadores.
7. **Variables del proceso.** Efecto de la tensión, la corriente y la velocidad de avance.

Todos los modelos se construyeron por el flujo estándar de Workbench (Engineering Data, SpaceClaim y Mechanical), con la geometría completa y mediante rutinas de automatización que permiten repetir cada simulación.

### 1.3 Términos usados en el informe

**Del proceso de fabricación**

- **WAAM.** Siglas en inglés de fabricación aditiva por arco y alambre: la pieza se construye capa a capa, depositando metal con un equipo de soldadura.
- **GMAW.** Siglas en inglés de soldadura por arco con electrodo metálico y gas de protección. Es el tipo de soldadura que usa la máquina.
- **Sustrato.** Placa de acero sobre la que se deposita el metal.
- **Mesa.** Placa de la máquina sobre la que se apoya el sustrato; también se nombra como placa base. La máquina tiene dos.
- **Junta u holgura entre mesas.** Espacio de 1 mm que separa las dos mesas.
- **Mesa maciza y mesa con ranuras.** La mesa maciza es una placa sin aberturas. La mesa con ranuras incluye las aberturas alargadas en las que se fijan los sujetadores.
- **Niveladores.** Apoyos ajustables que sostienen cada mesa y permiten nivelarla.
- **Arco.** Descarga eléctrica entre el alambre y la pieza, que produce el calor necesario para fundir el metal.
- **Tensión del arco.** Diferencia de potencial eléctrico entre el alambre y la pieza, en voltios (V).
- **Corriente del arco.** Corriente eléctrica que circula por el alambre y el arco, en amperios (A).
- **Eficiencia del arco.** Parte de la potencia eléctrica que llega a la pieza como calor. Aquí es 0,8: el 20 % restante se pierde en el ambiente.
- **Potencia neta del arco.** Calor que recibe la pieza por segundo, en vatios (W): tensión por corriente por eficiencia.
- **Metal de aporte.** Alambre que el arco funde y que forma el cordón.
- **Gas de protección.** Mezcla de argón y CO₂ que sale por la boquilla de la pistola y aísla del aire el metal fundido.
- **Cordón y capa.** Un cordón es la línea de metal que deja el arco al avanzar. En este trabajo los seis cordones se depositan uno sobre otro, de modo que cada cordón es una capa de una pared.
- **Pasada.** Recorrido del arco que deposita un cordón de 150 mm. Dura 69,2 s con avance de 130 mm/min y 50 s con 180 mm/min.
- **Velocidad de avance.** Velocidad con la que la pistola recorre el cordón (mm/min).
- **Velocidad de alimentación del alambre.** Longitud de alambre que la pistola entrega por minuto (m/min).
- **Temperatura de interpase.** Temperatura hasta la que debe enfriarse el último cordón antes de depositar el siguiente; aquí, 120 °C.
- **Tiempo de espera entre pasadas.** Tiempo que transcurre con el arco apagado desde que termina una pasada hasta que el cordón se enfría a la temperatura de interpase y puede empezar la siguiente.
- **Aporte térmico.** Energía que el arco entrega por cada milímetro de cordón (J/mm).

**De la transferencia de calor**

- **Conducción.** Paso del calor a través de un material sólido, de la zona caliente a la fría.
- **Convección.** Calor que una superficie cede al gas que la rodea. Es natural cuando el aire se mueve solo por estar caliente, y forzada cuando algo lo impulsa, como el chorro de gas de protección.
- **Radiación.** Calor que una superficie emite por estar caliente, sin necesidad de un medio. Es la pérdida dominante a temperaturas altas.
- **Conductividad térmica.** Facilidad con la que un material conduce el calor (W/m °C).
- **Entalpía y calor latente.** La entalpía es la energía térmica almacenada en el material (J/kg). El calor latente es la parte de esa energía que se consume en fundir el metal sin que suba su temperatura.
- **Coeficiente de película.** Calor que pierde una superficie hacia el gas que la rodea por unidad de área y por cada grado de diferencia de temperatura (W/m² °C).
- **Conductancia de contacto.** Calor que pasa entre dos superficies en contacto por unidad de área y por cada grado de diferencia entre ellas (W/m² °C). Un contacto perfecto tendría un valor infinito.
- **Solidus y liquidus.** Temperaturas a las que el acero empieza a fundirse (1450 °C) y a la que queda completamente líquido (1520 °C).
- **Dilución.** Parte del metal fundido que proviene del sustrato y no del alambre, en porcentaje.

**De la respuesta mecánica**

- **Deflexión.** Desplazamiento vertical de la mesa respecto a su posición inicial.
- **Deformación térmica.** Cambio de tamaño del material por cambiar de temperatura.
- **Esfuerzo.** Fuerza interna por unidad de área dentro del material, en megapascales (1 MPa = 1 N/mm²).
- **Esfuerzo de von Mises.** Valor único que resume los esfuerzos que actúan en un punto en todas las direcciones. Se compara con el límite de fluencia.
- **Límite de fluencia.** Esfuerzo a partir del cual el acero se deforma de manera permanente; 250 MPa en el acero A36 de la mesa.
- **Deformación plástica.** Deformación permanente, que no se recupera al retirar la carga.
- **Esfuerzo residual.** Esfuerzo que permanece en la pieza fría y suelta, sin ninguna carga externa.
- **Tracción y compresión.** Un esfuerzo de tracción estira el material y tiene signo positivo; uno de compresión lo aplasta y tiene signo negativo.
- **Sujetador.** Conjunto de brida, apoyo y tornillo que aprieta el sustrato contra la mesa.
- **Par de apriete.** Giro que se aplica a la tuerca con la llave (N m), que produce la fuerza con la que el tornillo aprieta.

**Del cálculo por elementos finitos**

- **Malla, elemento y nodo.** La geometría se divide en bloques pequeños (elementos) unidos por sus vértices (nodos). El conjunto es la malla, y la temperatura y los desplazamientos se calculan en los nodos.
- **Paso de tiempo.** Intervalo en que se divide la simulación. En cada paso se calcula de nuevo la temperatura de todos los nodos.
- **Activación de elementos.** Técnica con la que el metal aparece en el modelo a medida que se deposita: los elementos del cordón existen desde el inicio, pero no participan en el cálculo hasta que el arco pasa por ellos.
- **APDL.** Lenguaje de comandos de ANSYS, con el que se programó el movimiento del arco.

## 2. Formulación matemática

Esta sección presenta las ecuaciones que resuelve el modelo. Después de cada una se indica qué representa cada símbolo, su unidad y el valor usado.

### 2.1 Conducción transitoria

El calor del arco se reparte por el sustrato y las mesas mediante conducción. La temperatura de cada punto en cada instante se obtiene del balance de energía:

```math
\rho\,\frac{\partial H}{\partial t} = \nabla\cdot\left(k\,\nabla T\right) + q \qquad (1)
```

El término de la izquierda es la energía que se acumula en el punto por segundo, que es lo que lo calienta o lo enfría. A la derecha, el primer término es el calor neto que llega por conducción desde el material vecino y el segundo es el calor que entrega el arco. Los símbolos son:

- $T$: temperatura del punto (°C). Es la incógnita del problema y depende de la posición y del tiempo.
- $t$: tiempo (s), contado desde que se enciende el arco por primera vez.
- $\rho$: densidad del acero, 7850 kg/m³.
- $H$: entalpía específica (J/kg), la energía térmica almacenada en cada kilogramo de acero. Aumenta con la temperatura e incluye el calor latente de fusión, 270 kJ/kg entre 1450 y 1520 °C.
- $k$: conductividad térmica del acero (W/m °C). Depende de la temperatura: 53 W/m °C a 25 °C y 27 W/m °C por encima de 800 °C. En el metal líquido se duplica, a 55 W/m °C, para representar el calor que mueve el flujo del baño.
- $q$: potencia del arco por unidad de volumen (W/m³), definida en la ecuación (2). Vale cero lejos del arco y cuando el arco está apagado.
- $\partial H/\partial t$: rapidez con la que cambia la entalpía en el tiempo.
- $\nabla T$: gradiente de temperatura (°C/m), que indica en qué dirección aumenta la temperatura y con qué intensidad. El calor fluye en sentido contrario, de lo caliente a lo frío.
- $\nabla\cdot$: divergencia. Aplicada al flujo de calor, da la diferencia entre el calor que entra y el que sale del punto.

La ecuación se resuelve por pasos de tiempo con un esquema implícito (Euler hacia atrás): la temperatura de cada paso se calcula con las condiciones del final de ese paso, lo que mantiene estable la solución. Como $k$ y $H$ dependen de la temperatura que se busca, en cada paso se repite el cálculo y se corrige hasta que el balance de energía se cumple (método de Newton-Raphson).

### 2.2 Fuente de calor

El calor del arco no entra por un solo punto, sino que se reparte en un volumen con forma de gota alrededor de él. Ese reparto se representa con el doble elipsoide de Goldak [2], formado por medio elipsoide delante del arco y otro más largo detrás:

```math
q=\frac{6\sqrt{3}\,f\,Q}{a\,b\,c\,\pi\sqrt{\pi}}\,\exp\left(-\frac{3\xi^{2}}{a^{2}}-\frac{3y^{2}}{b^{2}}-\frac{3z^{2}}{c^{2}}\right) \qquad (2)
```

La fracción es la potencia por unidad de volumen en el centro del arco, que es la máxima. La exponencial la reduce al alejarse del centro: a una distancia igual al tamaño del elipsoide queda el 5 % del máximo. Los símbolos son:

- $q$: potencia por unidad de volumen que recibe el punto (W/m³).
- $Q$: potencia neta del arco (W), definida en la ecuación (3).
- $\xi$: distancia del punto al centro del arco, medida en la dirección de avance (m). Es positiva delante del arco y negativa detrás, y cambia en cada instante porque el arco se mueve.
- $y$: distancia del punto a la línea del cordón, medida hacia los lados (m).
- $z$: profundidad del punto bajo la superficie donde incide el arco (m).
- $a$: longitud del elipsoide en la dirección de avance: 4 mm delante del arco ($a_f$) y 8 mm detrás ($a_r$).
- $b$: semiancho del elipsoide, 4 mm hacia cada lado del cordón.
- $c$: profundidad del elipsoide, 5 mm.
- $f$: factor de reparto de la potencia entre las dos mitades: 0,6 delante ($f_f$) y 1,4 detrás ($f_r$). Los dos suman 2, de modo que el 30 % de la potencia entra por delante del arco y el 70 % por detrás.
- $6\sqrt{3}/(\pi\sqrt{\pi})$: constante que hace que la suma del calor repartido en todo el volumen sea igual a $Q$.
- $\exp$: función exponencial, $e$ elevado al valor entre paréntesis.

La potencia neta se calcula con los parámetros eléctricos de la soldadura:

```math
Q=\eta\,U\,I \qquad (3)
```

- $\eta$: eficiencia del arco, sin unidad; 0,8 en todos los casos.
- $U$: tensión del arco (V): 13, 18 o 20 V, según el caso.
- $I$: corriente del arco (A): 40, 60 o 128 A, según el caso.

Resultan 416 W con 13 V y 40 A, 864 W con 18 V y 60 A, y 2048 W con 20 V y 128 A. En cada paso de tiempo el modelo reparte esa potencia entre los elementos que están dentro del elipsoide y ajusta el reparto para que la suma sea exactamente $Q$.

Para comparar casos con distinta potencia o velocidad se usa el aporte térmico:

```math
E=\frac{Q}{v} \qquad (4)
```

- $E$: aporte térmico, la energía que recibe cada milímetro de cordón (J/mm).
- $Q$: potencia neta del arco (W, es decir, J/s).
- $v$: velocidad de avance (mm/s): 2,17 mm/s con 130 mm/min y 3 mm/s con 180 mm/min.

### 2.3 Pérdidas y contacto térmico

Las caras en contacto con el aire pierden calor por convección natural y por radiación. Las dos pérdidas se calculan juntas:

```math
q_p=h_{eq}\,(T-T_\infty) \qquad (5)
```

```math
h_{eq}=h_c+\varepsilon\,\sigma\,(T^{2}+T_\infty^{2})\,(T+T_\infty) \qquad (6)
```

En la ecuación (6), $h_c$ es la parte de la convección y el segundo término es la radiación, escrita como si fuera un coeficiente de película. Los símbolos son:

- $q_p$: calor que pierde la superficie por unidad de área (W/m²).
- $h_{eq}$: coeficiente de película equivalente (W/m² °C), que reúne las dos pérdidas. En el sustrato vale 17 W/m² °C a 100 °C y 132 W/m² °C a 1000 °C.
- $h_c$: coeficiente de convección natural: 10 W/m² °C en el sustrato, los cordones y las caras superior y laterales de las mesas; 5 W/m² °C en la cara inferior de las mesas y en las paredes de las ranuras, donde el aire circula menos.
- $\varepsilon$: emisividad, sin unidad; indica cuánta radiación emite la superficie frente a la máxima posible. Se usa 0,8 en el sustrato y los cordones, y 0,7 en las mesas.
- $\sigma$: constante de Stefan-Boltzmann, 5,67 × 10⁻⁸ W/m² K⁴, que relaciona la radiación con la temperatura.
- $T$: temperatura de la superficie. En la ecuación (6) se expresa en kelvin (°C + 273,15).
- $T_\infty$: temperatura del aire lejos de la superficie, 25 °C (298 K).

Entre dos piezas que se tocan el calor no pasa libremente, porque el contacto real se da solo en algunas zonas de la superficie. Ese efecto se representa con una conductancia:

```math
q_k=h_k\,(T_1-T_2) \qquad (7)
```

- $q_k$: calor que pasa de una superficie a la otra por unidad de área (W/m²).
- $h_k$: conductancia de contacto. Entre el sustrato y la mesa se usa 1000 W/m² °C. En la junta de 1 mm entre las dos mesas se usa 30 W/m² °C, que reúne la conducción a través del aire quieto (26) y la radiación entre los bordes (4).
- $T_1$ y $T_2$: temperaturas de las dos superficies enfrentadas (°C).

### 2.4 Respuesta estructural

Al calentarse, la mesa intenta dilatarse. Como la zona caliente está rodeada de material frío que se lo impide, aparecen esfuerzos. La dilatación libre de cada punto es:

```math
\boldsymbol{\varepsilon}^{th}=\alpha\,(T-T_{ref})\,\mathbf{I} \qquad (8)
```

- $\boldsymbol{\varepsilon}^{th}$: deformación térmica, sin unidad (milímetros de dilatación por milímetro de material).
- $\alpha$: coeficiente de dilatación térmica del acero, 1,17 × 10⁻⁵ °C⁻¹: cada metro se alarga 0,0117 mm por cada grado.
- $T$: temperatura del punto, tomada del análisis térmico (°C).
- $T_{ref}$: temperatura a la que la mesa no tiene dilatación, 25 °C.
- $\mathbf{I}$: matriz identidad. Indica que la dilatación es igual en las tres direcciones y que no distorsiona el material.

El esfuerzo proviene de la parte de la deformación que no es dilatación libre (ley de Hooke):

```math
\boldsymbol{\sigma}=\mathbf{D}\,(\boldsymbol{\varepsilon}-\boldsymbol{\varepsilon}^{th}) \qquad (9)
```

- $\boldsymbol{\sigma}$: esfuerzos en el punto (MPa), en todas las direcciones. No debe confundirse con la constante $\sigma$ de la ecuación (6).
- $\boldsymbol{\varepsilon}$: deformación total del punto, que se obtiene de los desplazamientos calculados. No debe confundirse con la emisividad.
- $\mathbf{D}$: matriz de rigidez del material. Se calcula con el módulo de elasticidad, 200 GPa, que mide la resistencia del acero a deformarse, y con el coeficiente de Poisson, 0,29, que mide cuánto se contrae hacia los lados al estirarse.

Para comparar esos esfuerzos con la resistencia del acero se reducen a un solo valor, el esfuerzo de von Mises:

```math
\sigma_{vM}=\sqrt{\frac{(\sigma_1-\sigma_2)^{2}+(\sigma_2-\sigma_3)^{2}+(\sigma_3-\sigma_1)^{2}}{2}} \qquad (10)
```

- $\sigma_{vM}$: esfuerzo de von Mises (MPa). Si es menor que el límite de fluencia, 250 MPa en el acero A36, la mesa recupera su forma al enfriarse.
- $\sigma_1$, $\sigma_2$ y $\sigma_3$: esfuerzos principales (MPa), es decir, los esfuerzos en las tres direcciones en las que el material solo se estira o se comprime, sin cortante.

En las partes 1 y 2 la mesa se analiza en régimen elástico lineal. Sus apoyos solo trabajan a compresión: la sostienen, pero no la retienen si se levanta. Eso vuelve no lineal el problema aunque el material sea lineal, porque la zona de contacto cambia durante el cálculo.

### 2.5 Hipótesis y simplificaciones

- En las partes 1 y 2 no se agrega metal: el calor del arco entra directamente al sustrato, igual que en el modelo de referencia.
- El contacto entre sustrato y mesa se mantiene cerrado, con conductancia uniforme.
- En las partes 1 y 2 la mesa se calcula en régimen elástico; la validez de esta hipótesis se comprueba con el esfuerzo máximo. En la parte 6 se incluye la deformación permanente del acero (sección 8.3).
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

Acero al carbono con propiedades dependientes de la temperatura según EN 1993-1-2 [3]: densidad de 7850 kg/m³, conductividad $k$ y entalpía $H$ con los valores indicados en la sección 2.1. Para el análisis estructural: módulo de elasticidad de 200 GPa, coeficiente de Poisson de 0,29 y coeficiente de dilatación de 1,17 × 10⁻⁵ °C⁻¹ con referencia a 25 °C. El material se define una sola vez en Engineering Data y lo comparten todos los sistemas.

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

La figura 1 muestra el modelo más completo, que se usa en la parte 6: las dos mesas con ranuras, el sustrato sobre la junta, los seis cordones y los cuatro sujetadores. Los modelos de dos mesas de las otras partes tienen la misma disposición, sin los sujetadores.

<div align="center">
<img alt="Geometría y malla del modelo completo en ANSYS Mechanical" src="Figuras/modelo-completo.png">
</div>

**Figura 1.** Geometría y malla del modelo completo en ANSYS Mechanical. En la geometría, el gris corresponde al acero A36 de las mesas y del sustrato, el naranja al metal depositado y el azul al acero de los sujetadores. Los colores de la malla solo distinguen los bloques en que se divide cada pieza.

## 4. Parte 1. Una mesa: verificación contra el modelo de referencia

### 4.1 Resultados térmicos

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-01-oscuro.png">
  <img alt="Tabla 1. Temperaturas en la mesa y el sustrato al terminar la sexta pasada" src="Figuras/tabla-01.png">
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
  <img alt="Tabla 3. Mesa bajo el peso de la pieza: cuánto baja y qué esfuerzo soporta" src="Figuras/tabla-03.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-04-oscuro.png">
  <img alt="Tabla 4. Mesa bajo el calor de la soldadura: esfuerzo de von Mises máximo. Se compara con el límite de fluencia del acero, 250 MPa" src="Figuras/tabla-04.png">
</picture>

</div>

El esfuerzo térmico, del orden de 200 MPa, es cien veces mayor que el debido al peso y queda por debajo del límite de fluencia del A36 (250 MPa), con un margen de 20 %. El modelo de referencia usa elementos de cáscara, que representan la mesa como una superficie, y entrega la deflexión del plano medio; el modelo sólido de ANSYS predice en ese plano un levantamiento de 0,0282 mm frente a 0,0276 mm (+2 %). En la cara superior el valor aumenta a 0,0390 mm porque se suma la dilatación de medio espesor.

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
  <img alt="Tabla 6. Dos mesas sobre sus niveladores: cuánto bajan y qué esfuerzo soportan" src="Figuras/tabla-06.png">
</picture>

</div>

El esfuerzo máximo se localiza en el borde de la junta, bajo el sustrato; fuera de la huella no pasa de 59,7 MPa. Es aproximadamente la mitad del obtenido con una sola mesa (114,6 frente a 201,3 MPa) porque el borde de la junta es libre y la zona de mayor temperatura puede dilatarse hacia la holgura.

### 5.3 Cierre de la junta

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-07-oscuro.png">
  <img alt="Tabla 7. Cierre de la holgura entre las mesas: el calor curva el borde de cada mesa hacia la otra" src="Figuras/tabla-07.png">
</picture>

</div>

Este es el resultado de diseño más relevante de la parte 2: con seis pasadas la holgura no se cierra, pero se consume el 80 %. El valor es conservador, porque las mesas se modelaron libres de dilatarse en su plano; la fricción en los niveladores reduce el cierre. Con secuencias más largas o mayor aporte de calor las mesas entrarían en contacto, lo que justifica verificar la holgura de montaje.

*(Limitación: el modelo térmico de esta parte usó mesas de 390 mm de ancho y el estructural 380 mm; la diferencia está en el borde de menor temperatura, alejado de la junta.)*

## 6. Partes 3 y 4. Cordones con metal de aporte


### 6.1 Planteamiento

En las partes 1 y 2 el calor del arco entra directamente al sustrato. En el proceso real el arco funde el alambre y cada pasada deja un cordón sobre el anterior, de modo que la pieza crece mientras se calienta. Para representarlo, los cordones se incluyen en la geometría desde el inicio y su malla se activa de forma progresiva detrás del arco (técnica de nacimiento y muerte de elementos, comandos `EKILL`, que desactiva elementos, y `EALIVE`, que los activa).

- **Geometría del cordón.** Seis capas apiladas de 150 mm de longitud, cada una dividida en doce tramos de 12,5 mm, con topología compartida con el sustrato (las dos piezas usan los mismos nodos en la cara que las une).
- **Sección del cordón.** Se calcula con la ecuación (11), que iguala el alambre que se funde con el metal que se deposita.
- **Activación.** En cada paso de tiempo se activan las columnas de la capa en curso que ya quedaron detrás del frente del elipsoide de Goldak. Los nodos del metal aún no depositado se mantienen a temperatura ambiente.
- **Fuente de calor.** El elipsoide se centra en la cara superior de la capa que se deposita y reparte la potencia entre esa capa y el metal que tiene debajo.
- **Pérdidas del cordón.** Las caras libres del metal depositado pierden calor por convección y radiación mediante elementos `SURF152` propios, que se desactivan cuando una capa nueva las cubre.
- **Control de interpase.** La temperatura se vigila en la cara superior de la última capa depositada.

El volumen de alambre que entra por segundo es igual al volumen de cordón que queda depositado, de donde resulta:

```math
A_c=\frac{\pi d^{2}}{4}\,\frac{v_a}{v} \qquad (11)
```

- $A_c$: sección transversal del cordón (mm²), es decir, el área que se ve al cortarlo de través.
- $\pi d^{2}/4$: sección del alambre (mm²).
- $d$: diámetro del alambre, 0,8 mm.
- $v_a$: velocidad de alimentación del alambre: 2,17, 3,26 o 7,50 m/min, según la corriente.
- $v$: velocidad de avance, 130 mm/min. Las dos velocidades deben estar en la misma unidad.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-08-oscuro.png">
  <img alt="Tabla 8. Casos con metal de aporte. En todos: alambre ER70S-6 de 0,8 mm, avance de 130 mm/min y gas de protección 75 % Ar + 25 % CO₂" src="Figuras/tabla-08.png">
</picture>

</div>

La velocidad de alambre se tomó de la tabla de procedimientos típicos del fabricante para ER70S-6 de 0,8 mm en transferencia por cortocircuito (el alambre toca la pieza y se funde en cada contacto), interpolada a cada corriente. La fuente de soldadura del laboratorio es una Furius Flex 255P de 250 A.

### 6.2 Verificación del modelo antes de resolver

Al dividir el sustrato en bloques alrededor del cordón, el método MultiZone (opción de ANSYS que divide la pieza en bloques regulares) aplicado a todos los cuerpos generó una malla con el número correcto de nodos y elementos, pero asoció de forma incorrecta las caras de uno de los bloques del sustrato. El contacto térmico con la mesa quedó aplicado en la cara superior de ese bloque y la convección en la inferior. El defecto no produce ningún error durante la solución y se detectó porque las dos mesas, que deben responder de forma simétrica, alcanzaban 184,5 °C y 129,3 °C.

Se adoptaron dos medidas:

1. **Mallado.** MultiZone se aplica solo a las mesas; el sustrato y los cordones se mallan con el método automático y divisiones impuestas en todas las aristas, lo que produce la misma malla estructurada de hexaedros (bloques de seis caras) con la asociación correcta.
2. **Comprobación automática.** Antes de resolver, la rutina escribe el archivo de entrada del solver y contabiliza los elementos de contacto bajo el sustrato (6000) y los de convección sobre él. Si los números no coinciden con los esperados, la simulación no se ejecuta.

Como verificación adicional, en cada simulación se comprueba que las dos mesas alcanzan la misma temperatura máxima.

### 6.3 Resultados: límite superior del rango (18 V y 60 A)

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-09-oscuro.png">
  <img alt="Tabla 9. Tiempo de espera entre pasadas y temperatura del cordón con tensión de 18 V y corriente de 60 A" src="Figuras/tabla-09.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-10-oscuro.png">
  <img alt="Tabla 10. Temperatura máxima que alcanza cada zona del modelo con tensión de 18 V y corriente de 60 A" src="Figuras/tabla-10.png">
</picture>

</div>

Con 864 W netos, menos de la mitad de la potencia de referencia, la mesa no supera 121 °C y los tiempos de espera entre pasadas van de 14 a 59 s. El tiempo de espera entre pasadas crece de forma aproximadamente lineal con el número de pasadas (aproximadamente 11 s por pasada), porque el sustrato acumula calor. La temperatura máxima del cordón aumenta de la primera a la sexta pasada por dos razones: cada capa se deposita sobre metal a mayor temperatura y a mayor distancia del sustrato, que absorbe el calor del cordón.

<div align="center">
<img alt="18 V y 60 A, cordones 1 a 3 en Mechanical: al inicio, a la mitad y al final de la pasada" src="Figuras/aporte-superior-detalle-cordones-1-3.png">
</div>

**Figura 2.** Temperatura en el sustrato y en el metal depositado durante los cordones 1 a 3 con 18 V y 60 A (ANSYS Mechanical, escala fija de 25 a 2100 °C). Cada cordón se muestra al inicio, a la mitad y al final de la pasada. El metal aparece a medida que se activan sus elementos detrás del arco.

<div align="center">
<img alt="18 V y 60 A, cordones 4 a 6 en Mechanical: al inicio, a la mitad y al final de la pasada" src="Figuras/aporte-superior-detalle-cordones-4-6.png">
</div>

**Figura 3.** Cordones 4 a 6 con 18 V y 60 A, con la misma escala. El metal depositado alcanza 2094 °C al terminar la sexta pasada.

<div align="center">
<img alt="18 V y 60 A, temperatura de las dos mesas durante los cordones 1 a 3" src="Figuras/aporte-superior-mesas-cordones-1-3.png">
</div>

**Figura 4.** Temperatura en las dos mesas durante los cordones 1 a 3 con 18 V y 60 A (escala propia de 25 a 200 °C). El máximo al terminar cada pasada es de 71,7 °C en el primer cordón, 95,2 °C en el segundo y 109,2 °C en el tercero.

<div align="center">
<img alt="18 V y 60 A, temperatura de las dos mesas durante los cordones 4 a 6" src="Figuras/aporte-superior-mesas-cordones-4-6.png">
</div>

**Figura 5.** Temperatura en las dos mesas durante los cordones 4 a 6 con 18 V y 60 A (escala propia de 25 a 200 °C). La zona de mayor temperatura está centrada bajo el sustrato; el máximo al terminar cada pasada es de 116,6 °C en el cuarto cordón, 119,8 °C en el quinto y 120,5 °C en el sexto.

<div align="center">

<img alt="Deposición de los seis cordones con 18 V y 60 A" src="Videos/aporte-superior-detalle.gif" width="720">

</div>

**Video 1.** Deposición de los seis cordones con 18 V y 60 A, vista del sustrato y los cordones (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos, con una imagen por segundo mientras el arco está encendido: [sustrato y cordones](Videos/aporte-superior-detalle.mp4?raw=true) · [las dos mesas](Videos/aporte-superior-mesas.mp4?raw=true) · [todo el conjunto](Videos/aporte-superior-conjunto.mp4?raw=true).

### 6.4 Resultados: parámetros de referencia (20 V y 128 A)

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-11-oscuro.png">
  <img alt="Tabla 11. Tiempo de espera entre pasadas con y sin metal de aporte. Tensión de 20 V y corriente de 128 A" src="Figuras/tabla-11.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-12-oscuro.png">
  <img alt="Tabla 12. Temperatura máxima que alcanza cada zona del modelo, con y sin metal de aporte. Tensión de 20 V y corriente de 128 A" src="Figuras/tabla-12.png">
</picture>

</div>

Todos los valores de la Tabla 12 son los máximos que Mechanical calcula en los nodos de la malla.

Al depositar el metal en lugar de calentar directamente el sustrato, la mesa alcanza una temperatura menor (180,5 °C frente a 212,7 °C) y la temperatura de la cara inferior del sustrato se reduce en 137 °C: el arco actúa cada vez más lejos del sustrato y una parte creciente del calor permanece en la pieza. Por la misma razón los tiempos de espera entre pasadas crecen con menor rapidez: a partir de la tercera pasada son menores que en el modelo sin metal de aporte, porque la pared depositada pierde calor por sus caras laterales. Las dos mesas responden de forma idéntica, como exige la simetría del modelo.

El máximo de 2913 °C en el cordón supera la temperatura de ebullición del acero y no es realista. Es una consecuencia conocida de los modelos de conducción pura con fuente de Goldak: toda la potencia se concentra en un volumen pequeño de metal recién activado y no se representan la convección del baño fundido ni la evaporación, que en el proceso real limitan esa temperatura. El máximo es local y no altera la temperatura de la mesa ni los tiempos de espera entre pasadas; se trata en la sección de limitaciones.

<div align="center">
<img alt="Vista de conjunto en Mechanical durante los cordones 1 a 3" src="Figuras/aporte-referencia-conjunto-cordones-1-3.png">
</div>

**Figura 6.** Temperatura en las dos mesas, el sustrato y el metal depositado durante los cordones 1 a 3 con 20 V y 128 A (ANSYS Mechanical, escala fija de 25 a 2100 °C). Con esta escala la mayor parte de la mesa está en el primer intervalo, de 25 a 100 °C.

<div align="center">
<img alt="Vista de conjunto en Mechanical durante los cordones 4 a 6" src="Figuras/aporte-referencia-conjunto-cordones-4-6.png">
</div>

**Figura 7.** Vista de conjunto durante los cordones 4 a 6 con 20 V y 128 A, con la misma escala. El calentamiento de las mesas se aprecia en las dos figuras siguientes, con escala propia.

<div align="center">
<img alt="20 V y 128 A, temperatura de las dos mesas durante los cordones 1 a 3" src="Figuras/aporte-referencia-mesas-cordones-1-3.png">
</div>

**Figura 8.** Temperatura en las dos mesas durante los cordones 1 a 3 con 20 V y 128 A (escala propia de 25 a 200 °C). La zona por encima de 30 °C cubre una parte creciente de la placa base.

<div align="center">
<img alt="20 V y 128 A, temperatura de las dos mesas durante los cordones 4 a 6" src="Figuras/aporte-referencia-mesas-cordones-4-6.png">
</div>

**Figura 9.** Temperatura en las dos mesas durante los cordones 4 a 6 con 20 V y 128 A (escala propia de 25 a 200 °C). El máximo al terminar cada pasada es de 177,5 °C en el cuarto cordón, 171,3 °C en el quinto y 164,2 °C en el sexto.

<div align="center">
<img alt="20 V y 128 A, cordones 1 a 3 en Mechanical: al inicio, a la mitad y al final de la pasada" src="Figuras/aporte-referencia-detalle-cordones-1-3.png">
</div>

**Figura 10.** Temperatura en el sustrato y en el metal depositado durante los cordones 1 a 3 con 20 V y 128 A (ANSYS Mechanical, escala fija de 25 a 2100 °C). Cada cordón se muestra al inicio, a la mitad y al final de la pasada, y cada capa se deposita en sentido contrario a la anterior.

<div align="center">
<img alt="20 V y 128 A, cordones 4 a 6 en Mechanical: al inicio, a la mitad y al final de la pasada" src="Figuras/aporte-referencia-detalle-cordones-4-6.png">
</div>

**Figura 11.** Cordones 4 a 6 con 20 V y 128 A, con la misma escala. Al comenzar cada pasada el sustrato supera 100 °C en la mayor parte de su superficie, y la zona entre 100 y 200 °C se extiende con cada capa.


<div align="center">

<img alt="Deposición de los seis cordones con 20 V y 128 A" src="Videos/aporte-referencia-detalle.gif" width="720">

</div>

**Video 2.** Deposición de los seis cordones con 20 V y 128 A, vista del sustrato y los cordones (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos, con una imagen por segundo mientras el arco está encendido: [sustrato y cordones](Videos/aporte-referencia-detalle.mp4?raw=true) · [las dos mesas](Videos/aporte-referencia-mesas.mp4?raw=true) · [todo el conjunto](Videos/aporte-referencia-conjunto.mp4?raw=true).

### 6.5 Resultados: límite inferior del rango (13 V y 40 A)

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-13-oscuro.png">
  <img alt="Tabla 13. Tiempo de espera entre pasadas y temperatura del cordón con tensión de 13 V y corriente de 40 A" src="Figuras/tabla-13.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-14-oscuro.png">
  <img alt="Tabla 14. Temperatura máxima que alcanza cada zona del modelo con tensión de 13 V y corriente de 40 A" src="Figuras/tabla-14.png">
</picture>

</div>

Con 416 W netos la secuencia completa dura 464 s, frente a 591 s con 864 W y 1189 s con 2048 W, porque la temperatura del cordón desciende a 120 °C en menos de 20 s después de cada pasada. Las dos mesas presentan el mismo resultado (87,9 °C), como exige la simetría del montaje, y la placa base no supera 90 °C en ningún instante.

La temperatura máxima calculada en el cordón no alcanza el intervalo de fusión del acero (1450 a 1520 °C en el modelo de material). Este valor no debe leerse como un criterio de fusión: el máximo nodal depende del tamaño de los elementos del cordón y de cómo se reparte la fuente de Goldak en ellos, y en el proceso real el metal llega fundido desde el alambre. Sí indica que, con la misma velocidad de avance, el límite inferior del rango transfiere al sustrato un aporte térmico reducido (192 J/mm frente a 399 J/mm con 18 V y 60 A y 945 J/mm con 20 V y 128 A), de modo que la unión entre capas dependería sobre todo del calor que trae el propio metal de aporte.

<div align="center">
<img alt="13 V y 40 A, cordones 1 a 3 en Mechanical" src="Figuras/aporte-inferior-detalle-cordones-1-3.png">
</div>

**Figura 12.** Temperatura en el sustrato y en el metal depositado durante los cordones 1 a 3 con 13 V y 40 A (ANSYS Mechanical, la misma escala de 25 a 2100 °C de los otros casos).

<div align="center">
<img alt="13 V y 40 A, cordones 4 a 6 en Mechanical" src="Figuras/aporte-inferior-detalle-cordones-4-6.png">
</div>

**Figura 13.** Cordones 4 a 6 con 13 V y 40 A, con la misma escala. La zona por encima de 100 °C se limita a una franja estrecha alrededor del cordón.

<div align="center">
<img alt="13 V y 40 A, temperatura de las dos mesas durante los cordones 1 a 3" src="Figuras/aporte-inferior-mesas-cordones-1-3.png">
</div>

**Figura 14.** Temperatura en las dos mesas durante los cordones 1 a 3 con 13 V y 40 A (escala propia de 25 a 200 °C). El máximo al terminar cada pasada es de 48,3 °C en el primer cordón, 61,3 °C en el segundo y 70,8 °C en el tercero.

<div align="center">
<img alt="13 V y 40 A, temperatura de las dos mesas durante los cordones 4 a 6" src="Figuras/aporte-inferior-mesas-cordones-4-6.png">
</div>

**Figura 15.** Temperatura en las dos mesas durante los cordones 4 a 6 con 13 V y 40 A (escala propia de 25 a 200 °C). El máximo de toda la secuencia es de 87,9 °C.



<div align="center">

<img alt="Deposición de los seis cordones con 13 V y 40 A" src="Videos/aporte-inferior-detalle.gif" width="720">

</div>

**Video 3.** Deposición de los seis cordones con 13 V y 40 A, vista del sustrato y los cordones (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos, con una imagen por segundo mientras el arco está encendido: [sustrato y cordones](Videos/aporte-inferior-detalle.mp4?raw=true) · [las dos mesas](Videos/aporte-inferior-mesas.mp4?raw=true) · [todo el conjunto](Videos/aporte-inferior-conjunto.mp4?raw=true).

### 6.6 Comparación de los tres casos

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-15-oscuro.png">
  <img alt="Tabla 15. Comparación de los tres casos con metal de aporte, ordenados por potencia. En todos: avance de 130 mm/min, seis cordones de 150 mm e interpase de 120 °C" src="Figuras/tabla-15.png">
</picture>

</div>

El tiempo con el arco encendido es el mismo en los tres casos (seis pasadas de 69,2 s), de modo que la duración de la secuencia queda determinada por el tiempo de espera entre pasadas: pasa de 48,4 s en total con 416 W a 773,8 s con 2048 W. La temperatura máxima de las mesas crece con la potencia, pero menos que en proporción: al multiplicar la potencia por 4,9, el calentamiento de la mesa sobre el ambiente pasa de 62,9 a 155,5 °C, un factor de 2,5, porque con mayor potencia los tiempos de espera entre pasadas son mayores y la mesa dispone de más tiempo para disipar calor.

### 6.7 Efecto del gas de protección

El gas de protección (75 % Ar + 25 % CO₂, 14 L/min por una boquilla de 15 mm) aísla del aire el metal fundido y estabiliza el arco. Esos efectos no forman parte de un modelo de conducción de calor: quedan representados solo por la eficiencia del arco, que se mantiene en 0,8. Lo que el modelo sí puede incorporar es el enfriamiento por convección forzada que produce el chorro sobre las superficies que barre.

- **Coeficiente de película.** Se estima con la correlación de Martin [4] para un chorro redondo que incide sobre una placa, ecuaciones (12) a (14). Con 14 L/min resulta de 20,7 W/m² °C en un radio de 37,5 mm alrededor del eje de la pistola; con 10 y 20 L/min, de 17,2 y 25,3 W/m² °C.
- **Aplicación en el modelo.** Mientras el arco está encendido, las superficies que quedan dentro de ese radio reciben el enfriamiento del gas además del natural. Sobre el sustrato se usa una segunda capa de elementos `SURF152` limitada a la franja que alcanza el chorro; sobre los cordones se modifica el coeficiente de las superficies que ya existen. Esta formulación mantiene el modelo por debajo del límite de tamaño de la licencia de estudiante.
- **Verificación.** Al iniciar la solución se comprueba que el coeficiente bajo el chorro sea el natural más el del gas (a 2000 °C, 623,1 y 643,8 W/m² °C). La simulación se comparó paso a paso con la de la sección 6.4, que usa la misma malla: mientras el arco está encendido el gas actúa sobre 1478 a 2156 superficies, y la temperatura del punto de control es entre 0,7 y 8,8 °C inferior a la obtenida sin gas en los 828 pasos con arco.

El cálculo parte del número de Reynolds, que compara la velocidad del chorro con la viscosidad del gas y describe el tipo de flujo:

```math
Re=\frac{V\,D_b}{\nu} \qquad (12)
```

- $Re$: número de Reynolds, sin unidad; aquí, 1180.
- $V$: velocidad del gas a la salida de la boquilla, 1,32 m/s con 14 L/min.
- $D_b$: diámetro interior de la boquilla, 15 mm.
- $\nu$: viscosidad cinemática de la mezcla a 25 °C y a la presión de Bogotá (74,7 kPa), 1,67 × 10⁻⁵ m²/s.

Con él se obtiene el número de Nusselt, que mide cuánto calor extrae el chorro frente al que se conduciría por el gas en reposo:

```math
Nu=2\,G\,Pr^{0.42}\,\sqrt{Re\,(1+0.005\,Re^{0.55})} \qquad (13)
```

- $Nu$: número de Nusselt promedio en la zona que barre el chorro, sin unidad; resulta 17,8.
- $Pr$: número de Prandtl, sin unidad; compara la facilidad del gas para transportar movimiento con su facilidad para transportar calor. Vale 0,72 en esta mezcla.
- $G$: factor geométrico, sin unidad; depende del radio de la zona enfriada (2,5 veces el diámetro de la boquilla) y de la distancia entre la boquilla y la placa (se toma 2 diámetros). Vale 0,267.

Por último, el coeficiente de película es:

```math
h_g=\frac{Nu\,k_g}{D_b} \qquad (14)
```

- $h_g$: coeficiente de película del chorro de gas (W/m² °C).
- $k_g$: conductividad térmica de la mezcla de gases, 0,0174 W/m °C.

La correlación se ajustó con ensayos de $Re$ igual o mayor que 2000. Aquí se aplica con un valor menor, de modo que $h_g$ es una estimación.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-16-oscuro.png">
  <img alt="Tabla 16. Tiempo de espera entre pasadas con y sin gas de protección. Tensión de 20 V y corriente de 128 A" src="Figuras/tabla-16.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-17-oscuro.png">
  <img alt="Tabla 17. Temperatura máxima que alcanza cada zona del modelo, con y sin gas de protección. Tensión de 20 V y corriente de 128 A" src="Figuras/tabla-17.png">
</picture>

</div>

Con el modelo adoptado, el gas de protección modifica de forma marginal el campo térmico: la temperatura máxima de las mesas disminuye 1,5 °C y la suma de los tiempos de espera entre pasadas se reduce en 15,6 s (2,0 %), de modo que el sexto cordón termina a los 1173,6 s en lugar de 1189,2 s. Tras 1800 s de enfriamiento la diferencia en las mesas es inferior a 0,2 °C. El resultado es coherente con los órdenes de magnitud: el coeficiente del chorro (20,7 W/m² °C) es pequeño frente a la pérdida natural por convección y radiación de las superficies a alta temperatura (623 W/m² °C a 2000 °C), y solo actúa en un radio de 37,5 mm mientras el arco está encendido. Las dos mesas responden de forma idéntica.

El efecto calculado corresponde únicamente al enfriamiento por convección del chorro. No se resolvieron otros caudales ni los casos de 13 V y 40 A y de 18 V y 60 A con gas.

<div align="center">
<img alt="20 V y 128 A con gas de protección, cordones 1 a 3 en Mechanical: al inicio, a la mitad y al final de la pasada" src="Figuras/aporte-gas-detalle-cordones-1-3.png">
</div>

**Figura 16.** Temperatura en el sustrato y en el metal depositado durante los cordones 1 a 3 con gas de protección (ANSYS Mechanical, escala fija de 25 a 2100 °C).

<div align="center">
<img alt="20 V y 128 A con gas de protección, cordones 4 a 6 en Mechanical: al inicio, a la mitad y al final de la pasada" src="Figuras/aporte-gas-detalle-cordones-4-6.png">
</div>

**Figura 17.** Temperatura en el sustrato y en el metal depositado durante los cordones 4 a 6 con gas de protección (ANSYS Mechanical, escala fija de 25 a 2100 °C). La distribución es prácticamente la misma que sin gas (Figura 11).

<div align="center">
<img alt="20 V y 128 A con gas de protección, temperatura de las dos mesas durante los cordones 1 a 3" src="Figuras/aporte-gas-mesas-cordones-1-3.png">
</div>

**Figura 18.** Temperatura en las dos mesas durante los cordones 1 a 3 con gas de protección (escala propia de 25 a 200 °C). El máximo al terminar cada pasada es de 127,5 °C en el primer cordón, 168,8 °C en el segundo y 178,5 °C en el tercero.

<div align="center">
<img alt="20 V y 128 A con gas de protección, temperatura de las dos mesas durante los cordones 4 a 6" src="Figuras/aporte-gas-mesas-cordones-4-6.png">
</div>

**Figura 19.** Temperatura en las dos mesas durante los cordones 4 a 6 con gas de protección (escala propia de 25 a 200 °C). El máximo al terminar cada pasada es de 176,2 °C en el cuarto cordón, 170,1 °C en el quinto y 163,1 °C en el sexto.

<div align="center">

<img alt="Deposición de los seis cordones con 20 V y 128 A y gas de protección" src="Videos/aporte-gas-detalle.gif" width="720">

</div>

**Video 4.** Deposición de los seis cordones con 20 V y 128 A y gas de protección, vista del sustrato y los cordones (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos, con una imagen por segundo mientras el arco está encendido: [sustrato y cordones](Videos/aporte-gas-detalle.mp4?raw=true) · [las dos mesas](Videos/aporte-gas-mesas.mp4?raw=true) · [todo el conjunto](Videos/aporte-gas-conjunto.mp4?raw=true).

### 6.8 Zona fundida del sustrato y dilución

El modelo permite estimar qué parte del sustrato se funde bajo el primer cordón. Para ello se obtuvo en Mechanical la temperatura máxima que alcanza cada punto del sustrato durante toda la secuencia (resultado de temperatura con la opción *Maximum Over Time*) y se midió la zona que supera el intervalo de fusión del modelo de material: 1450 °C (solidus) y 1520 °C (liquidus). En cada sección transversal la dilución se calcula con el área fundida del sustrato y la sección del cordón:

```math
D=\frac{A_s}{A_s+A_c}\times 100 \qquad (15)
```

- $D$: dilución (%), la parte del metal fundido que proviene del sustrato.
- $A_s$: área del sustrato que se funde, medida en la sección transversal (mm²).
- $A_c$: sección transversal del cordón (mm²), de la ecuación (11).

Los valores de la tabla son el promedio del tramo central del cordón, sin los 15 mm iniciales ni los 15 mm finales, y cada intervalo va del criterio de liquidus al de solidus.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-18-oscuro.png">
  <img alt="Tabla 18. Zona fundida del sustrato bajo el primer cordón y dilución estimada. Los intervalos van del valor a 1520 °C (acero totalmente líquido) al valor a 1450 °C (inicio de la fusión)" src="Figuras/tabla-18.png">
</picture>

</div>

Con 20 V y 128 A el sustrato se funde en una franja de 5 a 6 mm de ancho, más angosta que el cordón (10 mm), y de aproximadamente 1 mm de profundidad, lo que corresponde a una dilución de 9 a 13 %. El gas de protección no cambia este resultado. Con 13 V y 40 A y con 18 V y 60 A el sustrato no alcanza el solidus: su temperatura máxima se sitúa 884 °C y 252 °C por debajo, de modo que el modelo no predice fusión del sustrato en el rango de operación de 13 a 18 V.

<div align="center">
<img alt="Temperatura máxima alcanzada en el sustrato: vista en planta y corte transversal para 13 V y 40 A, 18 V y 60 A, y 20 V y 128 A" src="Figuras/aporte-zona-fundida-tres-casos.png">
</div>

**Figura 20.** Temperatura máxima alcanzada en el sustrato durante toda la secuencia (ANSYS Mechanical, resultado *Maximum Over Time*): vista en planta y corte transversal a la mitad del cordón. Las bandas por encima de 1450 °C marcan la zona fundida, que solo aparece con 20 V y 128 A.

Estos valores son una estimación y deben leerse como orden de magnitud. La profundidad fundida es menor que el tamaño de un elemento del sustrato (1,59 mm en espesor y 2,5 mm en planta), de modo que resulta de interpolar entre dos capas de nodos. Además, el modelo es de conducción: no representa el impacto de las gotas ni la convección del baño fundido, que en el proceso real aumentan la penetración. Para usar la dilución como dato de diseño hay que calibrar la fuente de calor contra la macrografía de un cordón real.

## 7. Parte 5. Mesas con ranuras de sujeción

### 7.1 Planteamiento

Las mesas de la máquina tienen ranuras pasantes en las que se fijan los sujetadores del sustrato. Cada mesa tiene 12 ranuras de 130 mm de largo y 10 mm de ancho, paralelas a la junta y dispuestas en tres filas de cuatro; la fila más próxima queda a 18 mm del borde del sustrato. Las partes anteriores se resolvieron con mesas macizas. En esta parte se repiten los tres casos de la sección 6 (los mismos parámetros del arco, la misma secuencia de seis pasadas y la misma temperatura de interpase, sin gas de protección) con las ranuras incluidas en la geometría, para determinar cuánto modifican las temperaturas y los tiempos de espera entre pasadas. Los sujetadores se incorporan en la parte 6.

Las ranuras atraviesan todo el espesor de la mesa. Sus paredes pierden calor por convección natural y radiación, con los mismos coeficientes de la cara inferior de la mesa. La malla conserva el tamaño de elemento de la sección 6: 105 519 nodos y 85 264 elementos sólidos con el cordón de 10 mm de ancho, y 104 055 nodos y 83 824 elementos sólidos con el de 5 mm.

### 7.2 Resultados

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-19-oscuro.png">
  <img alt="Tabla 19. Efecto de las ranuras de las mesas con tensión de 13 V y corriente de 40 A (416 W netos)" src="Figuras/tabla-19.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-20-oscuro.png">
  <img alt="Tabla 20. Efecto de las ranuras de las mesas con tensión de 18 V y corriente de 60 A (864 W netos)" src="Figuras/tabla-20.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-21-oscuro.png">
  <img alt="Tabla 21. Efecto de las ranuras de las mesas con tensión de 20 V y corriente de 128 A (2048 W netos)" src="Figuras/tabla-21.png">
</picture>

</div>

Las temperaturas máximas prácticamente no cambian. En el sustrato y en los cordones la diferencia es inferior a 1 °C en los tres casos, y en las mesas es de 0,6 a 1,4 °C. La razón es la posición de las ranuras: quedan fuera de la zona de apoyo del sustrato, de modo que el calor entra a la mesa por la misma superficie y el máximo se produce en la misma zona, bajo el cordón.

El efecto de las ranuras aparece en el enfriamiento. Cada ranura interrumpe el camino por el que el calor se reparte hacia el resto de la mesa, y la zona situada bajo el sustrato tarda más en enfriarse: al cabo de 1800 s de enfriamiento final, la temperatura máxima de las mesas es entre 1,4 y 3,9 °C mayor que con mesas macizas. Como cada pasada se inicia cuando el cordón desciende a 120 °C, ese enfriamiento más lento alarga los tiempos de espera entre pasadas. El aumento crece con la potencia del arco: 0,2 s (0,4 %) con 416 W, 2,4 s (1,4 %) con 864 W y 53,1 s (6,9 %) con 2048 W. Con 20 V y 128 A, el tiempo de espera después de la quinta pasada pasa de 225,1 a 248,6 s.

<div align="center">
<img alt="20 V y 128 A, temperatura de las dos mesas con ranuras durante los cordones 1 a 3" src="Figuras/ranuras-referencia-mesas-cordones-1-3.png">
</div>

**Figura 21.** Temperatura en las dos mesas con ranuras durante los cordones 1 a 3 con 20 V y 128 A (ANSYS Mechanical, escala de 25 a 200 °C). El máximo al terminar cada pasada es de 128,3 °C en el primer cordón, 170,3 °C en el segundo y 180,7 °C en el tercero.

<div align="center">
<img alt="20 V y 128 A, temperatura de las dos mesas con ranuras durante los cordones 4 a 6" src="Figuras/ranuras-referencia-mesas-cordones-4-6.png">
</div>

**Figura 22.** Temperatura en las dos mesas con ranuras durante los cordones 4 a 6 con 20 V y 128 A. El máximo de toda la secuencia es de 181,5 °C. La zona caliente rodea la primera fila de ranuras: el calor solo pasa hacia el resto de la mesa por el material que queda entre ellas.

<div align="center">
<img alt="18 V y 60 A, temperatura de las dos mesas con ranuras durante los cordones 4 a 6" src="Figuras/ranuras-superior-mesas-cordones-4-6.png">
</div>

**Figura 23.** Temperatura en las dos mesas con ranuras durante los cordones 4 a 6 con 18 V y 60 A (la misma escala de 25 a 200 °C). El máximo de toda la secuencia es de 122,0 °C.

<div align="center">
<img alt="13 V y 40 A, temperatura de las dos mesas con ranuras durante los cordones 4 a 6" src="Figuras/ranuras-inferior-mesas-cordones-4-6.png">
</div>

**Figura 24.** Temperatura en las dos mesas con ranuras durante los cordones 4 a 6 con 13 V y 40 A (la misma escala de 25 a 200 °C). El máximo de toda la secuencia es de 88,5 °C.

En consecuencia, las ranuras no modifican la exigencia térmica sobre la mesa, pero sí la duración del proceso cuando el aporte térmico es alto: con los parámetros de referencia, la secuencia de seis pasadas termina 53,1 s más tarde.

<div align="center">

<img alt="Temperatura de las dos mesas con ranuras durante la deposición de los seis cordones con 20 V y 128 A" src="Videos/ranuras-referencia-mesas.gif" width="720">

</div>

**Video 5.** Temperatura de las dos mesas con ranuras durante la deposición de los seis cordones con 20 V y 128 A (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos, con una imagen por segundo mientras el arco está encendido. 20 V y 128 A: [las dos mesas](Videos/ranuras-referencia-mesas.mp4?raw=true), [sustrato y cordones](Videos/ranuras-referencia-detalle.mp4?raw=true), [todo el conjunto](Videos/ranuras-referencia-conjunto.mp4?raw=true); 18 V y 60 A: [las dos mesas](Videos/ranuras-superior-mesas.mp4?raw=true), [sustrato y cordones](Videos/ranuras-superior-detalle.mp4?raw=true), [todo el conjunto](Videos/ranuras-superior-conjunto.mp4?raw=true); 13 V y 40 A: [las dos mesas](Videos/ranuras-inferior-mesas.mp4?raw=true), [sustrato y cordones](Videos/ranuras-inferior-detalle.mp4?raw=true), [todo el conjunto](Videos/ranuras-inferior-conjunto.mp4?raw=true).

## 8. Parte 6. Esfuerzos durante el proceso y esfuerzos residuales

### 8.1 Planteamiento

El metal depositado llega casi líquido y se contrae al enfriarse. El sustrato, más frío y sujeto a las mesas, le impide contraerse libremente, y de esa oposición nacen los esfuerzos. Una parte permanece en la pieza después de soltarla: son los esfuerzos residuales, que la curvan y se suman a las cargas que reciba en servicio.

En esta parte se calculan los esfuerzos de todo el conjunto: las dos mesas con ranuras, el sustrato, los seis cordones y los cuatro sujetadores. Se usa la condición de 18 V y 60 A con avance de 130 mm/min. El cálculo está encadenado: las temperaturas son las de la sección 7, y el modelo estructural las lee nodo por nodo en cada instante. Cada sujetador toma en cada instante la temperatura del sustrato en el punto en que lo toca. La secuencia tiene tres etapas:

1. **Apriete.** Se aprietan los cuatro tornillos con todas las piezas a 25 °C.
2. **Proceso.** Se depositan los seis cordones, con sus esperas, y el conjunto se enfría hasta 25 °C con los sujetadores apretados.
3. **Liberación.** Se aflojan los tornillos. El esfuerzo que conserva la pieza suelta es el residual.

### 8.2 Sujetadores

Cada sujetador es una brida: una barra que pisa el borde del sustrato con la punta, descansa por detrás en un apoyo inclinado y se aprieta con un tornillo que atraviesa la ranura de la mesa. Las medidas de la brida y del apoyo provienen del modelo CAD de la máquina. Hay dos sujetadores por mesa, cerca de las esquinas del sustrato.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-22-oscuro.png">
  <img alt="Tabla 22. Datos de los sujetadores" src="Figuras/tabla-22.png">
</picture>

</div>

La fuerza del tornillo se obtiene del par de apriete:

```math
F=\frac{M}{K\,d_t} \qquad (16)
```

- $F$: fuerza de tracción del tornillo, 12 500 N.
- $M$: par de apriete, 20 N m, valor adoptado para este modelo y habitual en un tornillo M8.
- $K$: factor de apriete, sin unidad; 0,2 para una rosca sin lubricar. Reúne la fricción de la rosca y de la tuerca.
- $d_t$: diámetro del tornillo, 0,008 m.

El número, la posición, las medidas y el apriete de los sujetadores están en un solo archivo de datos. Para usar otro tornillo basta con cambiar allí dos valores, el tamaño y el par de apriete: el modelo ajusta la tuerca y las arandelas, calcula la fuerza con la ecuación (16) y repite el análisis con las mismas temperaturas.

<div align="center">
<img alt="Los cuatro sujetadores en Mechanical, antes de soldar y al final del quinto cordón" src="Figuras/esfuerzos-sujetadores.png">
</div>

**Figura 25.** Los cuatro sujetadores en ANSYS Mechanical: brida, apoyo trasero, tornillo, tuercas y arandelas. El color es el esfuerzo de von Mises. El máximo está en los tornillos: 535,8 MPa al apretar y 565,2 MPa al final del quinto cordón.

### 8.3 Comportamiento del material

En la sección 2.4 la mesa se calculó como un material elástico, que recupera su forma al retirar la carga. Aquí no basta: cerca del cordón el acero caliente pierde resistencia y se deforma de manera permanente. Esa deformación, llamada plástica, es la causa de los esfuerzos residuales. La ley de Hooke, ecuación (9), se completa con ella:

```math
\boldsymbol{\sigma}=\mathbf{D}\,(\boldsymbol{\varepsilon}-\boldsymbol{\varepsilon}^{th}-\boldsymbol{\varepsilon}^{p}) \qquad (17)
```

- $\boldsymbol{\sigma}$: esfuerzos en el punto (MPa).
- $\mathbf{D}$: matriz de rigidez del material, calculada con el módulo de elasticidad a la temperatura del punto (tabla 23) y con el coeficiente de Poisson, 0,29.
- $\boldsymbol{\varepsilon}$: deformación total del punto, sin unidad, obtenida de los desplazamientos.
- $\boldsymbol{\varepsilon}^{th}$: deformación térmica, sin unidad, definida en la ecuación (18).
- $\boldsymbol{\varepsilon}^{p}$: deformación plástica, sin unidad. Es la parte que no se recupera al retirar la carga.

La deformación térmica se mide desde la temperatura a la que cada material empieza a trabajar en la pieza:

```math
\boldsymbol{\varepsilon}^{th}=\left[\,e(T)-e(T_0)\,\right]\,\mathbf{I} \qquad (18)
```

- $e(T)$: alargamiento del acero por unidad de longitud al calentarlo desde 20 °C hasta la temperatura $T$, sin unidad. Se toma de la norma EN 1993-1-2 [3]: 0,0052 a 400 °C y 0,0110 a 800 °C.
- $T$: temperatura del punto, tomada del análisis térmico (°C).
- $T_0$: temperatura sin dilatación. Es de 25 °C en las mesas, el sustrato y los sujetadores, y de 1200 °C en los cordones, porque el metal depositado empieza a oponerse a la deformación cuando ya ha solidificado. Por eso el cordón frío queda estirado: se ha contraído desde 1200 °C.
- $\mathbf{I}$: matriz identidad; la dilatación es igual en las tres direcciones.

El acero empieza a deformarse de manera permanente cuando su esfuerzo de von Mises alcanza el límite de fluencia de esa temperatura:

```math
\sigma_{vM}(\boldsymbol{\sigma}-\boldsymbol{\beta})=f_y(T) \qquad (19)
```

- $\sigma_{vM}$: esfuerzo de von Mises (MPa), calculado como en la ecuación (10).
- $\boldsymbol{\beta}$: desplazamiento del límite de fluencia (MPa). Vale cero en el material nuevo y cambia a medida que el acero se deforma; representa que, después de estirarse, el acero cede antes al comprimirlo. Es el endurecimiento cinemático.
- $f_y(T)$: límite de fluencia a la temperatura del punto (MPa), en la tabla 23.

Después de la fluencia, el esfuerzo sigue aumentando con una pendiente del 1 % del módulo de elasticidad.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-23-oscuro.png">
  <img alt="Tabla 23. Propiedades mecánicas del acero según la temperatura, con los factores de reducción de EN 1993-1-2 [3]" src="Figuras/tabla-23.png">
</picture>

</div>

Por encima de 1000 °C las propiedades se mantienen constantes: el metal está tan blando que no aporta resistencia, y valores menores deforman los elementos sin modificar el resultado. Las bridas y los tornillos son de acero tratado, con fluencia de 640 MPa en los tornillos (clase 8.8), y se calculan en régimen elástico.

### 8.4 Modelo estructural

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-24-oscuro.png">
  <img alt="Tabla 24. Modelo estructural del conjunto" src="Figuras/tabla-24.png">
</picture>

</div>

Los archivos de comandos ([apriete](Modelo/esfuerzos-apriete.inp), [proceso](Modelo/esfuerzos-proceso.inp) y [liberación](Modelo/esfuerzos-liberacion.inp)) leen la temperatura de cada nodo en el instante correspondiente, activan el metal depositado hasta ese momento y resuelven el equilibrio. El cálculo completo tardó 12 horas.

### 8.5 Esfuerzos y deformación durante el proceso

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-25-oscuro.png">
  <img alt="Tabla 25. Esfuerzo máximo de von Mises en cada pieza durante el proceso" src="Figuras/tabla-25.png">
</picture>

</div>

<div align="center">
<img alt="Esfuerzo de von Mises en todo el conjunto durante los cordones 1, 3 y 6" src="Figuras/esfuerzos-conjunto.png">
</div>

**Figura 26.** Esfuerzo de von Mises en todo el conjunto durante los cordones 1, 3 y 6 (ANSYS Mechanical, escala de 0 a 570 MPa). Hay dos zonas con esfuerzos altos: los sujetadores, cargados desde el apriete, y el cordón, que se carga a medida que se enfría.

En el punto donde está el arco el esfuerzo es casi nulo, porque el metal caliente no opone resistencia. Detrás, el cordón se enfría, intenta contraerse y el sustrato se lo impide: en pocos segundos supera su límite de fluencia, 400 MPa, y queda estirado de manera permanente. Cada cordón nuevo calienta a los anteriores y alivia una parte de su esfuerzo, que se recupera en la espera siguiente.

<div align="center">
<img alt="Esfuerzo de von Mises en el sustrato y el metal depositado durante los cordones 1 a 3" src="Figuras/esfuerzos-detalle-cordones-1-3.png">
</div>

**Figura 27.** Esfuerzo de von Mises en el sustrato y en el metal depositado durante los cordones 1 a 3. La zona azul sobre el cordón marca la posición del arco, donde el metal todavía no tiene resistencia.

<div align="center">
<img alt="Esfuerzo de von Mises en el sustrato y el metal depositado durante los cordones 4 a 6" src="Figuras/esfuerzos-detalle-cordones-4-6.png">
</div>

**Figura 28.** Esfuerzo de von Mises durante los cordones 4 a 6, con la misma escala. El máximo en los cordones llega a 468,7 MPa al final del sexto.

En las mesas el esfuerzo depende sobre todo de los sujetadores. Con el apriete de 12 500 N el borde de las ranuras alcanza los 250 MPa en los que el acero A36 empieza a deformarse de manera permanente, y el calor de la soldadura solo añade 12 MPa. La zona afectada es pequeña: a pocos centímetros del tornillo el esfuerzo es menor de 75 MPa. Reducir el apriete o repartir la fuerza con una arandela más grande disminuiría ese esfuerzo.

<div align="center">
<img alt="Esfuerzo de von Mises en las dos mesas durante los cordones 1, 3 y 6" src="Figuras/esfuerzos-mesas.png">
</div>

**Figura 29.** Esfuerzo de von Mises en las dos mesas durante los cordones 1, 3 y 6 (escala propia, de 0 a 270 MPa). El mapa casi no cambia entre cordones, porque lo domina el apriete.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-26-oscuro.png">
  <img alt="Tabla 26. Desplazamiento vertical de las mesas, medido desde su posición inicial" src="Figuras/tabla-26.png">
</picture>

</div>

Los sujetadores unen el sustrato con las mesas, que son más delgadas, y las obligan a curvarse con él. El apriete mueve las mesas unos 0,3 mm y el calor aumenta ese movimiento hasta 0,82 mm, un tercio de la altura de una capa (2,52 mm). Como los niveladores sostienen las mesas pero no las retienen, los extremos de la junta se levantan.

<div align="center">
<img alt="Desplazamiento vertical de las dos mesas en cuatro instantes" src="Figuras/deflexion-mesas-sujetadores.png">
</div>

**Figura 30.** Desplazamiento vertical de las dos mesas en cuatro instantes. La deformación está dibujada 50 veces más grande para que se aprecie.

<div align="center">

<img alt="Esfuerzo de von Mises en el sustrato y los cordones durante la deposición, el enfriamiento y la liberación" src="Videos/esfuerzos-detalle.gif" width="720">

</div>

**Video 6.** Esfuerzo de von Mises en el sustrato y los cordones durante la deposición, el enfriamiento y la liberación de la pieza, con 18 V y 60 A (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos: [sustrato y cordones](Videos/esfuerzos-detalle.mp4?raw=true) · [las dos mesas](Videos/esfuerzos-mesas.mp4?raw=true) · [todo el conjunto](Videos/esfuerzos-conjunto.mp4?raw=true).

### 8.6 Esfuerzos residuales

Al aflojar los tornillos la pieza queda libre y solo conserva los esfuerzos que se equilibran dentro de ella.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-27-oscuro.png">
  <img alt="Tabla 27. Esfuerzo máximo de von Mises con todo a 25 °C, antes y después de soltar los sujetadores" src="Figuras/tabla-27.png">
</picture>

</div>

Las mesas y los tornillos se descargan casi por completo. Los cordones conservan el 93 % de su esfuerzo máximo: ese esfuerzo no depende de los sujetadores, sino de la contracción del metal depositado contra el sustrato.

<div align="center">
<img alt="Esfuerzo de von Mises en todo el conjunto antes y después de soltar los sujetadores" src="Figuras/residual-conjunto.png">
</div>

**Figura 31.** Esfuerzo de von Mises en todo el conjunto con las piezas a 25 °C, antes y después de soltar los sujetadores (escala de 0 a 570 MPa). Al soltarlos, el esfuerzo de las mesas casi desaparece y el de la pieza se mantiene.

La tabla 28 muestra el esfuerzo en la dirección del cordón, que es el dominante, en la sección situada a la mitad de su longitud.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-28-oscuro.png">
  <img alt="Tabla 28. Esfuerzo en la dirección del cordón, a la mitad de su longitud y con todo a 25 °C. Positivo, tracción; negativo, compresión" src="Figuras/tabla-28.png">
</picture>

</div>

Los cordones y el acero que está justo debajo quedan en tracción, y el resto de la cara superior del sustrato, en compresión. Las dos zonas se equilibran: el cordón tira del sustrato y el sustrato se resiste. En los cordones la tracción residual es el 79 % del límite de fluencia del metal depositado. Perpendicular al cordón el esfuerzo es mucho menor, salvo en los extremos del primer cordón y en la cara inferior del sustrato, donde llega a 255 MPa.

<div align="center">
<img alt="Esfuerzos de von Mises, longitudinal y transversal en la pieza fría" src="Figuras/residual-esfuerzos.png">
</div>

**Figura 32.** Esfuerzos en la pieza fría. Arriba, esfuerzo de von Mises antes y después de soltar los sujetadores. Abajo, esfuerzo residual en la dirección del cordón y en la dirección perpendicular; los valores positivos son de tracción. Las marcas de máximo y mínimo corresponden a las esquinas del extremo de los cordones, donde el valor depende del tamaño de los elementos.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-29-oscuro.png">
  <img alt="Tabla 29. Desplazamiento vertical del sustrato a lo largo de la línea del cordón, en la cara inferior" src="Figuras/tabla-29.png">
</picture>

</div>

La contracción de los cordones curva el sustrato a lo largo: los extremos quedan 0,47 mm más altos que el centro en una longitud de 250 mm. Los sujetadores contienen una parte de esa curvatura mientras la pieza está sujeta (0,35 mm), y la pieza recupera el resto al soltarla.

<div align="center">
<img alt="Desplazamiento vertical del sustrato antes y después de soltar los sujetadores" src="Figuras/residual-desplazamiento.png">
</div>

**Figura 33.** Desplazamiento vertical del sustrato frío, antes y después de soltar los sujetadores. La deformación está dibujada 50 veces más grande.

En resumen, con 18 V y 60 A y cuatro sujetadores apretados a 20 N m, la pieza termina con una tracción residual de unos 314 MPa en los cordones y con una curvatura de 0,47 mm. Las mesas no quedan con esfuerzos importantes, pero el apriete las lleva hasta el límite de fluencia en el borde de las ranuras, de modo que su exigencia mecánica la definen los sujetadores y no el calor de la soldadura.

## 9. Parte 7. Variables del proceso

### 9.1 Variables y su representación en el modelo

Las variables del proceso se agrupan en las que definen el arco y el alambre, las de temperatura y gas, las de la geometría y las que el modelo no incluye. Cada tabla indica qué es cada variable, el valor usado en este trabajo y la forma en que entra en el modelo.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-30-oscuro.png">
  <img alt="Tabla 30. Variables del arco y del alambre" src="Figuras/tabla-30.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-31-oscuro.png">
  <img alt="Tabla 31. Variables de temperatura y del gas de protección" src="Figuras/tabla-31.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-32-oscuro.png">
  <img alt="Tabla 32. Variables de la pieza, el sustrato y las mesas" src="Figuras/tabla-32.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-33-oscuro.png">
  <img alt="Tabla 33. Variables que no se incluyeron" src="Figuras/tabla-33.png">
</picture>

</div>

El modelo es térmico y estructural: no representa la estabilidad del arco ni la porosidad, y la dilución solo se estima a partir de la zona fundida del sustrato (sección 6.8). Por tanto, no predice por sí solo la calidad del cordón.

El intervalo de bajo aporte térmico (13 V y 40 A) es el que el Grupo de Investigación en Soldadura y Ensayos No Destructivos emplea para depositar capas de sacrificio, que permiten retirar la pieza del sustrato sin mecanizado [5]. Ese método corresponde a otra investigación y no se analiza en este informe.

### 9.2 Tensión y corriente del arco

La tensión y la corriente determinan la potencia del arco. Las tres condiciones de soldadura de las secciones 6 y 7 cubren el intervalo de 416 a 2048 W netos con la misma velocidad de avance, de modo que sus resultados muestran el efecto de esas dos variables.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-34-oscuro.png">
  <img alt="Tabla 34. Efecto de la tensión y de la corriente del arco. En los tres casos: avance de 130 mm/min y mesas con ranuras" src="Figuras/tabla-34.png">
</picture>

</div>

Al aumentar la potencia aumentan todas las temperaturas, pero el efecto más marcado está en la duración del proceso. Entre 416 y 2048 W, la temperatura máxima de las mesas pasa de 88,5 a 181,5 °C y la suma de los tiempos de espera entre pasadas pasa de 48,6 a 826,9 s: el cordón tarda cada vez más en enfriarse hasta la temperatura de interpase, y con 20 V y 128 A el tiempo de espera es dos tercios de la duración total de la secuencia.

### 9.3 Velocidad de avance

La condición de 18 V y 60 A se resolvió de nuevo con un avance de 180 mm/min, que es la velocidad que se ha empleado en el equipo, y con las mesas con ranuras. La potencia del arco, la velocidad del alambre, la temperatura de interpase y la malla son las de la simulación con 130 mm/min (sección 7). Como la velocidad del alambre no cambia, a mayor avance se deposita menos metal por milímetro: la sección del cordón pasa de 12,6 a 9,1 mm² y la altura de cada capa, de 2,52 a 1,82 mm.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-35-oscuro.png">
  <img alt="Tabla 35. Efecto de la velocidad de avance. En los dos casos: tensión de 18 V, corriente de 60 A y mesas con ranuras" src="Figuras/tabla-35.png">
</picture>

</div>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/tabla-36-oscuro.png">
  <img alt="Tabla 36. Tiempo de espera después de cada pasada con las dos velocidades de avance" src="Figuras/tabla-36.png">
</picture>

</div>

Con el mismo arco, al avanzar más rápido entra menos energía por milímetro de cordón (288 J/mm frente a 399 J/mm). Todas las temperaturas disminuyen: la máxima de las mesas baja 7,2 °C y la máxima del sustrato, 167 °C. El cordón llega antes a la temperatura de interpase y los tiempos de espera entre pasadas se reducen 36,6 %. La secuencia de seis pasadas termina 180,6 s antes, de los cuales 115,4 s corresponden al menor tiempo de arco y 65,2 s a los menores tiempos de espera.

Esa reducción no equivale a una mayor productividad. Con 180 mm/min cada capa es más delgada y la pared de seis capas mide 10,9 mm de alto, en lugar de 15,1 mm. El volumen de metal depositado por unidad de tiempo es prácticamente el mismo en los dos casos: 19,8 mm³/s con 180 mm/min y 19,1 mm³/s con 130 mm/min. El avance mayor reduce la exigencia térmica sobre el sustrato y las mesas, y a cambio requiere más pasadas para alcanzar la misma altura de pieza.

<div align="center">
<img alt="18 V y 60 A con avance de 180 mm/min, cordones 1 a 3 en Mechanical" src="Figuras/velocidad-180-detalle-cordones-1-3.png">
</div>

**Figura 34.** Temperatura en el sustrato y en el metal depositado durante los cordones 1 a 3 con 18 V, 60 A y avance de 180 mm/min (ANSYS Mechanical, escala de 25 a 2100 °C). Cada pasada dura 50 s.

<div align="center">
<img alt="18 V y 60 A con avance de 180 mm/min, cordones 4 a 6 en Mechanical" src="Figuras/velocidad-180-detalle-cordones-4-6.png">
</div>

**Figura 35.** Cordones 4 a 6 con 18 V, 60 A y avance de 180 mm/min, con la misma escala. Al terminar la sexta pasada el metal depositado alcanza 1686 °C, frente a 2095 °C con 130 mm/min.

<div align="center">
<img alt="18 V y 60 A con avance de 180 mm/min, temperatura de las dos mesas con ranuras durante los cordones 4 a 6" src="Figuras/velocidad-180-mesas-cordones-4-6.png">
</div>

**Figura 36.** Temperatura en las dos mesas con ranuras durante los cordones 4 a 6 con 18 V, 60 A y avance de 180 mm/min (escala de 25 a 200 °C). El máximo de toda la secuencia es de 114,8 °C.

<div align="center">

<img alt="Deposición de los seis cordones con 18 V, 60 A y avance de 180 mm/min" src="Videos/velocidad-180-detalle.gif" width="720">

</div>

**Video 7.** Deposición de los seis cordones con 18 V, 60 A y avance de 180 mm/min, vista del sustrato y los cordones (ANSYS Mechanical; la animación va cuatro veces más rápido que el video). Videos completos, con una imagen por segundo mientras el arco está encendido: [sustrato y cordones](Videos/velocidad-180-detalle.mp4?raw=true) · [las dos mesas](Videos/velocidad-180-mesas.mp4?raw=true) · [todo el conjunto](Videos/velocidad-180-conjunto.mp4?raw=true).

Esta parte cubre la potencia del arco, con tres condiciones, y una segunda velocidad de avance. En el futuro se explorarán más variables, como otras velocidades de avance, la velocidad del alambre y la temperatura de interpase.

## 10. Limitaciones


- **Temperatura máxima en el cordón.** El modelo es de conducción con una fuente volumétrica de Goldak. El máximo nodal en el cordón depende del tamaño de los elementos y de la distribución de la fuente: con 20 V y 128 A alcanza 2913 °C, por encima de la temperatura de ebullición del acero, y con 13 V y 40 A es de 1303 °C, por debajo del intervalo de fusión. Esos valores no representan la temperatura real del baño. Las temperaturas lejos del arco (sustrato, cara inferior y mesas) no dependen de ese detalle local, como muestra la comparación de la parte 1.
- **Discretización del cordón.** El metal se activa por columnas completas de elementos, de 2,5 mm de largo, de modo que el cordón crece por tramos y no de forma continua.
- **Parámetros del proceso.** La velocidad de alambre se tomó de la tabla del fabricante y no de mediciones en el laboratorio.
- **Gas de protección.** Los resultados de las secciones 6.3 a 6.6 no incluyen el enfriamiento local por el chorro de gas; su efecto se cuantifica en la sección 6.7 solo para los parámetros de referencia.
- **Esfuerzos.** El apriete de los sujetadores (20 N m) es un valor adoptado y no medido. Las propiedades mecánicas son las de la norma, sin los cambios de microestructura del acero al enfriarse, y los esfuerzos residuales no se han comparado con mediciones.
- **Tamaño del modelo.** La licencia de estudiante limita el modelo a 128 000 elementos, lo que condiciona el tamaño de elemento en las mesas y en el cordón.

## Referencias

1. J. N. Garzón Acevedo, *WAAM_Analisis_Termico_Placas_V2*, cuaderno de Python con el modelo térmico y estructural de referencia, Universidad Nacional de Colombia, Bogotá, 2026.
2. J. Goldak, A. Chakravarti y M. Bibby, «A new finite element model for welding heat sources», *Metallurgical Transactions B*, vol. 15, n.º 2, pp. 299-305, 1984.
3. Comité Europeo de Normalización, *EN 1993-1-2: Eurocódigo 3. Proyecto de estructuras de acero. Parte 1-2: Reglas generales. Proyecto de estructuras sometidas al fuego*, Bruselas, 2005.
4. H. Martin, «Heat and mass transfer between impinging gas jets and solid surfaces», *Advances in Heat Transfer*, vol. 13, pp. 1-60, 1977.
5. D. S. Pérez Martínez, D. S. Pirateque Suárez, J. N. Garzón Acevedo y D. F. Ruiz Reyes, «Desarrollo de un método de remoción controlada para un sistema WAAM-GMAW en la Universidad Nacional de Colombia», Grupo de Investigación en Soldadura y Ensayos No Destructivos, Universidad Nacional de Colombia, Bogotá, 2026.
