# Reconstrucción y verificación independiente del modelo de un stent coronario en una arteria con placa

*ANSYS Technology Showcase, capítulo 25, "Cardiovascular Stent Simulation". Modelo construido desde cero, comparación con el caso original y comprobación del diseño propuesto.*

[Elementos Finitos](../../../..) / [ANSYS](../../..) / [ANSYS Technology Showcase: casos de estudio](../..) / [Caso 25 - Stent](..) / **Reconstrucción independiente del caso**

| | |
|---|---|
| **Autores** | David Santiago Pirateque Suárez<br>Samuel Esteban Bermudez Villarreal |
| **Curso** | Aplicaciones de Elementos Finitos, 2026-1. Universidad Nacional de Colombia, sede Bogotá |
| **Docentes** | David Felipe Torres Arce<br>Diego Alexander Garzón Alvarado |
| **Tipo de análisis** | Estático no lineal: grandes deformaciones, hiperelasticidad, plasticidad y contacto. Flujo laminar permanente |
| **Herramientas** | ANSYS Student 2027 R1 (Workbench, SpaceClaim, Mechanical y Fluent) y Python |
| **Versión en PDF** | [Informe técnico](Documentos/Informe%20t%C3%A9cnico.pdf) |

## Resumen

Se construyó desde cero un modelo de elementos finitos de la implantación de un stent en una arteria coronaria con placa, el problema del capítulo 25 de la *Technology Showcase* de ANSYS. La geometría, la malla, las uniones entre anillos y el contacto se generaron a partir de las dimensiones del caso, sin usar su archivo de entrada. El desplazamiento de la arteria difiere 3 % o menos del que da ese archivo, y el radio del lumen cambia 0,3 % en el último refinamiento de malla.

El modelo cumple dos funciones. La primera es verificar de forma independiente el modelo de la [implementación del caso](../Implementaci%C3%B3n%20del%20caso). La segunda es comprobar el diseño que se propone allí para una lesión calcificada. Los dos modelos dan el mismo radio del lumen y el mismo aumento de caudal, 24 %. La reconstrucción da un esfuerzo 13 % mayor en el alambre, 580 frente a 512 MPa, localizado en los anillos de los extremos, donde se supera el límite de fluencia de 547 MPa. El flujo resuelto en ANSYS Fluent confirma el aumento de caudal: 23 a 25 % con la misma caída de presión.

## Abstract

A finite element model of the implantation of a stent in a coronary artery with plaque, the problem described in chapter 25 of the ANSYS *Technology Showcase*, was built from scratch. The geometry, mesh, ring connections and contact were generated from the dimensions of the case, without using its input file. The artery displacement is within 3 % of the value given by that file, and the lumen radius changes by 0.3 % in the last mesh refinement.

The model serves two purposes: to verify independently the model of the [case implementation](../Implementaci%C3%B3n%20del%20caso), and to check the design proposed there for a calcified lesion. Both models give the same lumen radius and the same increase in flow rate, 24 %. The reconstruction gives a 13 % higher stress in the wire, 580 versus 512 MPa, localized in the end rings, where the yield strength of 547 MPa is exceeded. The flow field solved in ANSYS Fluent confirms the increase in flow rate: 23 to 25 % at the same pressure drop.

**Resultados principales**

| Resultado | Valor |
|---|---|
| Diferencia con el archivo original de ANSYS, desplazamiento de la arteria | 0,3 % con el balón y 2,9 % con el stent |
| Cambio del radio interno medio entre la malla media y la fina | 0,3 % |
| Efecto del Nitinol frente al acero | 17 % menos esfuerzo en la pared y 5 % menos caudal |
| Ganancia de caudal del stent original en una placa calcificada | 4 % |
| Ganancia de caudal del diseño propuesto | 24 % en los dos modelos |
| Esfuerzo máximo en el alambre del diseño propuesto | 580 MPa, frente a 512 en la implementación y 547 de fluencia |
| Ganancia de caudal calculada en ANSYS Fluent, con la misma caída de presión | 23 a 25 % |

<div align="center">

![Desplazamiento del vaso con el stent implantado](Figuras/desplazamiento-stent.jpg)

*Desplazamiento del vaso con el stent implantado, en mm. Malla fina.*

</div>

## Contenido

1. [Introducción](#1-introducción)
   - 1.1 [Descripción del problema](#11-descripción-del-problema)
   - 1.2 [Objetivo y alcance de la reconstrucción](#12-objetivo-y-alcance-de-la-reconstrucción)
2. [Formulación matemática](#2-formulación-matemática)
   - 2.1 [Ecuaciones de equilibrio y forma débil](#21-ecuaciones-de-equilibrio-y-forma-débil)
   - 2.2 [Condiciones de contorno](#22-condiciones-de-contorno)
   - 2.3 [Comportamiento de los materiales](#23-comportamiento-de-los-materiales)
   - 2.4 [Hipótesis y simplificaciones](#24-hipótesis-y-simplificaciones)
3. [Modelo FEM en ANSYS](#3-modelo-fem-en-ansys)
   - 3.1 [Geometría](#31-geometría)
   - 3.2 [Diferencias con el modelo original](#32-diferencias-con-el-modelo-original)
   - 3.3 [Materiales y elementos](#33-materiales-y-elementos)
   - 3.4 [Cargas y secuencia de análisis](#34-cargas-y-secuencia-de-análisis)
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
   - 6.5 [Comprobación del diseño propuesto](#65-comprobación-del-diseño-propuesto)
   - 6.6 [Flujo de sangre en ANSYS Fluent](#66-flujo-de-sangre-en-ansys-fluent)
   - 6.7 [Modelo de una dimensión en Python](#67-modelo-de-una-dimensión-en-python)
   - 6.8 [Limitaciones](#68-limitaciones)
7. [Conclusiones](#7-conclusiones)
8. [Referencias](#8-referencias)
9. [Archivos y reproducibilidad](#9-archivos-y-reproducibilidad)

## 1. Introducción

### 1.1 Descripción del problema

Una placa aterosclerótica adherida a la pared interna de la arteria reduce el lumen, la sección disponible para el flujo. En la angioplastia, un balón expande el vaso, se implanta un stent y se retira el balón. La pared tiende a recuperar su diámetro por retroceso elástico y queda apoyada sobre el alambre.

Interesan dos respuestas: el radio final del lumen, que determina el caudal, y el esfuerzo en el tejido y en el alambre. Lally y otros encontraron que, entre dos stents, el que induce mayor esfuerzo en la arteria es también el que presenta mayor reestenosis clínica [4].

### 1.2 Objetivo y alcance de la reconstrucción

La [implementación del caso](../Implementaci%C3%B3n%20del%20caso) usa la geometría, las uniones y la malla del archivo de entrada de ANSYS. Este segundo modelo se construyó sin ese archivo, con dos objetivos:

- **Verificación independiente.** Si dos modelos construidos por caminos distintos coinciden, el resultado no depende de una decisión particular de geometría, de malla o de uniones.
- **Modelo modificable.** La geometría se genera con un script a partir de sus dimensiones. Eso permite cambiar el alambre, el radio nominal o la malla sin depender de una malla importada.

La exploración del espacio de diseño se realizó sobre el modelo de referencia, en las secciones [6.5](../Implementaci%C3%B3n%20del%20caso#65-alternativas-para-la-placa-densa) y [6.6](../Implementaci%C3%B3n%20del%20caso#66-diámetro-del-alambre-y-radio-de-expansión) de la implementación. En el modelo reconstruido se verifica únicamente la configuración propuesta, como comprobación independiente de los resultados.

## 2. Formulación matemática

### 2.1 Ecuaciones de equilibrio y forma débil

El proceso es cuasiestático y no hay fuerzas de cuerpo. En la configuración deformada, el equilibrio es:

$$\nabla\cdot\boldsymbol{\sigma}=\mathbf{0}$$

donde $\boldsymbol{\sigma}$ es el tensor de esfuerzos de Cauchy. Al multiplicar por un desplazamiento virtual $\delta\mathbf{u}$ e integrar por partes se obtiene la forma débil, que es la que se discretiza con elementos finitos:

$$\int_{v}\boldsymbol{\sigma}:\delta\boldsymbol{\varepsilon}\,dv=-\int_{a_i}p\,\mathbf{n}\cdot\delta\mathbf{u}\,da+\delta W_c$$

Aquí $p$ es la presión sobre la pared interna $a_i$, $\mathbf{n}$ es su normal exterior y $\delta W_c$ es el trabajo virtual del contacto.

### 2.2 Condiciones de contorno

- **Esenciales.** En los extremos de la arteria y del stent, el desplazamiento y la rotación promedio son nulos. La restricción es distribuida y la expansión radial queda libre.
- **Naturales.** La presión actúa sobre la pared interna de la placa y sigue su deformación. La pared externa está libre de tracción.
- **Contacto.** Unilateral y sin fricción. Con $g_n$ la separación y $p_n$ la presión de contacto, se cumple $g_n\ge 0$, $p_n\ge 0$ y $g_n\,p_n=0$.

### 2.3 Comportamiento de los materiales

El stent y la placa son elásticos lineales. La arteria es hiperelástica, con el modelo de Mooney-Rivlin de cinco parámetros:

$$W=C_{10}(\bar I_1-3)+C_{01}(\bar I_2-3)+C_{20}(\bar I_1-3)^2+C_{11}(\bar I_1-3)(\bar I_2-3)+\frac{1}{D_1}(J-1)^2$$

Los términos de segundo orden representan la rigidización del tejido con la deformación. La deducción completa está en el [fundamento teórico](Documentos/Fundamento%20te%C3%B3rico.pdf).

### 2.4 Hipótesis y simplificaciones

- La placa y la arteria son tubos concéntricos de espesor uniforme.
- El stent se introduce en su geometría expandida y sin esfuerzos.
- El balón se representa como una presión uniforme.
- La presión no es pulsátil, salvo en la verificación a fatiga.

## 3. Modelo FEM en ANSYS

### 3.1 Geometría

La geometría se generó en SpaceClaim con un script, a partir de las dimensiones del caso. El stent mide 15 mm de longitud y tiene diez anillos de ocho coronas, con radio nominal de 1,75 mm y alambre de 0,1 mm de diámetro. Cuatro uniones conectan cada par de anillos vecinos. La placa y la arteria miden 21 mm, 3 mm más que el stent a cada lado, y comparten los nodos de su interfaz.

| Parte | Radio interno | Radio externo | Longitud |
|---|---|---|---|
| Placa | 1,6 mm | 2,1 mm | 21 mm |
| Arteria | 2,1 mm | 2,5 mm | 21 mm |

El texto de la Showcase menciona un radio exterior de 2,6 mm, pero su archivo de entrada usa 2,5 mm. Se adoptó el segundo.

### 3.2 Diferencias con el modelo original

El modelo conserva los materiales, las cargas y la secuencia del caso. Las diferencias están en el stent y en sus uniones, que son las partes que se dibujaron de nuevo.

| Característica | Reconstrucción | Modelo original |
|---|---|---|
| Onda del alambre | Trazada con sus dimensiones; la longitud difiere 0,3 % | Original |
| Unión entre anillos | 36 puentes de alambre | 36 uniones rígidas |
| Posición de las uniones | Rotada 45° en 5 de los 9 espacios | Original |
| Elemento del stent | BEAM188 con interpolación cuadrática | BEAM189 |

### 3.3 Materiales y elementos

Las propiedades son las de la Showcase. Los elementos se eligieron por la esbeltez del alambre y por la condición casi incompresible de la placa y de la arteria.

| Parte | Material | Elemento | Justificación |
|---|---|---|---|
| Stent | Acero 316L, $E=200\,000$ MPa, $\nu=0{,}30$ | BEAM188 | El alambre es esbelto: la viga representa la flexión con un costo mucho menor que el sólido |
| Placa | Elástica, $E=2{,}19$ MPa, $\nu=0{,}49$ | SOLID185, B-bar | Evita el bloqueo volumétrico de un material casi incompresible |
| Arteria | Mooney-Rivlin, $C_{10}=0{,}0189$, $C_{01}=0{,}00275$, $C_{20}=0{,}59043$ y $C_{11}=0{,}8572$ MPa | SOLID185, u-P | Formulación mixta, con la presión como incógnita adicional, por la misma razón |
| Contacto | Sin fricción | CONTA177 y TARGE170 | Contacto línea-superficie entre el eje del alambre y la pared interna |

### 3.4 Cargas y secuencia de análisis

La presión actúa sobre la pared interna en cuatro pasos de carga. El contacto se activa cuando el radio interno ya supera el del stent.

| Paso | Presión | Contacto | Etapa |
|---|---|---|---|
| 1 | 0 a 0,1 MPa | Inactivo | Expansión del vaso con el balón |
| 2 y 3 | 0,1 MPa | Se activa | Implantación del stent |
| 4 | 0,1 a 0,0133 MPa | Activo | Retiro del balón; queda la presión sanguínea |

El paso 4 concentra la dificultad numérica, porque los nodos entran en contacto de forma sucesiva y la rigidez cambia. Se resolvió con subpasos automáticos, entre 30 y 3 000, y estabilización por disipación de energía de 10 %, como en el caso original.

### 3.5 Modelo en Mechanical

Todas las corridas usan el tubo completo y se resolvieron en Workbench, SpaceClaim y Mechanical. Cada una corresponde a un bloque del proyecto, con el árbol resuelto. El [registro de simulaciones](Documentos/Registro%20de%20simulaciones.pdf) incluye el árbol y los resultados de cada corrida.

<div align="center">

![Árbol del modelo resuelto](Figuras/arbol-mechanical.png)

*Árbol de la malla media en Mechanical, de arriba hacia abajo.*

</div>

## 4. Convergencia de malla

El modelo se resolvió con tres mallas estructuradas de hexaedros. La media tiene una densidad similar a la del archivo original.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/convergencia-malla-oscuro.png">
  <img alt="Resultados con las tres mallas" src="Figuras/convergencia-malla.png">
</picture>

</div>

**El radio del lumen converge.** De la malla media a la fina, el desplazamiento de la arteria cambia 2,6 % y el radio interno medio, 0,3 %.

**El esfuerzo máximo es un valor local.** Se ubica bajo el alambre, donde el contacto es una línea, y aumenta 4,2 % al refinar. No se usa como único criterio de comparación.

**Verificaciones adicionales.** Una malla con refinamiento en los extremos cambia el desplazamiento máximo de la arteria 0,5 %. Con contacto de Lagrange aumentado en lugar de Lagrange normal, el cambio es de 0,1 %. Los resultados no dependen de esas decisiones.

<div align="center">

| Malla gruesa | Malla fina |
|:---:|:---:|
| ![Malla gruesa, en corte](Figuras/malla-gruesa.jpg) | ![Malla fina, en corte](Figuras/malla-fina.jpg) |

*Corte longitudinal del vaso con la malla más gruesa y con la más fina.*

</div>

**Malla adoptada.** La comparación con la Showcase usa la malla fina y el estudio de extensión, la media.

## 5. Resultados y comparación

### 5.1 Comparación con la Technology Showcase

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/comparacion-showcase-oscuro.png">
  <img alt="Comparación de este modelo con el archivo original y con lo publicado" src="Figuras/comparacion-showcase.png">
</picture>

</div>

- **Archivo original:** el archivo de entrada que ANSYS entrega con el caso, resuelto sin cambios.
- **Valor publicado:** el que está escrito en las [figuras 25.11 y 25.13](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_tec/tecstentresults.html) de la Showcase.

**El modelo reproduce el archivo original en la variable principal.** El desplazamiento de la arteria difiere 0,3 % con el balón y 2,9 % con el stent, dentro del criterio de 5 %. En el stent la diferencia es de 7 %, equivalente a 0,003 mm.

**No reproduce las figuras publicadas, y el archivo original tampoco.** Resuelto sin cambios, ese archivo da 18,5 % menos en la arteria y 61 % más en el stent que lo publicado. La diferencia no proviene, entonces, de la reconstrucción. La [implementación del caso](../Implementaci%C3%B3n%20del%20caso#51-comparación-con-la-technology-showcase) llega a la misma conclusión con la malla original.

### 5.2 Posproceso

Con el balón, la expansión es uniforme, salvo cerca de los extremos restringidos. Con el stent implantado, el alambre soporta la pared y el tejido se desplaza hacia el interior de las celdas.

<div align="center">

| Con el balón | Con el stent implantado |
|:---:|:---:|
| ![Desplazamiento del vaso con el balón](Figuras/desplazamiento-balon.jpg) | ![Desplazamiento del vaso con el stent](Figuras/desplazamiento-stent.jpg) |

*Desplazamiento del vaso, en mm.*

</div>

Los esfuerzos máximos siguen la línea de contacto del alambre sobre la placa. La arteria está sometida a un nivel mucho menor: su máximo, 0,056 MPa, se ubica en los extremos restringidos. La placa, más rígida y en contacto directo, absorbe la mayor parte de la carga.

<div align="center">

| Placa y arteria | Solo la arteria |
|:---:|:---:|
| ![Esfuerzo de von Mises en el vaso](Figuras/von-mises-acero.jpg) | ![Esfuerzo de von Mises en la arteria](Figuras/von-mises-arteria.jpg) |

*Esfuerzo de von Mises con el stent implantado, en MPa. Cada figura tiene su propia escala.*

</div>

## 6. Extensión propia

### 6.1 Planteamiento

Primero se modificó una variable a la vez, con la malla media y el tubo completo. Después se comprobó el diseño propuesto en la implementación y se resolvió el flujo de sangre en el lumen deformado.

| Estudio | Variable modificada | Pregunta de diseño |
|---|---|---|
| Stent de Nitinol | Módulo elástico del alambre: de 200 a 75 GPa | ¿Conviene un metal menos rígido? |
| Acero elastoplástico | Modelo bilineal con fluencia a 207 MPa [3] | ¿Es válido el modelo elástico lineal? |
| Placa densa | Rigidez de la placa: de 2,19 a 12 MPa, valor de depósitos calcificados [2] | ¿Funciona el mismo stent en una lesión calcificada? |
| Diseño propuesto | Cobalto-cromo L605, alambre de 0,13 mm, radio nominal de 1,72 mm y placa modificada | ¿Se obtiene el mismo resultado con un modelo independiente? |
| Flujo en Fluent | Lumen deformado del diseño propuesto y lumen sin stent | ¿Es válida la estimación del caudal con la ley de Poiseuille? |

El caudal se estima con la ley de Poiseuille, $Q\propto r^4$, con la misma caída de presión y en los 15 mm que cubre el stent.

### 6.2 Stent de Nitinol

**El Nitinol transmite menos carga al tejido, con un radio de lumen ligeramente menor.** El esfuerzo máximo en la pared disminuye 17 % y el caudal, 5 % respecto al acero.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/acero-nitinol-oscuro.png">
  <img alt="Acero frente a Nitinol" src="Figuras/acero-nitinol.png">
</picture>

</div>

<div align="center">

<img src="Figuras/radio-eje.png" width="640" alt="Radio interno a lo largo del vaso con los dos metales">

*Radio interno a lo largo del vaso. La línea es el promedio en la circunferencia y la banda va del mínimo al máximo.*

</div>

El perfil oscila con el paso de los anillos: el radio es mayor junto al alambre y menor entre anillos. La implementación da el mismo comportamiento: 16 % menos esfuerzo en la pared y 5 % menos caudal.

<div align="center">

| Acero 316L | Nitinol |
|:---:|:---:|
| ![Esfuerzo de von Mises con acero](Figuras/von-mises-acero-media.jpg) | ![Esfuerzo de von Mises con Nitinol](Figuras/von-mises-nitinol.jpg) |

*Esfuerzo de von Mises con el stent implantado, en MPa. Cada figura tiene su propia escala.*

</div>

### 6.3 Acero elastoplástico

Con el modelo elástico el alambre alcanza 689 MPa, más de tres veces el límite de fluencia del acero 316L recocido, cercano a 207 MPa [3]. Se repitió la corrida con un modelo elastoplástico bilineal: fluencia de 207 MPa y módulo tangente de 692 MPa.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/acero-elastoplastico-oscuro.png">
  <img alt="Acero elástico lineal y elastoplástico" src="Figuras/acero-elastoplastico.png">
</picture>

</div>

**El modelo elástico es válido para el radio del lumen,** que cambia 0,5 %. **No lo es para el alambre,** porque predice un esfuerzo que el material no puede alcanzar. El retroceso adicional del stent se concentra en los anillos de los extremos, que solo están unidos a un anillo vecino.

<div align="center">

<img src="Figuras/radio-plasticidad.png" width="640" alt="Radio interno con acero elástico lineal y elastoplástico">

*Radio interno con el acero elástico lineal y con el elastoplástico.*

</div>

### 6.4 Placa densa

**El stent no se puede posicionar con la presión original.** Con 0,10 MPa, la placa densa alcanza 1,65 mm de radio, menos que los 1,75 del stent. Se requieren cerca de 0,26 MPa; la corrida se hizo con 0,35.

<div align="center">

<img src="Figuras/presion-radio.png" width="560" alt="Radio interno según la presión del balón">

*Radio interno según la presión del balón, con el modelo en Python.*

</div>

**Al retirar el balón, la placa comprime el stent y el alambre fluye.** El radio final es cercano al del vaso sin stent.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/placa-densa-oscuro.png">
  <img alt="Placa de referencia y placa densa" src="Figuras/placa-densa.png">
</picture>

</div>

<div align="center">

<img src="Figuras/radio-placa-densa.png" width="680" alt="Radio interno con las dos placas">

*Radio interno con las dos placas y el stent implantado.*

</div>

**Estrategia de solución.** Después de la fluencia el alambre conserva poca rigidez y la descarga presenta inestabilidades locales que el análisis estático no logra seguir. La descarga se resolvió con efectos de inercia y escalado de masa. La energía cinética no superó el 0,3 % de la energía de deformación y al final es 0,009 %, de modo que la solución es cuasiestática.

**Comprobación.** Los valores de la tabla se obtuvieron con el [modelo en APDL](Modelo%20en%20APDL), con el tubo completo. El mismo método, configurado en Mechanical, da 258 MPa y 7,4 % de deformación plástica. Un cuarto de tubo con simetría cíclica da el mismo radio medio, 1,624 mm. El [registro de iteraciones](Iteraciones/Placa%20densa) documenta los intentos anteriores, incluidos los que no convergieron.

### 6.5 Comprobación del diseño propuesto

La implementación propone, para una lesión calcificada, un stent de cobalto-cromo L605 con alambre de 0,13 mm y radio nominal de 1,72 mm, con la placa modificada antes de la implantación. La [selección de esos valores](../Implementaci%C3%B3n%20del%20caso#66-diámetro-del-alambre-y-radio-de-expansión) no se repite aquí. Se resolvió únicamente la configuración final, con la misma malla media, los mismos materiales y los mismos pasos de carga de la verificación a fatiga.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="Figuras/diseno-propuesto-oscuro.png">
  <img alt="Diseño propuesto en la implementación y en la reconstrucción" src="Figuras/diseno-propuesto.png">
</picture>

</div>

**El resultado en el vaso se confirma.** El radio del lumen y el aumento de caudal coinciden, y el esfuerzo en la pared difiere 1,5 %. La conclusión principal, un aumento de caudal de 24 %, no depende del modelo.

**El margen del alambre es menor.** La reconstrucción da 580 MPa en la fibra extrema, 6 % por encima del límite de fluencia de 547. El exceso se limita a 38 de los 2 612 elementos del alambre, en las coronas del primer y del último anillo. La deformación plástica registrada en los puntos de integración es nula en los dos modelos. No se ha determinado la causa de la diferencia; las candidatas son el trazado de la onda, el tipo de unión entre anillos y el elemento de viga.

**Consecuencia para el diseño.** El alambre trabaja cerca de la fluencia en los anillos de los extremos. El factor de seguridad a fatiga se mantiene por encima de la unidad en los dos modelos: entre 2,04 y 2,28 para una presión de 80 a 120 mmHg, y entre 1,52 y 1,69 con amplitud de presión de 100 mmHg.

<div align="center">

| Esfuerzo de von Mises en el vaso | Desplazamiento del stent |
|:---:|:---:|
| ![Esfuerzo de von Mises con el diseño propuesto](Figuras/von-mises-propuesta.jpg) | ![Desplazamiento del stent con el diseño propuesto](Figuras/stent-propuesta.jpg) |

*Diseño propuesto en el modelo reconstruido. Esfuerzo en MPa y desplazamiento en mm.*

</div>

### 6.6 Flujo de sangre en ANSYS Fluent

La ganancia de caudal se estimó con la ley de Poiseuille, que supone un tubo recto de sección circular. El lumen deformado no lo es: el radio cambia a lo largo del vaso y el tejido se desplaza hacia el interior de las celdas. Para comprobar la estimación se resolvieron las ecuaciones de Navier-Stokes en ANSYS Fluent, dentro del proyecto de Workbench.

**Modelo.** El dominio es el lumen deformado a presión sanguínea, tomado de los nodos de la pared interna en el paso 4. Se comparan dos geometrías: el vaso sin stent y el vaso con el diseño propuesto.

| Característica | Valor |
|---|---|
| Fluido | Sangre newtoniana e incompresible, $\rho=1060$ kg/m³ y $\mu=0{,}0035$ Pa·s |
| Régimen | Laminar y permanente; número de Reynolds de 60 a 180 |
| Entrada | Perfil parabólico de velocidad, con caudales de 30, 60 y 90 ml/min |
| Salida y pared | Presión manométrica nula; pared rígida sin deslizamiento |
| Malla | Hexaedros por barrido, con diez capas junto a la pared: 572 670 elementos con el diseño propuesto y 605 430 sin stent |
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

**El esfuerzo cortante en la pared disminuye al aumentar el radio.** A 60 ml/min, el promedio pasa de 1,04 a 0,90 Pa, 14 % menos. Su distribución reproduce la huella de las celdas del stent. El mínimo es 0,50 Pa a 60 ml/min y 0,28 Pa a 30 ml/min. Los valores menores a 0,4 Pa se asocian con zonas propensas a la aterosclerosis [7], de modo que con el caudal más bajo hay una zona de atención junto a la entrada del stent, donde el lumen se ensancha.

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

**Alcance.** Los alambres no se modelaron como obstáculos: el resultado describe el efecto de la forma del lumen, no la perturbación local junto a cada alambre. La implementación da el mismo resultado, con 23 a 25 % más de caudal ([sección 6.8](../Implementaci%C3%B3n%20del%20caso#68-flujo-de-sangre-en-ansys-fluent)).

### 6.7 Modelo de una dimensión en Python

Antes del contacto, la zona central del vaso es un tubo de dos capas con deformación axisimétrica. La forma débil queda en una dimensión y se resuelve con el método de Galerkin, cuadratura de Gauss-Legendre y Newton-Raphson:

$$\int_{R_i}^{R_o}\left(P_r\,\frac{d\,\delta u}{dR}+P_\theta\,\frac{\delta u}{R}\right)R\,dR=p\,(R_i+u_i)\,\delta u_i$$

| Expansión radial con el balón (mm) | Python | ANSYS, centro | Diferencia |
|---|---|---|---|
| Placa de referencia, 0,10 MPa | 0,3326 | 0,3380 | −1,6 % |
| Placa densa, 0,35 MPa | 0,2176 | 0,2224 | −2,2 % |

La diferencia es la esperada: el modelo supone deformación axial nula, y en ANSYS el vaso se acorta ligeramente. Con una presión muy pequeña, el programa difiere 0,0002 % de la solución analítica de Lamé. El código está en [Modelo en Python](Modelo%20en%20Python).

### 6.8 Limitaciones

- El Nitinol se modeló elástico lineal. No se incluye su superelasticidad, que es la razón principal para usarlo.
- El stent se introduce expandido y sin esfuerzos. No se simulan la expansión con el balón ni el endurecimiento que produce.
- La placa es un tubo homogéneo. Una lesión real es irregular y puede fracturarse.
- La rigidez de la placa modificada, 4 MPa, es un supuesto.
- El radio del vaso sin stent proviene del modelo en Python.
- En Fluent no se incluyen los alambres como obstáculos, la pared es rígida, el flujo es permanente y la sangre se trata como un fluido newtoniano.

## 7. Conclusiones

1. **El modelo construido desde cero reproduce el archivo original de ANSYS.** El desplazamiento de la arteria difiere 0,3 % con el balón y 2,9 % con el stent.
2. **El radio del lumen converge.** Cambia 0,3 % de la malla media a la fina. El esfuerzo máximo bajo el alambre depende de la malla.
3. **Las tendencias de la implementación se confirman.** El Nitinol reduce 17 % el esfuerzo en la pared y 5 % el caudal; la fluencia del acero cambia 0,5 % el radio; con una placa calcificada, el stent original aumenta el caudal solo 4 %.
4. **El diseño propuesto aumenta el caudal 24 % en los dos modelos.** Es el resultado principal del proyecto y no depende de la geometría, de la malla ni de las uniones usadas.
5. **El alambre del diseño propuesto trabaja cerca de la fluencia.** Los dos modelos dan 512 y 580 MPa, frente a un límite de 547. Conviene revisar los anillos de los extremos antes de una siguiente etapa de diseño.
6. **La ley de Poiseuille es suficiente para estimar el caudal.** Difiere 0,9 % o menos del flujo resuelto en ANSYS Fluent, que da 23 a 25 % más de caudal con el diseño propuesto.

## 8. Referencias

1. ANSYS, *Mechanical APDL Technology Showcase: Example Problems*, capítulo 25, "Cardiovascular Stent Simulation". [Ayuda de ANSYS](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_tec/tecstentresults.html).
2. J. Henriques, A. M. Amaro y A. P. Piedade. "Understanding Atherosclerosis Pathophysiology: Can Additive Manufacturing Be Helpful?" *Polymers* 15(3), 480, 2023. [doi:10.3390/polym15030480](https://doi.org/10.3390/polym15030480).
3. COMSOL. *Biomedical Stent*, Application Library. Propiedades del acero inoxidable del stent. [doc.comsol.com](https://doc.comsol.com/6.4/doc/com.comsol.help.models.nsm.biomedical_stent/biomedical_stent.html).
4. C. Lally, F. Dolan y P. J. Prendergast. "Cardiovascular stent design and vessel stresses: a finite element analysis". *Journal of Biomechanics* 38(8), 1574-1581, 2005. [doi:10.1016/j.jbiomech.2004.07.022](https://doi.org/10.1016/j.jbiomech.2004.07.022).
5. R. V. Marrey, R. Burgermeister, R. B. Grishaber y R. O. Ritchie. "Fatigue and life prediction for cobalt-chromium stents: A fracture mechanics analysis". *Biomaterials* 27, 2006. [www2.lbl.gov/ritchie](https://www2.lbl.gov/ritchie/Library/PDF/Cordis-Biomaterials.pdf). Propiedades del cobalto-cromo L605.
6. D. S. Pirateque Suárez, S. E. Bermudez Villarreal. *Análisis por elementos finitos de la implantación de un stent coronario en una arteria con placa*. [Implementación del caso](../Implementaci%C3%B3n%20del%20caso), 2026.
7. A. M. Malek, S. L. Alper y S. Izumo. "Hemodynamic shear stress and its role in atherosclerosis". *JAMA* 282(21), 2035-2042, 1999. [doi:10.1001/jama.282.21.2035](https://doi.org/10.1001/jama.282.21.2035).

## 9. Archivos y reproducibilidad

| Carpeta o documento | Contenido |
|---|---|
| [Informe técnico (PDF)](Documentos/Informe%20t%C3%A9cnico.pdf) | Este informe, con la misma estructura |
| [Registro de simulaciones (PDF)](Documentos/Registro%20de%20simulaciones.pdf) | Árbol de Mechanical, resultados y figuras de cada corrida |
| [Fundamento teórico (PDF)](Documentos/Fundamento%20te%C3%B3rico.pdf) | Deducción de las ecuaciones y comprobaciones |
| [Modelo en ANSYS](Modelo%20en%20ANSYS) | Scripts de SpaceClaim, Workbench y Mechanical |
| [Modelo de flujo en Fluent](../Modelo%20de%20flujo%20en%20Fluent) | Scripts del modelo de flujo y geometrías del lumen |
| [Modelo en APDL](Modelo%20en%20APDL) | El mismo modelo para Mechanical APDL: cuarto de tubo o tubo completo |
| [Modelo en Python](Modelo%20en%20Python) | Modelo de una dimensión y gráficas |
| [Resultados](Resultados) | Tablas de cada corrida |
| [Iteraciones](Iteraciones) | Registro de cada intento, incluidos los que no convergieron |
| [Documentos/Fuentes en LaTeX](Documentos/Fuentes%20en%20LaTeX) | Fuentes de los documentos |

<sub>Desarrollado con apoyo de Claude (Anthropic) en los scripts, las simulaciones y la redacción.</sub>
