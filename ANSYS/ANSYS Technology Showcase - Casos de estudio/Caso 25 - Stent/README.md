# Caso 25: implantación de un stent en una arteria con placa

*Effect of Stent Placement in Increasing Blood Flow. ANSYS Technology Showcase, capítulo 25, "Cardiovascular Stent Simulation".*

[Elementos Finitos](../../..) / [ANSYS](../..) / [ANSYS Technology Showcase: casos de estudio](..) / **Caso 25 - Stent**

| | |
|---|---|
| **Autores** | David Santiago Pirateque Suárez<br>Samuel Esteban Bermudez Villarreal |
| **Curso** | Aplicaciones de Elementos Finitos, 2026-1. Universidad Nacional de Colombia, sede Bogotá |
| **Tipo de análisis** | Estático no lineal: grandes deformaciones, hiperelasticidad, plasticidad y contacto |
| **Herramientas** | ANSYS Student 2027 R1 (Workbench, SpaceClaim, Mechanical y Fluent) y Python |
| **Informe** | [Informe técnico en línea](Implementaci%C3%B3n%20del%20caso) · [Informe técnico (PDF)](Implementaci%C3%B3n%20del%20caso/Documentos/Informe%20t%C3%A9cnico.pdf) |
| **Modelo independiente** | [Informe en línea](Reconstrucci%C3%B3n%20independiente%20del%20caso) · [Informe (PDF)](Reconstrucci%C3%B3n%20independiente%20del%20caso/Documentos/Informe%20t%C3%A9cnico.pdf) |

<div align="center">

![Desplazamiento del vaso con el stent implantado](Implementaci%C3%B3n%20del%20caso/Figuras/desplazamiento-stent.jpg)

*Desplazamiento del vaso con el stent implantado, en mm.*

</div>

## Resumen

Una placa aterosclerótica reduce el lumen de una arteria coronaria. En la angioplastia, un balón expande el vaso, se implanta un stent y, al retirar el balón, la pared se apoya sobre el alambre. El proyecto determina el radio final del lumen, del que depende el caudal, con un modelo de elementos finitos en ANSYS Mechanical.

El trabajo tiene cuatro partes: la implementación del caso de la *Technology Showcase* y su verificación contra el archivo original de ANSYS; el estudio de convergencia de malla; un estudio de diseño que termina en una propuesta de stent para una lesión calcificada, verificada a fatiga y con un modelo de flujo en ANSYS Fluent; y la comprobación de esa propuesta con un segundo modelo, construido desde cero. Un modelo propio en Python, de una dimensión, verifica la etapa del balón con una formulación independiente.

## Resultados principales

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

**Diseño propuesto para la lesión calcificada:** stent de cobalto-cromo L605, alambre de 0,13 mm y radio nominal de 1,72 mm, con la placa modificada antes de la implantación.

## Contenido del proyecto

| Carpeta | Contenido |
|---|---|
| [**Implementación del caso**](Implementaci%C3%B3n%20del%20caso) | Informe técnico del proyecto: formulación, modelo en ANSYS con la geometría, las uniones, el contacto y la malla del caso original, convergencia de malla, comparación con la Showcase, estudio de diseño, verificación a fatiga y flujo de sangre |
| [**Simulador en Python**](Simulador%20en%20Python) | Modelo propio de una dimensión, con verificación contra la solución de Lamé y contra ANSYS. Incluye un cuaderno que se ejecuta en Colab |
| [**Reconstrucción independiente del caso**](Reconstrucci%C3%B3n%20independiente%20del%20caso) | Informe del segundo modelo, construido desde cero sin usar el archivo original. Verifica el modelo de la implementación y comprueba el diseño propuesto |
| [**Modelo de flujo en Fluent**](Modelo%20de%20flujo%20en%20Fluent) | Scripts del modelo de flujo y geometrías del lumen, comunes a los dos informes |

Cada carpeta de modelo tiene la misma organización: `Documentos` (informes en PDF y sus fuentes en LaTeX), `Modelo en ANSYS` (scripts que construyen y resuelven el modelo) y `Figuras`.

## Descripción del problema

<div align="center">

<img src="Figuras/seccion-vaso.png" width="430" alt="Sección transversal del vaso, con radios en mm">

*Sección transversal antes de la expansión, con radios en mm. Los puntos indican el radio nominal del stent.*

</div>

| Parte | Geometría | Material |
|---|---|---|
| Arteria | Tubo de 2,1 a 2,5 mm de radio | Hiperelástico, Mooney-Rivlin de 5 parámetros |
| Placa | Tubo de 1,6 a 2,1 mm de radio, adherido a la arteria | Elástico lineal, E = 2,19 MPa |
| Stent | 10 anillos de alambre de 0,1 mm, radio de 1,75 mm y 15 mm de longitud | Acero 316L, E = 200 GPa |

| Paso de carga | Presión interna | Contacto con el stent | Etapa |
|---|---|---|---|
| 1 | 0 a 0,1 MPa | Inactivo | Expansión del vaso con el balón |
| 2 y 3 | 0,1 MPa | Se activa | Implantación del stent |
| 4 | 0,1 a 0,0133 MPa | Activo | Retiro del balón; queda la presión sanguínea |

El radio nominal del stent es mayor que el del lumen, por lo que la expansión previa con el balón es necesaria para posicionarlo. La formulación, las condiciones de contorno y las hipótesis del modelo están en el [informe técnico](Implementaci%C3%B3n%20del%20caso).

## Referencia

ANSYS, *Mechanical APDL Technology Showcase: Example Problems*, capítulo 25, "Cardiovascular Stent Simulation". [Caso original en la ayuda de ANSYS](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_tec/tecstentresults.html).

<sub>Desarrollado con apoyo de Claude (Anthropic) en los scripts, las simulaciones y la redacción.</sub>
