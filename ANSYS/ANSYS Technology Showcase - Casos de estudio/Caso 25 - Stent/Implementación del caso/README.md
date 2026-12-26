# Análisis por elementos finitos de la implantación de un stent coronario en una arteria con placa

*ANSYS Technology Showcase, capítulo 25, "Cardiovascular Stent Simulation". Implementación en ANSYS Mechanical, verificación y estudio de diseño.*

[Elementos Finitos](../../../..) / [ANSYS](../../..) / [ANSYS Technology Showcase: casos de estudio](../..) / [Caso 25 - Stent](..) / **Implementación del caso**

| | |
|---|---|
| **Autores** | David Santiago Pirateque Suárez<br>Samuel Esteban Bermudez Villarreal |
| **Curso** | Aplicaciones de Elementos Finitos, 2026-1. Universidad Nacional de Colombia, sede Bogotá |
| **Docentes** | David Felipe Torres Arce y Diego Alexander Garzón Alvarado |
| **Tipo de análisis** | Estático no lineal: grandes deformaciones, hiperelasticidad, plasticidad y contacto |
| **Herramientas** | ANSYS Student 2027 R1 (Workbench, SpaceClaim, Mechanical y Fluent) y Python |
| **Versión en PDF** | [Informe técnico](Documentos/Informe%20t%C3%A9cnico.pdf) |

## Resumen

Se implementó en ANSYS Mechanical el caso 25 de la *Technology Showcase*: la implantación de un stent en una arteria coronaria con placa, un problema con grandes deformaciones, hiperelasticidad y contacto. El modelo usa la geometría, las uniones, el contacto y la malla del archivo original, y reproduce su desplazamiento de la arteria con una diferencia de 0,4 % o menos. El estudio de convergencia, con tres mallas, muestra que el radio del lumen cambia 0,3 % en el último refinamiento.

Como extensión se evaluó el efecto del material del stent, de la fluencia del acero y de la rigidez de la placa, y se propuso un diseño para una lesión calcificada: cobalto-cromo L605, alambre de 0,13 mm y radio nominal de 1,72 mm, con la placa modificada antes de la implantación. Ese diseño aumenta el caudal 24 %, valor que se confirmó con un modelo de flujo en ANSYS Fluent y con un [segundo modelo](../Reconstrucci%C3%B3n%20independiente%20del%20caso), construido de forma independiente. Un modelo propio en Python, de una dimensión, verifica la etapa del balón.

## Abstract

Case 25 of the ANSYS *Technology Showcase*, the implantation of a stent in a coronary artery with plaque, was implemented in ANSYS Mechanical. The problem involves large deformations, hyperelasticity and contact. The model uses the geometry, connections, contact definition and mesh of the original input file and reproduces its artery displacement to within 0.4 %. A convergence study with three meshes shows that the lumen radius changes by 0.3 % in the last refinement.

As an extension, the effects of the stent material, the yielding of the steel and the plaque stiffness were evaluated, and a design was proposed for a calcified lesion: L605 cobalt-chromium, a 0.13 mm wire and a nominal radius of 1.72 mm, with the plaque modified before implantation. This design increases the flow rate by 24 %, which was confirmed with a flow model in ANSYS Fluent and with a second, independently built model, and has a fatigue safety factor of 2.28 for 4 × 10⁸ cycles. A one-dimensional in-house Python model verifies the balloon stage to within about 2 % of ANSYS.

**Resultados principales**

| Resultado | Valor |
|---|---|
| Diferencia con el archivo original de ANSYS, desplazamiento de la arteria | 0,4 % o menos |
| Cambio del radio interno medio entre la malla media y la fina | 0,3 % |
| Ganancia de caudal del stent original en una placa calcificada | 4 % |
| Ganancia de caudal del diseño propuesto en la misma lesión | 24 % |
| Ganancia de caudal calculada en ANSYS Fluent, con la misma caída de presión | 23 a 25 % |
| Comprobación del diseño con un modelo independiente | Mismo radio del lumen y mismo caudal; 13 % más de esfuerzo en el alambre |
| Factor de seguridad a fatiga del diseño propuesto, 4 × 10⁸ ciclos | 2,28 |
| Diferencia del modelo propio en Python frente a ANSYS, etapa del balón | 1,4 a 2,2 % |

<div align="center">

![Desplazamiento del vaso con el stent implantado](Figuras/desplazamiento-stent.jpg)

*Desplazamiento del vaso con el stent implantado, en mm.*

</div>

## Contenido

1. [Introducción](#1-introducción)
   - 1.1 [Descripción del problema](#11-descripción-del-problema)
   - 1.2 [Motivación de la selección](#12-motivación-de-la-selección)
2. [Formulación matemática](#2-formulación-matemática)
   - 2.1 [Ecuación de equilibrio](#21-ecuación-de-equilibrio)
   - 2.2 [Condiciones de contorno](#22-condiciones-de-contorno)
   - 2.3 [Fuentes de no linealidad](#23-fuentes-de-no-linealidad)
   - 2.4 [Hipótesis y simplificaciones](#24-hipótesis-y-simplificaciones)
   - 2.5 [Solución analítica de un caso límite](#25-solución-analítica-de-un-caso-límite)
3. [Modelo FEM en ANSYS](#3-modelo-fem-en-ansys)
   - 3.1 [Geometría](#31-geometría)
   - 3.2 [Materiales](#32-materiales)
   - 3.3 [Elementos](#33-elementos)
   - 3.4 [Condiciones de contorno y cargas](#34-condiciones-de-contorno-y-cargas)
   - 3.5 [Modelo en Mechanical](#35-modelo-en-mechanical)
4. [Convergencia de malla](#4-convergencia-de-malla)
5. [Resultados y comparación](#5-resultados-y-comparación)
   - 5.1 [Comparación con la Technology Showcase](#51-comparación-con-la-technology-showcase)
   - 5.2 [Posproceso](#52-posproceso)
6. [Extensión propia](#6-extensión-propia)
   - 6.1 [Planteamiento](#61-planteamiento)
   - 6.2 [Stent de Nitinol](#62-stent-de-nitinol)
   - 6.3 [Acero elastoplástico](#63-acero-elastoplástico)
   - 6.4 [Placa densa](#64-placa-densa)
   - 6.5 [Alternativas para la placa densa](#65-alternativas-para-la-placa-densa)
   - 6.6 [Diámetro del alambre y radio de expansión](#66-diámetro-del-alambre-y-radio-de-expansión)
   - 6.7 [Verificación a fatiga](#67-verificación-a-fatiga)
   - 6.8 [Flujo de sangre en ANSYS Fluent](#68-flujo-de-sangre-en-ansys-fluent)
   - 6.9 [Comprobación con un modelo independiente](#69-comprobación-con-un-modelo-independiente)
   - 6.10 [Modelo simplificado independiente en Python](#610-modelo-simplificado-independiente-en-python)
   - 6.11 [Discusión: decisiones de diseño que soporta el estudio](#611-discusión-decisiones-de-diseño-que-soporta-el-estudio)
   - 6.12 [Limitaciones](#612-limitaciones)
7. [Conclusiones](#7-conclusiones)
8. [Referencias](#8-referencias)
9. [Archivos y reproducibilidad](#9-archivos-y-reproducibilidad)

## 1. Introducción

### 1.1 Descripción del problema

Una placa aterosclerótica adherida a la pared interna de la arteria reduce el lumen, la sección disponible para el flujo. La angioplastia con stent tiene tres etapas: un balón expande el vaso, se implanta una malla de alambre (el stent) y se retira el balón. La arteria tiende a recuperar su diámetro por retroceso elástico y queda apoyada sobre el alambre.

Es un problema de **equilibrio mecánico** entre el retroceso elástico de la pared y la rigidez radial del stent. El radio final del lumen es el que equilibra las dos fuerzas.

<div align="center">

<img src="../Figuras/seccion-vaso.png" width="430" alt="Sección transversal del vaso, con radios en mm">

*Sección transversal del vaso, con radios en mm.*

</div>

Órdenes de magnitud:

- La presión del balón es 0,1 MPa. La presión sanguínea media es 13,3 kPa, equivalente a 100 mmHg.
- El lumen tiene 1,6 mm de radio y el stent, 1,75 mm. Por eso se requiere la expansión previa con el balón: sin ella no es posible posicionar el stent.
- En flujo laminar, el caudal es proporcional a la cuarta potencia del radio, $Q\propto r^4$. Un aumento de 5 % en el radio produce 22 % más de caudal.

### 1.2 Motivación de la selección

El caso se seleccionó por cuatro razones:

- **Reúne las tres fuentes de no linealidad del método:** geométrica, por las grandes deformaciones de la pared; del material, por la hiperelasticidad de la arteria; y de contacto, entre el alambre y la placa.
- **Combina elementos de distinta formulación:** vigas cuadráticas para el stent, sólidos con formulación mixta para el tejido casi incompresible y elementos de contacto línea-superficie.
- **La variable de interés es una sola y tiene significado físico directo.** El radio final del lumen determina el caudal, que varía con su cuarta potencia, de modo que la calidad de la solución se puede juzgar con un número.
- **ANSYS distribuye el archivo de entrada del caso.** Eso permite una verificación estricta, malla contra malla, y no solo contra las figuras publicadas.

Además, es un problema de diseño real: el material del stent, el diámetro del alambre y el radio de expansión son decisiones de ingeniería, y el estudio de extensión las evalúa.

## 2. Formulación matemática

### 2.1 Ecuación de equilibrio

El proceso es cuasiestático y no hay fuerzas de cuerpo, de modo que el equilibrio en cada punto es:

$$\nabla\cdot\boldsymbol{\sigma}=\mathbf{0}$$

Para un tubo con deformación axisimétrica, la ecuación se reduce a la dirección radial:

$$\frac{d\sigma_r}{dr}+\frac{\sigma_r-\sigma_\theta}{r}=0$$

El primer término es el gradiente del esfuerzo radial a través del espesor. El segundo representa el esfuerzo circunferencial, que es el que equilibra la presión interna.

### 2.2 Condiciones de contorno

- **Esenciales**, donde se prescribe el desplazamiento: en los extremos de la arteria y del stent se restringen la traslación y la rotación promedio, y la expansión radial queda libre.
- **Naturales**, donde se prescribe la tracción: en la pared interna, $\boldsymbol{\sigma}\,\mathbf{n}=-p\,\mathbf{n}$. La pared externa está libre de tracción.
- **Contacto:** unilateral entre el alambre y la placa. Transmite compresión, sin penetración ni tracción.

La condición natural no prescribe el desplazamiento de la pared, sino la tracción que actúa sobre ella. Se llama natural porque surge en la forma débil al integrar por partes, como el trabajo virtual de la presión.

### 2.3 Fuentes de no linealidad

El problema es no lineal por tres razones: grandes deformaciones de la pared, comportamiento hiperelástico de la arteria, que se rigidiza con la deformación, y contacto con el alambre, que se establece durante el análisis.

### 2.4 Hipótesis y simplificaciones

- La placa y la arteria son tubos concéntricos de espesor uniforme. Una lesión real es irregular.
- El stent se introduce en su geometría expandida y sin esfuerzos. No se simula su expansión con el balón.
- El balón se representa como una presión uniforme, no como un cuerpo en contacto.
- El acero y la placa son elásticos lineales. No se incluyen plasticidad ni fractura.
- El contacto no tiene fricción, y la presión no es pulsátil. El flujo se resuelve aparte, con la pared rígida.

### 2.5 Solución analítica de un caso límite

Para el conjunto completo no existe. Sí existe para el vaso antes del contacto con el stent, como un tubo de dos capas en pequeñas deformaciones. Es la **solución de Lamé**. En cada capa,

$$u(r)=A\,r+\frac{B}{r},\qquad \sigma_r=\frac{E}{1+\nu}\left(\frac{A}{1-2\nu}-\frac{B}{r^2}\right),\qquad \sigma_\theta=\frac{E}{1+\nu}\left(\frac{A}{1-2\nu}+\frac{B}{r^2}\right)$$

Las cuatro constantes de las dos capas se obtienen de cuatro condiciones: presión en la pared interna, tracción nula en la externa, y continuidad del desplazamiento $u$ y del esfuerzo radial $\sigma_r$ en la interfaz.

Sirve para verificar el método: el programa propio en Python, con elementos finitos, coincide con la solución de Lamé con una diferencia de 0,0002 %. Con la presión real del balón deja de ser válida, porque las deformaciones son grandes.

## 3. Modelo FEM en ANSYS

### 3.1 Geometría

La geometría del stent se tomó del modelo original de ANSYS. Del archivo de la Showcase se extrajeron los puntos del eje del alambre, y con ellos se generaron en SpaceClaim 160 puntales y 160 coronas: diez anillos de ocho ondas. La placa y la arteria son dos tubos concéntricos, 3 mm más largos que el stent a cada lado.

En el original, los anillos vecinos se unen en 36 puntos, cuatro por espacio. En cada uno se acoplan los seis grados de libertad de un grupo de nodos, como una unión rígida. Este modelo usa las mismas 36 uniones, en los mismos nodos.

**Comprobación.** Antes de resolver se comparó la malla con la original: los 3 520 nodos del stent y los 21 210 del vaso coinciden, y la mayor distancia entre nodos correspondientes es 0,00009 mm.

<div align="center">

<img src="Figuras/malla.jpg" width="620" alt="Malla del vaso, en corte">

*Malla del vaso, en corte. Es más fina en los extremos, como la original.*

</div>

### 3.2 Materiales

| Parte | Modelo | Propiedades | Justificación |
|---|---|---|---|
| Stent, acero 316L | Elástico lineal | $E=200\,000$ MPa, $\nu=0{,}30$ | Modelo de la Showcase. Es válido hasta el límite de fluencia, que aquí se supera; por eso la extensión incluye un modelo elastoplástico |
| Placa calcificada | Elástico lineal | $E=2{,}19$ MPa, $\nu=0{,}49$ | Es más rígida que la arteria y casi incompresible |
| Arteria | Mooney-Rivlin de 5 parámetros | $C_{10}=0{,}0189$, $C_{01}=0{,}00275$, $C_{20}=0{,}59043$ y $C_{11}=0{,}8572$ MPa; $\nu=0{,}49$ | El tejido se rigidiza con la deformación, y un modelo lineal no lo representa |

### 3.3 Elementos

| Parte | Elemento | Nodos | Justificación |
|---|---|---|---|
| Stent | BEAM189 | 3 | El alambre es esbelto. Un elemento viga cuadrático representa la flexión con pocos elementos; con sólidos, el costo sería mucho mayor |
| Placa | SOLID185 | 8 | Sólido con formulación B-bar. La placa es casi incompresible ($\nu=0{,}49$) y la formulación estándar presentaría bloqueo volumétrico |
| Arteria | SOLID185 | 8 | El mismo sólido con formulación mixta u-P, en la que la presión es una incógnita adicional, por la misma razón |
| Contacto | CONTA177 y TARGE170 | 3 y 4 | Contacto línea-superficie entre el eje del alambre y la pared interna de la placa |

### 3.4 Condiciones de contorno y cargas

- **Esenciales.** En los extremos de la arteria y del stent, el desplazamiento y la rotación promedio son nulos. La expansión radial queda libre.
- **Naturales.** Presión sobre la pared interna. La pared externa está libre de tracción.
- **Contacto.** Sin fricción, entre el eje del alambre y la pared interna de la placa.

| Paso | Presión | Contacto | Etapa |
|---|---|---|---|
| 1 | 0 a 0,1 MPa | Inactivo | Expansión del vaso con el balón |
| 2 y 3 | 0,1 MPa | Se activa | Implantación del stent |
| 4 | 0,1 a 0,0133 MPa | Activo | Retiro del balón; queda la presión sanguínea |

<div align="center">

<img src="../Figuras/secuencia-carga.png" width="560" alt="Presión interna en cada paso de carga">

</div>

### 3.5 Modelo en Mechanical

Todas las corridas usan el tubo completo y se hicieron en Workbench, SpaceClaim y Mechanical. Cada una corresponde a un bloque del proyecto, con el árbol resuelto.

<div align="center">

![Árbol del modelo resuelto](Figuras/arbol-mechanical.png)

*Árbol de la malla media en Mechanical, de arriba hacia abajo.*

</div>

## 4. Convergencia de malla

El modelo se resolvió con tres mallas. Entre la gruesa y la fina, el número de nodos se multiplica por cinco. La media es la de la Showcase.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/convergencia-malla-oscuro.png">
  <img alt="Resultados con las tres mallas" src="Figuras/convergencia-malla.png">
</picture>

</div>

**El desplazamiento del vaso converge.** De la malla media a la fina cambia 2,7 % y el radio interno medio, 0,3 %. El refinamiento no lo acerca al valor publicado, 0,1856 mm: esa diferencia no se debe a la malla.

**El del stent aún no.** Su desplazamiento máximo disminuye 9,3 % en el último refinamiento, de modo que ese valor debe reportarse junto con la malla usada.

**Malla adoptada.** Los resultados que siguen y el estudio de extensión usan la malla media. Es la del archivo original, lo que permite la comparación directa, y con ella el radio interno medio queda a 0,3 % del valor de la malla fina, con un tercio del tiempo de cálculo.

<div align="center">

| Malla media | Malla fina |
|:---:|:---:|
| ![Desplazamiento del vaso, malla media](Figuras/desplazamiento-stent.jpg) | ![Desplazamiento del vaso, malla fina](Figuras/desplazamiento-stent-malla-fina.jpg) |

*Desplazamiento del vaso con el stent implantado, en mm. La distribución es la misma, con mayor resolución en la malla fina.*

</div>

## 5. Resultados y comparación

### 5.1 Comparación con la Technology Showcase

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/comparacion-showcase-oscuro.png">
  <img alt="Comparación de este modelo con el archivo original y con lo publicado" src="Figuras/comparacion-showcase.png">
</picture>

</div>

- **Archivo original:** el archivo de entrada que ANSYS entrega con el caso, resuelto sin cambios.
- **Valor publicado:** el que está escrito en las figuras 25.11 y 25.13 de la Showcase.

**El modelo reproduce el archivo original.** La variable principal es el desplazamiento de la arteria, porque de él depende el radio final del lumen. La diferencia es de 0,4 % o menos.

**No reproduce las figuras publicadas, y el archivo original tampoco.** Frente a ellas no se cumple la tolerancia de 5 %: la arteria difiere 18,8 % y el stent, 63 %. El archivo de ANSYS presenta la misma diferencia, de modo que no proviene de este modelo. En las figuras el retroceso del stent es menor y el radio final de la arteria es mayor, como se esperaría con un stent más rígido que el del archivo. Esta hipótesis no se ha comprobado.

### 5.2 Posproceso

Con el balón, la expansión es uniforme, salvo cerca de los extremos restringidos. Con el stent implantado, el alambre soporta la pared: el mayor desplazamiento está junto a él. En el centro de cada celda no hay apoyo y el tejido se desplaza hacia el interior.

<div align="center">

| Con el balón | Con el stent implantado |
|:---:|:---:|
| ![Desplazamiento del vaso con el balón](Figuras/desplazamiento-balon.jpg) | ![Desplazamiento del vaso con el stent](Figuras/desplazamiento-stent.jpg) |

*Desplazamiento del vaso, en mm.*

</div>

El esfuerzo se concentra a lo largo del alambre, donde actúa la presión de contacto. El desplazamiento del stent es mayor en sus dos extremos, porque esos anillos solo están unidos a un anillo vecino.

<div align="center">

| Esfuerzo de von Mises | Desplazamiento del stent |
|:---:|:---:|
| ![Esfuerzo de von Mises en el vaso](Figuras/von-mises.jpg) | ![Desplazamiento del stent](Figuras/stent.jpg) |

*Con el stent implantado. Esfuerzo en MPa y desplazamiento en mm.*

</div>

## 6. Extensión propia

### 6.1 Planteamiento

El estudio cubre tres de los tipos de extensión que plantea el proyecto: variación paramétrica (material del stent, rigidez de la placa, diámetro del alambre y radio de expansión), modelo simplificado independiente (el modelo propio en Python) y cambio de carga (de presión estática a presión pulsátil, para la verificación a fatiga).

Primero se modificó una variable a la vez, con la malla media y el tubo completo. Cada modificación responde una pregunta de diseño. Con esos resultados se planteó una solución para el caso más desfavorable, el de la placa densa, y se verificó a fatiga.

| Estudio | Variable modificada | Pregunta de diseño |
|---|---|---|
| Stent de Nitinol | Módulo elástico del alambre: de 200 a 75 GPa | ¿Conviene un metal menos rígido? |
| Acero elastoplástico | Modelo bilineal con fluencia a 207 MPa [1] | ¿Es válido el modelo elástico lineal de la Showcase? |
| Placa densa | Rigidez de la placa: de 2,19 a 12 MPa, valor de depósitos calcificados [2] | ¿Funciona el mismo stent en una lesión calcificada? |
| Alternativas para la placa densa | Placa modificada a 4 MPa y alambre de cobalto-cromo L605 | ¿Qué se requiere para recuperar el caudal en esa lesión? |
| Diámetro del alambre y radio de expansión | Alambre de 0,10 y 0,13 mm; radio nominal de 1,75 y 1,72 mm | ¿Qué combinación evita la fluencia del alambre? |
| Fatiga | Presión pulsátil de 80 a 120 mmHg sobre el stent implantado | ¿Resiste el alambre 4 × 10⁸ ciclos? |
| Flujo en Fluent | Lumen deformado, con el diseño propuesto y sin stent | ¿Es válida la estimación del caudal con la ley de Poiseuille? |
| Modelo independiente | Geometría, malla y uniones construidas desde cero | ¿Depende el resultado de la forma de construir el modelo? |
| Modelo propio en Python | El vaso como un tubo de dos capas, en una dimensión | ¿Qué presión requiere cada placa y qué rigidez de metal se justifica? |

El caudal se estima con la ley de Poiseuille, $Q\propto r^4$, con la misma caída de presión y en los 15 mm que cubre el stent. Se compara con el mismo vaso sin stent, cuyo radio se obtiene del modelo en Python. La sección 6.8 comprueba esa estimación. En Workbench, los bloques de la placa modificada se llaman *Placa ablandada*.

### 6.2 Stent de Nitinol

**El Nitinol tiene mayor retroceso radial y transmite menos carga al tejido.** Es 2,7 veces menos rígido que el acero, pero el retroceso del stent no es 2,7 veces mayor, sino 1,9. La razón es el equilibrio: a medida que el stent se contrae, la arteria se descarga y la presión de contacto disminuye.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/acero-nitinol-oscuro.png">
  <img alt="Acero frente a Nitinol" src="Figuras/acero-nitinol.png">
</picture>

</div>

**El radio del lumen cambia poco.** El stent se contrae 0,05 mm en promedio, menos del 3 % de su radio. Como el caudal varía con la cuarta potencia del radio, esa diferencia equivale a un 5 % menos de caudal que con acero.

<div align="center">

<img src="Figuras/radio-acero-nitinol.png" width="640" alt="Radio interno a lo largo del vaso con los dos metales">

*Radio interno a lo largo del vaso. La línea es el promedio en la circunferencia y la banda va del mínimo al máximo.*

</div>

El perfil oscila con el paso de los anillos. Junto al alambre el radio es mayor; entre alambres, el tejido se introduce en las celdas.

<div align="center">

| Desplazamiento del vaso | Esfuerzo de von Mises |
|:---:|:---:|
| ![Desplazamiento del vaso con Nitinol](Figuras/desplazamiento-nitinol.jpg) | ![Esfuerzo de von Mises con Nitinol](Figuras/von-mises-nitinol.jpg) |

*Stent de Nitinol. Desplazamiento en mm y esfuerzo en MPa.*

</div>

### 6.3 Acero elastoplástico

En el modelo de la Showcase el alambre alcanza 606 MPa. El límite de fluencia del acero 316L recocido es cercano a 207 MPa [1], de modo que el modelo elástico lo supera casi tres veces. Se repitió la corrida con un modelo elastoplástico bilineal: fluencia de 207 MPa y módulo tangente de 692 MPa [1].

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/acero-que-cede-oscuro.png">
  <img alt="Acero elástico lineal y elastoplástico" src="Figuras/acero-que-cede.png">
</picture>

</div>

**El modelo elástico es válido para el radio del lumen,** que cambia 0,6 %. **No lo es para el alambre:** predice un esfuerzo que el material no puede alcanzar, porque antes entra en fluencia. El esfuerzo del alambre es la suma de los esfuerzos axial y de flexión en el modelo elástico, y el de von Mises en el elastoplástico.

<div align="center">

<img src="Figuras/radio-acero-que-cede.png" width="640" alt="Radio interno con el acero elástico lineal y con el elastoplástico">

*Radio interno con el acero elástico lineal y con el elastoplástico.*

</div>

### 6.4 Placa densa

**El stent no se puede posicionar con la presión original.** Con 100 kPa, el modelo en Python da un radio de 1,65 mm, menor que los 1,75 del stent. La placa normal alcanza ese radio con 51 kPa; la densa requiere 256, cinco veces más. Por eso esta corrida se hizo con 350 kPa.

<div align="center">

<img src="Figuras/presion-radio.png" width="560" alt="Radio interno según la presión del balón">

*Radio interno según la presión del balón, con el modelo en Python.*

</div>

**Al retirar el balón, la placa comprime el stent y el alambre fluye.** Las dos columnas usan el acero elastoplástico.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/placa-densa-oscuro.png">
  <img alt="Placa normal y placa densa" src="Figuras/placa-densa.png">
</picture>

</div>

El esfuerzo del alambre casi no aumenta porque el material ya está en fluencia: lo que crece es la deformación plástica. El radio final es cercano al del vaso sin stent.

<div align="center">

<img src="Figuras/radio-placa-densa.png" width="680" alt="Radio interno con las dos placas">

*Radio interno con las dos placas. Las líneas punteadas son el radio de cada vaso sin stent.*

</div>

**Estrategia de solución.** Después de la fluencia el alambre conserva poca rigidez, y la descarga presenta inestabilidades locales que el análisis estático no logra seguir. La descarga se resolvió con efectos de inercia y escalado de masa. La energía cinética no superó el 0,01 % de la energía de deformación, de modo que la solución es cuasiestática. El contacto se cambió a Lagrange aumentado, con menor rigidez normal, para lograr convergencia. Todo queda definido en el árbol de Mechanical.

<div align="center">

| Placa normal | Placa densa |
|:---:|:---:|
| ![Desplazamiento del stent con placa normal](Figuras/stent-acero-que-cede.jpg) | ![Desplazamiento del stent con placa densa](Figuras/stent-placa-densa.jpg) |

*Desplazamiento del stent, en mm. Cada figura tiene su propia escala.*

</div>

### 6.5 Alternativas para la placa densa

Se evaluaron dos alternativas, por separado y combinadas:

- **Modificar la placa antes de implantar el stent.** En la práctica clínica se fractura el calcio con litotricia intravascular o aterectomía [3]. Aquí se representa reduciendo la rigidez de 12 a 4 MPa, un valor supuesto. Con esa placa, 130 kPa producen la misma expansión que 350.
- **Sustituir el acero por cobalto-cromo L605,** una aleación de uso común en stents. Su módulo elástico es 243 GPa y su límite de fluencia, 547 MPa [4], frente a 207 del acero.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/solucion-placa-densa-oscuro.png">
  <img alt="Seis combinaciones de placa, metal, diámetro del alambre y radio nominal" src="Figuras/solucion-placa-densa.png">
</picture>

</div>

**Cada alternativa por separado es insuficiente.** El cobalto-cromo con la placa densa y el acero con la placa modificada dan ganancias similares, 10 y 11 %, porque en ambos casos el alambre fluye.

**Combinadas, la ganancia es mayor que la suma.** La placa modificada reduce la carga radial y el cobalto-cromo tiene mayor límite de fluencia. El caudal aumenta 25 %. La ventaja del cobalto-cromo no está en su rigidez, sino en su resistencia. Aun así, con alambre de 0,10 mm el esfuerzo supera la fluencia: 622 frente a 547 MPa.

<div align="center">

<img src="Figuras/radio-alternativas.png" width="680" alt="Radio interno con las cuatro alternativas de placa y metal">

*Radio interno a lo largo del vaso con las cuatro alternativas.*

</div>

### 6.6 Diámetro del alambre y radio de expansión

Para eliminar la fluencia se evaluaron dos variables de diseño sobre la placa modificada con cobalto-cromo: el diámetro del alambre y el radio nominal del stent.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/seleccion-del-diseno-oscuro.png">
  <img alt="Cuatro combinaciones de diámetro del alambre y radio nominal" src="Figuras/seleccion-del-diseno.png">
</picture>

</div>

**Diámetro.** La rigidez a flexión del alambre crece con la cuarta potencia del diámetro: con 0,13 mm es 2,9 veces la de 0,10. El retroceso del stent disminuye y el caudal sube a 32 %, pero el esfuerzo en la pared aumenta 45 % y el alambre aún supera la fluencia.

**Radio de expansión.** Reducir el radio nominal 0,03 mm disminuye la interferencia entre el stent y el vaso. Con alambre de 0,13 mm, el esfuerzo máximo baja a 512 MPa, por debajo de la fluencia, y la deformación plástica es nula. Con alambre de 0,10 mm la fluencia persiste, y su factor de seguridad a fatiga con amplitud de presión de 100 mmHg es 1,09. Un radio mayor no es viable: con 1,85 mm el modelo en Python estima 63 % más de caudal, pero el esfuerzo en la pared pasa de 0,37 a 0,58 MPa y el alambre supera la fluencia.

**Diseño propuesto: cobalto-cromo L605, alambre de 0,13 mm y radio nominal de 1,72 mm, con placa modificada.** Es la única combinación sin fluencia en este modelo y la de mayor factor de seguridad a fatiga. El caudal aumenta 24 %, prácticamente igual que con el alambre de 0,10 mm a 1,75. Frente al mismo alambre a 1,75 mm, se ceden 8 puntos de caudal a cambio de 24 % menos esfuerzo en la pared.

<div align="center">

| Esfuerzo de von Mises en el vaso | Desplazamiento del stent |
|:---:|:---:|
| ![Esfuerzo de von Mises con el diseño propuesto](Figuras/von-mises-propuesta.jpg) | ![Desplazamiento del stent con el diseño propuesto](Figuras/stent-propuesta.jpg) |

*Diseño propuesto. Esfuerzo en MPa y desplazamiento en mm.*

</div>

**Contrapartida.** Respecto al punto de partida, el esfuerzo máximo en la pared pasa de 0,27 a 0,38 MPa. Además, un mayor diámetro de alambre se asocia con mayor riesgo de reestenosis: en un estudio clínico, un stent de 0,05 mm redujo ese riesgo 42 % frente a uno de 0,14 [5]. Los stents comerciales de cobalto-cromo usan entre 0,08 y 0,09 mm. El alambre de 0,13 mm se justifica para una lesión muy calcificada, no como diseño general.

### 6.7 Verificación a fatiga

La Showcase no incluye verificación a fatiga; se agrega en este estudio. Un stent coronario se diseña para 4 × 10⁸ ciclos cardíacos, cerca de diez años [4]. Después de retirar el balón se agregaron dos pasos de carga a la corrida: presión de 120 mmHg y de 80 mmHg. Con ellos se obtiene, en cada punto del alambre, el esfuerzo medio $\sigma_m$ y la amplitud $\sigma_a$. Se aplica el criterio de Goodman modificado:

$$\frac{1}{FS}=\frac{\sigma_m}{\sigma_u}+\frac{\sigma_a}{\sigma_e},\qquad \sigma_u=1449\ \text{MPa},\quad \sigma_e=207\ \text{MPa}$$

Aquí $\sigma_u$ es la resistencia última del cobalto-cromo L605 y $\sigma_e$, su límite de fatiga a 4 × 10⁸ ciclos [4]. Los pasos de carga se resuelven en ANSYS; el factor se calcula en un posproceso propio, con los esfuerzos axial y de flexión de cada elemento del alambre.

| Punto crítico del alambre | Esfuerzo medio (MPa) | Amplitud (MPa) | Factor de seguridad |
|---|---|---|---|
| Diseño propuesto, 80 a 120 mmHg | 489 | 21 | 2,28 |
| Diseño propuesto, amplitud de presión de 100 mmHg | 489 | 53 | 1,69 |
| Stent de referencia, 100 mmHg [4] | 735 | 52 | 1,32 |

<div align="center">

<img src="Figuras/fatiga.png" width="680" alt="Diagrama de Goodman del diseño propuesto">

*Diagrama de Goodman del diseño propuesto. La región bajo la línea corresponde a vida de 4 × 10⁸ ciclos.*

</div>

**El diseño propuesto cumple, y domina el esfuerzo medio.** La presión pulsátil aporta una amplitud pequeña; el esfuerzo medio proviene de la carga radial permanente del vaso. El esfuerzo máximo durante el ciclo es 534 MPa, inferior a la fluencia, por lo que no hay plasticidad cíclica. La fila de 100 mmHg se obtiene escalando la amplitud calculada, no de otra corrida, y permite comparar con la referencia. En los diseños con fluencia, el cálculo con esfuerzos elásticos de sección es conservador.

### 6.8 Flujo de sangre en ANSYS Fluent

La ganancia de caudal se estimó con la ley de Poiseuille, que supone un tubo recto de sección circular. El lumen deformado no lo es: el radio cambia a lo largo del vaso y el tejido se desplaza hacia el interior de las celdas. Para comprobar la estimación se resolvieron las ecuaciones de Navier-Stokes en ANSYS Fluent, dentro del proyecto de Workbench.

**Modelo.** El dominio es el lumen deformado a presión sanguínea, tomado de los nodos de la pared interna en el paso 4. Se comparan dos geometrías: el vaso sin stent y el vaso con el diseño propuesto.

| Característica | Valor |
|---|---|
| Fluido | Sangre newtoniana e incompresible, $\rho=1060$ kg/m³ y $\mu=0{,}0035$ Pa·s |
| Régimen | Laminar y permanente; número de Reynolds de 60 a 180 |
| Entrada | Perfil parabólico de velocidad, con caudales de 30, 60 y 90 ml/min |
| Salida y pared | Presión manométrica nula; pared rígida sin deslizamiento |
| Malla | Hexaedros por barrido, con diez capas junto a la pared: 645 750 elementos con el diseño propuesto y 605 430 sin stent |
| Solución | Acoplada, en doble precisión, hasta que la caída de presión y el esfuerzo en la pared cambian menos de 0,002 % |

La variable de comparación es la caída de presión total en los 15 mm del stent, que mide las pérdidas por fricción. La presión estática incluye además la recuperación que se produce cuando el lumen se ensancha a la entrada del stent.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/flujo-oscuro.png">
  <img alt="Resultados de Fluent y de la ley de Poiseuille" src="Figuras/flujo.png">
</picture>

</div>

**La ley de Poiseuille es una buena aproximación en este caso.** La caída de presión de Fluent difiere 0,9 % o menos de la calculada con el radio medio equivalente. Con la misma caída de presión, el diseño propuesto conduce entre 23 y 25 % más de caudal, frente al 24 % estimado.

<div align="center">

<img src="Figuras/flujo-caudal.png" width="660" alt="Caída de presión total según el caudal">

*Caída de presión total en la zona del stent. Líneas: ley de Poiseuille. Puntos: ANSYS Fluent.*

</div>

**El esfuerzo cortante en la pared disminuye al aumentar el radio.** A 60 ml/min, el promedio pasa de 1,04 a 0,90 Pa, 14 % menos. Su distribución reproduce la huella de las celdas del stent. El mínimo es 0,53 Pa a 60 ml/min y 0,30 Pa a 30 ml/min. Los valores menores a 0,4 Pa se asocian con zonas propensas a la aterosclerosis [6], de modo que con el caudal más bajo hay una zona de atención junto a la entrada del stent, donde el lumen se ensancha.

<div align="center">

| Vaso sin stent | Diseño propuesto |
|:---:|:---:|
| ![Velocidad en el vaso sin stent](Figuras/flujo-velocidad-sin-stent.jpg) | ![Velocidad con el diseño propuesto](Figuras/flujo-velocidad.jpg) |

*Magnitud de la velocidad en el plano medio, en m/s, a 60 ml/min. La sangre circula de derecha a izquierda.*

</div>

<div align="center">

| Vaso sin stent | Diseño propuesto |
|:---:|:---:|
| ![Esfuerzo cortante en la pared sin stent](Figuras/flujo-esfuerzo-pared-sin-stent.jpg) | ![Esfuerzo cortante en la pared con el diseño propuesto](Figuras/flujo-esfuerzo-pared.jpg) |

*Esfuerzo cortante en la pared, en Pa, a 60 ml/min. Cada figura tiene su propia escala.*

</div>

**Alcance.** Los alambres no se modelaron como obstáculos: el resultado describe el efecto de la forma del lumen, no la perturbación local junto a cada alambre. La reconstrucción independiente da el mismo resultado, con 23 a 25 % más de caudal ([sección 6.6](../Reconstrucci%C3%B3n%20independiente%20del%20caso#66-flujo-de-sangre-en-ansys-fluent)).

### 6.9 Comprobación con un modelo independiente

El diseño propuesto se comprobó con un segundo modelo, construido desde cero: la [reconstrucción independiente del caso](../Reconstrucci%C3%B3n%20independiente%20del%20caso). Ese modelo no usa el archivo de ANSYS. La geometría, la malla y las uniones entre anillos son propias, y el alambre se modela con otro elemento de viga. Allí no se repite la exploración del espacio de diseño: se resuelve únicamente la configuración propuesta.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/diseno-propuesto-oscuro.png">
  <img alt="Diseño propuesto en este modelo y en la reconstrucción independiente" src="Figuras/diseno-propuesto.png">
</picture>

</div>

**El resultado en el vaso se confirma.** El radio del lumen y el aumento de caudal son iguales, y el esfuerzo en la pared difiere 1,5 %.

**El margen del alambre es menor de lo que indica este modelo.** La reconstrucción da 580 MPa, frente a 512 de este modelo y a un límite de fluencia de 547. El exceso se limita a la fibra extrema de las coronas del primer y del último anillo. La deformación plástica en los puntos de integración es nula en los dos modelos. El factor de seguridad a fatiga pasa de 2,28 a 2,04, y se mantiene por encima de la unidad. El alambre trabaja, entonces, cerca de la fluencia en los anillos de los extremos. El detalle está en la [sección 6.5](../Reconstrucci%C3%B3n%20independiente%20del%20caso#65-comprobación-del-diseño-propuesto) de ese informe.

### 6.10 Modelo simplificado independiente en Python

Lejos de los extremos y antes del contacto con el stent, el vaso es un tubo de dos capas con deformación axisimétrica. La forma débil queda en una dimensión:

$$\int_{R_i}^{R_o}\left(P_r\,\frac{d\,\delta u}{dR}+P_\theta\,\frac{\delta u}{R}\right)R\,dR=p\,(R_i+u_i)\,\delta u_i$$

A la izquierda está el trabajo virtual de los esfuerzos en la pared; a la derecha, el de la presión del balón, que es la condición natural. Se resuelve con el método de Galerkin, elementos cuadráticos, cuadratura de Gauss-Legendre y Newton-Raphson, con los mismos materiales de ANSYS. El código y su verificación están en [Simulador en Python](../Simulador%20en%20Python), con un cuaderno que se ejecuta en Colab.

| Expansión radial con el balón (mm) | Python | ANSYS, centro | Diferencia |
|---|---|---|---|
| Placa normal, 100 kPa | 0,3326 | 0,3381 | −1,6 % |
| Placa densa, 350 kPa | 0,2176 | 0,2225 | −2,2 % |
| Placa modificada, 130 kPa | 0,2362 | 0,2396 | −1,4 % |

La diferencia es la esperada: el modelo unidimensional supone deformación axial nula, y en ANSYS el vaso se acorta ligeramente.

**Efecto de la rigidez del metal.** Al modelo se le agregó el stent como un resorte radial. Su rigidez se calibró con las corridas de acero y Nitinol, y con eso se recorre todo el intervalo de rigideces en segundos.

<div align="center">

<img src="Figuras/rigidez-del-metal.png" width="700" alt="Efecto de la rigidez del metal">

*Efecto de la rigidez del metal con el stent implantado. Línea: modelo en Python. Puntos: corridas en ANSYS.*

</div>

Las dos curvas tienden a una asíntota. De 75 a 200 GPa el radio aumenta 1,5 %; de 200 a 250, solo 0,2 %. Un metal más rígido que el acero casi no aumenta el radio. El modelo supone alambre elástico; por eso no refleja la ventaja del cobalto-cromo, que está en su resistencia.

**Capacidad de predicción.** Para el diseño propuesto, el modelo da 25 % de caudal y 455 MPa en el alambre; ANSYS, 24 % y 512 MPa. El caudal difiere en un punto y el esfuerzo del alambre queda 11 % por debajo.

### 6.11 Discusión: decisiones de diseño que soporta el estudio

- **Seleccionar el metal.** El acero da más caudal; el Nitinol induce menor esfuerzo en la pared. La diferencia es de 5 % en caudal y de 16 % en esfuerzo.
- **Delimitar la validez del modelo elástico.** Es válido para el radio del lumen, pero no para evaluar la resistencia del alambre.
- **Identificar una lesión en la que el stent original es insuficiente.** Con la placa densa se requiere cinco veces más presión y la ganancia de caudal es de solo 4 %.
- **Definir un diseño para esa lesión.** Placa modificada, cobalto-cromo L605, alambre de 0,13 mm y radio nominal de 1,72 mm: 24 % más de caudal y factor de seguridad a fatiga de 2,28, con el alambre cerca de la fluencia.

### 6.12 Limitaciones

- El Nitinol se modeló elástico lineal. No se incluye su superelasticidad, que es la razón principal para usarlo.
- El stent se introduce en su geometría expandida y sin esfuerzos. No se simula la expansión con el balón ni el endurecimiento por deformación que produce.
- La rigidez de la placa modificada, 4 MPa, es un supuesto. El módulo tangente del cobalto-cromo, 2000 MPa, es una estimación.
- La verificación a fatiga no incluye los esfuerzos residuales de la expansión ni defectos del material.
- La placa es un tubo homogéneo. Una lesión real es irregular y puede fracturarse.
- En Fluent no se incluyen los alambres como obstáculos. La pared es rígida, el flujo es permanente y la sangre se trata como un fluido newtoniano.
- El radio del vaso sin stent con la placa modificada proviene del modelo en Python, no de ANSYS.
- El modelo en Python con stent se calibró con dos corridas, de modo que coincidir con ellas no lo valida por sí solo.

## 7. Conclusiones

1. **El modelo reproduce el archivo original de ANSYS.** La arteria difiere 0,4 % o menos. Las figuras publicadas no coinciden con ese archivo.
2. **El desplazamiento de la arteria converge; el del stent, aún no.** De la malla media a la fina, la arteria cambia 2,7 % y el stent, 9,3 %.
3. **Un metal menos rígido reduce poco el caudal y disminuye el esfuerzo en la pared.** Con Nitinol el caudal es 5 % menor que con acero y el esfuerzo máximo en la pared baja 16 %.
4. **El acero 316L entra en fluencia.** Con el modelo elastoplástico, el esfuerzo del alambre baja de 606 a 241 MPa, pero el radio del vaso cambia solo 0,6 %.
5. **La rigidez de la placa domina la respuesta.** Con una placa calcificada, el mismo stent aumenta el caudal solo 4 %.
6. **Para la placa calcificada se requieren dos cambios combinados.** Modificar la placa y usar cobalto-cromo L605 eleva la ganancia de caudal a 25 %.
7. **El diseño propuesto cumple a fatiga y el alambre trabaja cerca de la fluencia.** El esfuerzo máximo es 512 MPa en este modelo y 580 en la reconstrucción independiente, frente a un límite de 547. El factor de seguridad a fatiga es 2,28 y 2,04, respectivamente, para 4 × 10⁸ ciclos. El caudal aumenta 24 % en los dos.
8. **El flujo resuelto en ANSYS Fluent confirma la estimación del caudal.** Con la misma caída de presión, el diseño propuesto conduce 23 a 25 % más de caudal, y la ley de Poiseuille difiere 0,9 % o menos de Fluent.
9. **Un modelo unidimensional bien planteado orienta el diseño.** Queda a 2 % de ANSYS con el balón, anticipó que el stent no se podía posicionar en la placa densa y estimó el caudal del diseño propuesto con un punto de diferencia.

## 8. Referencias

1. COMSOL. *Biomedical Stent*, Application Library. Propiedades del acero inoxidable del stent. [doc.comsol.com](https://doc.comsol.com/6.4/doc/com.comsol.help.models.nsm.biomedical_stent/biomedical_stent.html).
2. J. Henriques, A. M. Amaro y A. P. Piedade. "Understanding Atherosclerosis Pathophysiology: Can Additive Manufacturing Be Helpful?" *Polymers* 15(3), 480, 2023. [doi:10.3390/polym15030480](https://doi.org/10.3390/polym15030480).
3. N. Angsubhakorn y otros. "Contemporary Management of Severely Calcified Coronary Lesions". *Journal of Personalized Medicine* 12(10), 1638, 2022. [doi:10.3390/jpm12101638](https://doi.org/10.3390/jpm12101638).
4. R. V. Marrey, R. Burgermeister, R. B. Grishaber y R. O. Ritchie. "Fatigue and life prediction for cobalt-chromium stents: A fracture mechanics analysis". *Biomaterials* 27, 2006. [www2.lbl.gov/ritchie](https://www2.lbl.gov/ritchie/Library/PDF/Cordis-Biomaterials.pdf).
5. N. Nikam, T. B. Steinberg y D. H. Steinberg. "Advances in stent technologies and their effect on clinical efficacy and safety". *Medical Devices: Evidence and Research* 7, 165-178, 2014. [doi:10.2147/MDER.S31869](https://doi.org/10.2147/MDER.S31869).
6. A. M. Malek, S. L. Alper y S. Izumo. "Hemodynamic shear stress and its role in atherosclerosis". *JAMA* 282(21), 2035-2042, 1999. [doi:10.1001/jama.282.21.2035](https://doi.org/10.1001/jama.282.21.2035).

Caso original: ANSYS, *Mechanical APDL Technology Showcase: Example Problems*, capítulo 25, "Cardiovascular Stent Simulation". [Ayuda de ANSYS](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_tec/tecstentresults.html).

## 9. Archivos y reproducibilidad

| Carpeta o documento | Contenido |
|---|---|
| [Informe técnico (PDF)](Documentos/Informe%20t%C3%A9cnico.pdf) | Este informe, con la misma estructura |
| Entregas por capa (PDF) | [Capa 1: comprensión del caso](Documentos/01%20Comprensi%C3%B3n%20del%20caso.pdf) · [Capa 2: implementación y verificación](Documentos/02%20Implementaci%C3%B3n%20y%20verificaci%C3%B3n.pdf) · [Capa 3: estudio de extensión](Documentos/03%20Estudio%20de%20extensi%C3%B3n.pdf) |
| Registro de simulaciones (PDF) | Las doce corridas, con resultados, árbol de Mechanical y figuras: [corridas 1 a 6](Documentos/Registro%20de%20simulaciones%20-%20Parte%201.pdf) · [corridas 7 a 12](Documentos/Registro%20de%20simulaciones%20-%20Parte%202.pdf) |
| [Modelo en ANSYS](Modelo%20en%20ANSYS) | Scripts que construyen y resuelven el modelo en Workbench, SpaceClaim y Mechanical |
| [Modelo de flujo en Fluent](../Modelo%20de%20flujo%20en%20Fluent) | Scripts del modelo de flujo y geometrías del lumen |
| [Reconstrucción independiente](../Reconstrucci%C3%B3n%20independiente%20del%20caso) | Segundo modelo, construido desde cero, y su informe |
| [Documentos/Fuentes en LaTeX](Documentos/Fuentes%20en%20LaTeX) | Fuentes de los documentos |
| [Figuras](Figuras) | Imágenes de esta página y de los documentos |
| [Simulador en Python](../Simulador%20en%20Python) | Modelo propio de una dimensión y cuaderno de Colab |

El archivo original (`stent.cdb`) no se incluye porque es de ANSYS. Con una copia propia, [`00_extrae_stent.py`](Modelo%20en%20ANSYS/00_extrae_stent.py) extrae los puntos del stent y las uniones.

<sub>Desarrollado con apoyo de Claude (Anthropic) en los scripts, las simulaciones y la redacción.</sub>
