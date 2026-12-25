# Implementación del caso

*Stent en una arteria con placa, capítulo 25, armado en Workbench, SpaceClaim y Mechanical*

[Elementos Finitos](../../../..) / [ANSYS](../../..) / [ANSYS Technology Showcase: casos de estudio](../..) / [Caso 25 - Stent](..) / **Implementación del caso**

Samuel Esteban Bermudez Villarreal y David Santiago Pirateque Suárez

**[Comprensión del caso (PDF)](Documentos/01%20Comprensi%C3%B3n%20del%20caso.pdf)** · **[Implementación y verificación (PDF)](Documentos/02%20Implementaci%C3%B3n%20y%20verificaci%C3%B3n.pdf)** · **[Estudio de extensión (PDF)](Documentos/03%20Estudio%20de%20extensi%C3%B3n.pdf)** · **[Informe técnico completo (PDF)](Documentos/Informe%20t%C3%A9cnico.pdf)** · **Registro de simulaciones: [corridas 1 a 6 (PDF)](Documentos/Registro%20de%20simulaciones%20-%20Parte%201.pdf) y [corridas 7 a 12 (PDF)](Documentos/Registro%20de%20simulaciones%20-%20Parte%202.pdf)** · **[Caso original en la ayuda de ANSYS](https://ansyshelp.ansys.com/public/Views/Secured/corp/v252/en/ans_tec/tecstentresults.html)**

## Resultado

![Comparación de este modelo con el archivo original y con lo publicado](Figuras/comparacion-showcase.png)

- **Archivo original:** el archivo de entrada que ANSYS distribuye con la Showcase, resuelto sin cambios.
- **Publicado:** el valor que aparece en el capítulo 25.

| Con el balón | Con el stent implantado |
|---|---|
| ![Desplazamiento del vaso con el balón](Figuras/desplazamiento-balon.jpg) | ![Desplazamiento del vaso con el stent](Figuras/desplazamiento-stent.jpg) |

*Desplazamiento del vaso, en mm.*

| Esfuerzo de von Mises | Desplazamiento del stent |
|---|---|
| ![Esfuerzo de von Mises en el vaso](Figuras/von-mises.jpg) | ![Desplazamiento del stent](Figuras/stent.jpg) |

*Con el stent implantado. Esfuerzo en MPa y desplazamiento en mm.*

## Correspondencia con el modelo original

| | |
|---|---|
| Stent | 10 anillos, por los mismos puntos del modelo original |
| Uniones entre anillos | 36 uniones rígidas, en los mismos nodos |
| Elementos | 1.760 vigas BEAM189 y 18.000 hexaedros SOLID185, igual que el original |
| Contacto | Las mismas opciones y constantes |
| Diferencia máxima entre nodos | 0,00009 mm |

![Malla del vaso](Figuras/malla.jpg)

## Convergencia de malla

![Resultados con las tres mallas](Figuras/convergencia-malla.png)

| Malla media | Malla fina |
|---|---|
| ![Desplazamiento del vaso, malla media](Figuras/desplazamiento-stent.jpg) | ![Desplazamiento del vaso, malla fina](Figuras/desplazamiento-stent-malla-fina.jpg) |

*Desplazamiento del vaso con el stent implantado, en mm.*

## Estudio de extensión

### Stent de Nitinol

![Acero frente a Nitinol](Figuras/acero-nitinol.png)

![Radio interno a lo largo del vaso con los dos metales](Figuras/radio-acero-nitinol.png)

### Acero elastoplástico

![Acero elástico lineal y elastoplástico](Figuras/acero-que-cede.png)

### Placa densa

![Placa normal y placa densa](Figuras/placa-densa.png)

![Radio interno con las dos placas](Figuras/radio-placa-densa.png)

### Alternativas para la placa calcificada

![Seis combinaciones de placa, metal, diámetro del alambre y radio nominal](Figuras/solucion-placa-densa.png)

![Radio interno con las cuatro alternativas de placa y metal](Figuras/radio-alternativas.png)

### Selección del diseño

![Cuatro combinaciones de diámetro del alambre y radio nominal](Figuras/seleccion-del-diseno.png)

| Esfuerzo de von Mises en el vaso | Desplazamiento del stent |
|---|---|
| ![Esfuerzo de von Mises con el diseño propuesto](Figuras/von-mises-propuesta.jpg) | ![Desplazamiento del stent con el diseño propuesto](Figuras/stent-propuesta.jpg) |

*Diseño propuesto: placa modificada, cobalto-cromo L605, alambre de 0,13 mm y radio nominal de 1,72 mm. Esfuerzo en MPa y desplazamiento en mm.*

### Verificación a fatiga

![Diagrama de Goodman del diseño propuesto](Figuras/fatiga.png)

*Criterio de Goodman modificado para 4 × 10⁸ ciclos, con presión pulsátil de 80 a 120 mmHg. Propiedades del material: [Marrey y otros, 2006](https://www2.lbl.gov/ritchie/Library/PDF/Cordis-Biomaterials.pdf).*

### Modelo propio en Python

![Efecto de la rigidez del metal](Figuras/rigidez-del-metal.png)

*Línea: [modelo en Python](../Simulador%20en%20Python). Puntos: corridas en ANSYS.*

## El modelo en Mechanical

![Árbol del modelo resuelto](Figuras/arbol-mechanical.png)

*Árbol completo de la corrida base, de arriba hacia abajo.*

## Archivos

| Carpeta | Contenido |
|---|---|
| [Modelo en ANSYS](Modelo%20en%20ANSYS) | Scripts que construyen y resuelven el modelo |
| [Documentos](Documentos) | Las tres partes del estudio, el informe técnico completo y el registro de las doce simulaciones |
| [Figuras](Figuras) | Imágenes de esta página |

El archivo original (`stent.cdb`) no se incluye porque es de ANSYS. Con una copia propia, [`00_extrae_stent.py`](Modelo%20en%20ANSYS/00_extrae_stent.py) saca los puntos del stent y las uniones.
