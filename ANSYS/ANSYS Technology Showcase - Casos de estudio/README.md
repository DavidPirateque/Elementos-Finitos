# ANSYS Technology Showcase: casos de estudio

[Elementos Finitos](../..) / [ANSYS](..) / **ANSYS Technology Showcase: casos de estudio**

*ANSYS Technology Showcase* es la colección de problemas de ingeniería que ANSYS publica ya resueltos. **Esta carpeta reúne varios casos de estudio de esa colección, uno por carpeta.** El primero es el 25, el del stent, y se irán agregando más. El número es el del capítulo en la colección.

Cada caso se compara con los resultados publicados y se amplía con un estudio propio.

## Casos resueltos

| Caso | Nombre | Qué se estudia | Autores |
|---|---|---|---|
| 25 | [Stent en una arteria con placa](Caso%2025%20-%20Stent) | Radio final del lumen de una arteria con placa tras implantar un stent, y diseño para una lesión calcificada | David Santiago Pirateque Suárez<br>Samuel Esteban Bermudez Villarreal |

## Organización de cada caso

La página de cada caso presenta el problema, los resultados principales y el contenido. Cada caso tiene estas carpetas:

| Carpeta | Contenido |
|---|---|
| **Implementación del caso** | Informe técnico: formulación, modelo en ANSYS, convergencia de malla, comparación con la Showcase y estudio de extensión |
| **Simulador en Python** | Modelo propio simplificado, para verificar los resultados con una formulación independiente |
| **Reconstrucción independiente del caso** | Modelo construido desde cero a partir de la descripción del caso |

Dentro de ellas, `Documentos` contiene los informes en PDF con sus fuentes en LaTeX; `Modelo en ANSYS`, los scripts que construyen y resuelven el modelo; y `Figuras`, las imágenes.
