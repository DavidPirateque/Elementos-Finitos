# Caso 25: stent en una arteria con placa

*Effect of Stent Placement in Increasing Blood Flow*

[Elementos Finitos](../../..) / [ANSYS](../..) / [ANSYS Technology Showcase: casos de estudio](..) / **Caso 25 - Stent**

Samuel Esteban Bermudez Villarreal y David Santiago Pirateque Suárez

![Desplazamiento del vaso con el stent puesto](Implementaci%C3%B3n%20del%20caso/Figuras/desplazamiento-stent.jpg)

*Desplazamiento del vaso con el stent puesto, en mm.*

## De qué trata

Una placa calcificada se pega por dentro a la arteria y deja menos espacio para la sangre. El tratamiento tiene tres momentos:

1. Un balón se infla y empuja la placa hacia afuera.
2. Se coloca el stent, una malla de alambre de acero.
3. Se retira el balón. La arteria trata de cerrarse y queda recostada en el alambre.

La pregunta del caso es **cuánto queda abierta la arteria**. Importa mucho, porque el caudal crece con el radio a la cuarta: un 5 % más de radio da un 22 % más de caudal.

## Cómo está planteado

<img src="Figuras/seccion-vaso.png" width="430" alt="Sección transversal del vaso, con radios en mm">

*Sección transversal antes de inflar, con radios en mm. Los puntos marcan el radio que tiene el stent ya abierto.*

| Parte | Cómo se representa | Material |
|---|---|---|
| Arteria | Tubo de 2,1 a 2,5 mm de radio | Hiperelástico: se endurece al estirarse |
| Placa | Tubo de 1,6 a 2,1 mm de radio, pegado a la arteria | Elástico, E = 2,19 MPa |
| Stent | 10 anillos de alambre de 0,1 mm, con radio de 1,75 mm y 15 mm de largo | Acero 316L elástico, E = 200 GPa |

El stent tiene un radio mayor que el paso de sangre. Por eso hay que inflar primero: sin inflar, no cabe.

<img src="Figuras/secuencia-carga.png" width="560" alt="Presión interna en cada paso de carga">

| Paso | Presión interna | Contacto con el stent | Qué representa |
|---|---|---|---|
| 1 | 0 a 0,1 MPa | Apagado | El balón abre el vaso |
| 2 y 3 | 0,1 MPa | Se activa | Se coloca el stent |
| 4 | 0,1 a 0,0133 MPa | Activo | Se retira el balón y queda la presión sanguínea |

En los extremos, la arteria y el stent no se trasladan ni giran en promedio, pero pueden abrirse. La cara externa de la arteria está libre.

## Por qué es difícil

El problema es no lineal por tres razones:

- La pared se deforma mucho frente a su espesor.
- La arteria se endurece al estirarse.
- El contacto con el alambre aparece a mitad del cálculo.

## Qué simplifica

- La placa y la arteria son tubos concéntricos de espesor uniforme.
- El balón es una presión, no un cuerpo.
- El stent aparece ya abierto y sin esfuerzos.
- No hay fricción ni flujo de sangre.

## Cómo se resolvió

El caso se resolvió de dos maneras en ANSYS y con un modelo propio en Python. Cada una tiene su carpeta.

| Carpeta | Qué es | Para qué sirve |
|---|---|---|
| [**Implementación del caso**](Implementaci%C3%B3n%20del%20caso) | El stent, las uniones, el contacto y la malla del modelo original, armados en Workbench y Mechanical | Comprobar cuánto se acerca a los resultados publicados |
| [**Reconstrucción independiente del caso**](Reconstrucci%C3%B3n%20independiente%20del%20caso) | Un modelo construido desde cero a partir del caso | Estudiar la malla y las extensiones: Nitinol, acero elastoplástico, placa densa y un modelo en Python |
| [**Simulador en Python**](Simulador%20en%20Python) | Un modelo propio de una dimensión, con un cuaderno que se ejecuta en Colab | Verificar la etapa del balón con una formulación independiente y recorrer variables de diseño en segundos |

## Referencia

ANSYS, *Mechanical APDL Technology Showcase: Example Problems*, capítulo 25, "Cardiovascular Stent Simulation". [Caso original en la ayuda de ANSYS](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_tec/tecstentresults.html).
