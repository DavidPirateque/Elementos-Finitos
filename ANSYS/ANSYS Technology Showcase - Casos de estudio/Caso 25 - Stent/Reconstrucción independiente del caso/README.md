# Reconstrucción independiente del caso

*Simulación no lineal de la colocación de un stent en una arteria con placa*

[Elementos Finitos](../../../..) / [ANSYS](../../..) / [ANSYS Technology Showcase: casos de estudio](../..) / [Caso 25 - Stent](..) / **Reconstrucción independiente del caso**

David Santiago Pirateque Suárez<br>
Samuel Esteban Bermudez Villarreal

> **Estado: en actualización.** Parte de las corridas de esta carpeta está pendiente de repetirse, de modo que sus resultados pueden cambiar. Los resultados vigentes del proyecto están en [implementación del caso](../Implementaci%C3%B3n%20del%20caso).

**[Informe técnico (PDF)](Documentos/Informe%20t%C3%A9cnico.pdf)** · **[Fundamento teórico (PDF)](Documentos/Fundamento%20te%C3%B3rico.pdf)** · **[Presentación (PDF)](Documentos/Presentaci%C3%B3n.pdf)** · **[Registro de simulaciones (PDF)](Documentos/Registro%20de%20simulaciones.pdf)**

<div align="center">

![Desplazamiento del vaso con el stent puesto](Figuras/desplazamiento-stent.jpg)

*Desplazamiento del vaso a presión sanguínea, en mm. El tejido se mete en las celdas del stent.*

</div>

## En qué se diferencia de la Showcase

Este modelo se inspira en el capítulo 25, pero no es una copia. La geometría, la malla y el contacto se hicieron desde cero, y eso permitió refinar la malla y probar otros materiales. El modelo fiel al original está en [implementación del caso](../Implementaci%C3%B3n%20del%20caso).

| | Reconstrucción | Showcase |
|---|---|---|
| Onda del alambre | Trazada con sus medidas; el largo difiere 0,3 % | Original |
| Unión entre anillos | 36 puentes de alambre | 36 uniones rígidas |
| Posición de las uniones | Girada 45° en 5 de los 9 espacios | Original |
| Viga del stent | BEAM188 | BEAM189 |

## Ficha del caso

| | |
|---|---|
| **Problema** | Una placa calcificada estrecha la arteria. Un balón la abre, se coloca el stent y el vaso se cierra sobre el alambre. |
| **Referencia** | *Technology Showcase* de ANSYS, capítulo 25 |
| **Análisis** | Estático, con grandes deformaciones, hiperelasticidad y contacto |
| **Software** | ANSYS Student 2027 R1 y Python |
| **Curso** | Aplicaciones de Elementos Finitos, 2026-1, Universidad Nacional de Colombia, sede Bogotá |
| **Profesores** | David Felipe Torres Arce y Diego Alexander Garzón Alvarado |

## Contenido

1. [Resultados principales](#1-resultados-principales)
2. [Modelo](#2-modelo)
3. [Verificación](#3-verificación)
4. [Extensiones](#4-extensiones)
5. [Limitaciones](#5-limitaciones)
6. [Archivos](#6-archivos)

## 1. Resultados principales

| Resultado | Valor |
|---|---|
| Diferencia con el archivo original de ANSYS en el desplazamiento del vaso | 0,3 % con el balón y 3,0 % con el stent |
| Diferencia con la figura publicada, con el stent | −20,9 % |
| Radio interno medio, sin stent y con stent de acero | 1,64 mm → 1,73 mm |
| Caudal estimado con stent de acero | +25 % si es elástico, +23 % si se incluye la plasticidad |
| Caudal estimado con stent de Nitinol | +19 %, con 17 % menos esfuerzo en el tejido |
| Esfuerzo máximo en el alambre | 690 MPa si es elástico, 230 MPa con plasticidad |
| Presión de balón que necesita una placa densa | 0,26 MPa, frente a 0,05 MPa en el caso base |

## 2. Modelo

| Parte | Geometría | Material | Elementos |
|---|---|---|---|
| Stent | Radio 1,75 mm, largo 15 mm, 10 anillos de 8 coronas, alambre de 0,1 mm | Acero 316L elástico, E = 200 GPa, ν = 0,3 | BEAM188 cuadrático |
| Placa | Radios de 1,6 a 2,1 mm | Elástica, E = 2,19 MPa, ν = 0,49 | SOLID185, B-bar |
| Arteria | Radios de 2,1 a 2,5 mm | Mooney-Rivlin de 5 parámetros | SOLID185, formulación mixta u-P |

**Secuencia de carga**

| Paso | Presión interna | Contacto | Qué representa |
|---|---|---|---|
| 1 | 0 → 0,1 MPa | Apagado | El balón abre el vaso |
| 2 y 3 | 0,1 MPa | Se activa | Se coloca el stent |
| 4 | 0,1 → 0,0133 MPa | Activo | Se retira el balón y queda la presión sanguínea |

**Condiciones de contorno**

- **Esenciales:** el desplazamiento y el giro promedio son nulos en los extremos de la arteria y del stent. La restricción es distribuida y permite que se abran en dirección radial.
- **Naturales:** la presión actúa sobre la pared interna y sigue su deformación. La superficie externa está libre.
- **Contacto:** sin fricción, entre el eje del alambre y la pared interna de la placa.

Las ecuaciones, con su deducción y sus comprobaciones, están en el [fundamento teórico](Documentos/Fundamento%20te%C3%B3rico.pdf).

## 3. Verificación

### Comparación con la Showcase

| Desplazamiento máximo | Este modelo, malla fina | Archivo original de ANSYS | Publicado | Diferencia con el archivo | Diferencia con lo publicado |
|---|---|---|---|---|---|
| Vaso con el balón | 0,356 mm | 0,355 mm | No publicado | +0,3 % | No publicado |
| Vaso con el stent | 0,147 mm | 0,151 mm | 0,186 mm | −3,0 % | −20,9 % |
| Stent | 0,041 mm | 0,038 mm | 0,024 mm | +7 % | +73 % |

- **Archivo original:** el archivo de entrada que ANSYS entrega con el caso, resuelto sin cambios.
- **Publicado:** los valores escritos en las [figuras 25.11 y 25.13](https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/ans_tec/tecstentresults.html).

La variable principal es el desplazamiento del vaso. Queda a 3 % o menos del archivo original, pero no dentro del 5 % de lo publicado. El archivo de ANSYS tampoco reproduce sus propias figuras: da 18,5 % menos en el vaso.

En las figuras publicadas el stent se encoge menos y la arteria queda más abierta, como se esperaría con un stent más rígido que el del archivo. Esta explicación no está comprobada.

El esfuerzo publicado, 0,380 MPa, está sin promediar entre elementos; el archivo resuelto da 0,263 MPa. Este modelo reporta el valor promediado, 0,224 MPa, así que no se compara directamente.

> **Corrección, 24 de diciembre de 2026.** Una versión anterior de esta página tomaba los valores del archivo resuelto como si fueran los publicados.

<div align="center">

![Esfuerzo de von Mises en el vaso](Figuras/von-mises-acero.jpg)

*Esfuerzo de von Mises a presión sanguínea, en MPa. Los máximos siguen la huella del alambre.*

</div>

### Convergencia de malla

| Malla | Nodos | Desplazamiento máximo | Radio interno medio | Esfuerzo máximo |
|---|---|---|---|---|
| Gruesa | 11.888 | 0,159 mm | 1,741 mm | 0,213 MPa |
| Media | 26.398 | 0,151 mm | 1,731 mm | 0,215 MPa |
| Fina | 64.984 | 0,147 mm | 1,726 mm | 0,224 MPa |

<div align="center">

![Convergencia de malla](Figuras/convergencia-malla.png)

</div>

El desplazamiento y el radio se estabilizan. El esfuerzo máximo aparece justo bajo el alambre y sigue creciendo al refinar, así que es un valor local.

### Modelo 1D en Python

Un cilindro de dos capas resuelto con el método de Galerkin reproduce la etapa del balón.

| Expansión interna | Modelo 1D | ANSYS, zona central | Diferencia |
|---|---|---|---|
| Placa del caso base, 0,10 MPa | 0,333 mm | 0,338 mm | −1,6 % |
| Placa densa, 0,35 MPa | 0,218 mm | 0,222 mm | −2,2 % |

## 4. Extensiones

### Stent de Nitinol

| Resultado con el stent puesto | Acero 316L | Nitinol | Cambio |
|---|---|---|---|
| Desplazamiento máximo del vaso | 0,151 mm | 0,129 mm | −14 % |
| Esfuerzo máximo en el vaso | 0,215 MPa | 0,178 MPa | −17 % |
| Desplazamiento máximo del stent | 0,043 mm | 0,077 mm | +77 % |
| Radio interno medio | 1,731 mm | 1,709 mm | −1,3 % |

<div align="center">

![Radio interno a lo largo del vaso](Figuras/radio-eje.png)

</div>

El Nitinol cede más: carga menos el tejido, a cambio de un paso de sangre un poco más estrecho. El caudal se estima con la ley de Poiseuille ($Q \propto r^4$) para una misma caída de presión.

<div align="center">

| Acero 316L | Nitinol |
|:---:|:---:|
| ![Von Mises con stent de acero](Figuras/von-mises-acero-media.jpg) | ![Von Mises con stent de Nitinol](Figuras/von-mises-nitinol.jpg) |

*Esfuerzo de von Mises a presión sanguínea, en MPa. Cada figura tiene su propia escala de color.*

</div>

### Placa densa

<div align="center">

![Radio interno según la presión del balón](Figuras/presion-radio.png)

</div>

Con E = 12 MPa, valor reportado para depósitos calcificados [2], la presión normal del balón lleva el radio interno solo a 1,65 mm y el stent, de 1,75 mm, no cabe. Con 0,35 MPa sí cabe, pero al desinflar el balón la placa aplasta el alambre:

| Con el stent puesto, acero elastoplástico | Placa del caso base | Placa densa |
|---|---|---|
| Radio interno medio | 1,722 mm | 1,624 mm |
| Radio interno sin stent | 1,635 mm | 1,607 mm |
| Caudal frente al vaso sin stent | +23 % | +4 % |
| Deformación plástica máxima del alambre | 2,5 % | 7,0 % |

<div align="center">

![Radio interno con las dos placas](Figuras/radio-placa-densa.png)

</div>

Con una placa tan rígida, este stent casi no mantiene abierto el vaso. El alambre se aplasta a saltos y el cálculo estático no los puede seguir, así que la descarga se resolvió [con inercia](Modelo%20en%20APDL). Un cuarto de tubo da el mismo radio. Llegar al resultado tomó ocho intentos, que están en el [registro de iteraciones](Iteraciones/Placa%20densa).

### Acero con plasticidad

El acero 316L recocido empieza a ceder cerca de 207 MPa [3], y en el modelo elástico el alambre llega a unos 690 MPa. Se repitió el caso base con un acero elastoplástico bilineal: fluencia de 207 MPa y módulo tangente de 692 MPa.

| Resultado con el stent puesto | Elástico | Elastoplástico | Cambio |
|---|---|---|---|
| Esfuerzo máximo en el alambre | 690 MPa | 230 MPa | |
| Deformación plástica máxima | – | 2,5 % | |
| Desplazamiento máximo del stent | 0,043 mm | 0,076 mm | +75 % |
| Desplazamiento máximo del vaso | 0,151 mm | 0,141 mm | −6 % |
| Radio interno medio | 1,731 mm | 1,722 mm | −0,5 % |

<div align="center">

![Radio interno con acero elástico y elastoplástico](Figuras/radio-plasticidad.png)

</div>

El stent cede sobre todo en los extremos. En el centro el vaso queda casi igual de abierto.

## 5. Limitaciones

- **Placa densa con inercia.** La masa se multiplicó por 10.000 para que el cálculo siga los saltos. La energía cinética es muy pequeña y el resultado se lee como estático.
- **Nitinol elástico.** No incluye superelasticidad.
- **Colocación simplificada.** El stent aparece en su diámetro final y sin esfuerzos.
- **Geometría ideal.** La placa y la arteria son cilindros concéntricos, y el flujo de sangre no se resuelve.

## 6. Archivos

| Carpeta | Contenido |
|---|---|
| [Documentos](Documentos) | Informe, fundamento teórico y presentación en PDF. Las fuentes en LaTeX están en **Fuentes en LaTeX**. |
| [Modelo en ANSYS](Modelo%20en%20ANSYS) | Scripts de SpaceClaim, Workbench y Mechanical, con instrucciones para correrlos |
| [Modelo en APDL](Modelo%20en%20APDL) | El mismo modelo para Mechanical APDL: cuarto de tubo o tubo completo |
| [Modelo en Python](Modelo%20en%20Python) | Modelo 1D y gráficas |
| [Resultados](Resultados) | Tablas de cada corrida |
| [Iteraciones](Iteraciones) | Registro de cada intento con la placa normal y la densa, hasta converger |
| [Figuras](Figuras) | Imágenes del informe y de la presentación |

## Referencias

1. ANSYS, *Mechanical APDL Technology Showcase: Example Problems*, cap. 25, "Cardiovascular Stent Simulation".
2. J. Henriques, A. M. Amaro y A. P. Piedade, "Understanding Atherosclerosis Pathophysiology: Can Additive Manufacturing Be Helpful?", *Polymers*, 15(3), 480, 2023. [doi:10.3390/polym15030480](https://doi.org/10.3390/polym15030480)
3. COMSOL, *Biomedical Stent*, Application Library. [Documentación](https://doc.comsol.com/6.4/doc/com.comsol.help.models.nsm.biomedical_stent/biomedical_stent.html)
4. C. Lally, F. Dolan y P. J. Prendergast, "Cardiovascular stent design and vessel stresses: a finite element analysis", *Journal of Biomechanics*, 38(8), 1574–1581, 2005. [doi:10.1016/j.jbiomech.2004.07.022](https://doi.org/10.1016/j.jbiomech.2004.07.022)

<sub>Desarrollado con apoyo de Claude (Anthropic) en los scripts, las simulaciones y la redacción.</sub>
