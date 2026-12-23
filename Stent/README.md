# Colocación de un stent en una arteria con placa

Samuel Esteban Bermudez Villarreal y David Santiago Pirateque Suárez

**[Informe en PDF](informe/informe.pdf)** · **[Presentación](presentacion/presentacion.pdf)**

Proyecto del curso Aplicaciones de Elementos Finitos, 2026-1, Universidad Nacional de Colombia, sede Bogotá. Profesores: David Felipe Torres Arce y Diego Alexander Garzón Alvarado.

Una placa calcificada estrecha la arteria. El balón la abre, se coloca el stent y, al bajar la presión, el vaso se cierra sobre el alambre. Este trabajo reproduce el capítulo 25 del *Technology Showcase* de ANSYS con un modelo hecho desde cero (geometría, malla, contacto y cargas) y estudia qué cambia con otro material de stent y con una placa más rígida.

![Desplazamiento del vaso con el stent puesto](figuras/desplazamiento-stent.jpg)

*Desplazamiento del vaso a presión sanguínea, en mm. El tejido se mete en las celdas del stent.*

## Resultados principales

- El desplazamiento máximo con el stent puesto es 0,147 mm con la malla más fina, a 3,0 % del valor publicado (0,151 mm). Con el balón inflado la diferencia es de 0,3 %.
- El stent de acero deja un radio interno medio de 1,73 mm, frente a 1,64 mm sin stent. Según la ley de Poiseuille, eso equivale a cerca de 25 % más caudal.
- Con Nitinol el esfuerzo máximo en el tejido baja 17 %, pero el stent cede más y la ganancia de caudal queda en 19 %.
- Con una placa densa, los 0,1 MPa del balón no alcanzan: hacen falta unos 0,26 MPa para que el stent quepa.
- El alambre supera la fluencia del acero 316L incluso en el caso base, así que el stent elástico del caso original es una simplificación importante.

## Modelo

| Parte | Geometría | Material | Elementos |
|---|---|---|---|
| Stent | Radio 1,75 mm, largo 15 mm, 10 anillos de 8 coronas, alambre de 0,1 mm | Acero 316L elástico, E = 200 GPa, ν = 0,3 | BEAM188 cuadrático |
| Placa | Radios de 1,6 a 2,1 mm | Elástica, E = 2,19 MPa, ν = 0,49 | SOLID185, B-bar |
| Arteria | Radios de 2,1 a 2,5 mm | Mooney-Rivlin de 5 parámetros | SOLID185, formulación mixta u-P |

La placa y la arteria miden 21 mm y comparten los nodos de su interfaz. El análisis es estático, con grandes deformaciones, y tiene cuatro pasos:

1. **Balón:** la presión interna sube a 0,1 MPa. El contacto con el stent está apagado.
2. **Colocación, pasos 2 y 3:** se activa el contacto entre el alambre y la placa, con la presión constante.
3. **Presión sanguínea, paso 4:** la presión baja a 13,3 kPa (100 mmHg) y el vaso se apoya en el stent.

El equilibrio sin fuerzas de cuerpo, $\nabla\cdot\boldsymbol\sigma = \mathbf 0$, se resuelve en su forma débil sobre la configuración deformada:

```math
\int_{v} \boldsymbol\sigma : \delta\boldsymbol\varepsilon \, dv = -\int_{a_i} p \, \mathbf n\cdot\delta\mathbf u \, da + \delta W_{\text{contacto}}
```

- **Condiciones esenciales:** el desplazamiento y el giro promedio son nulos en los extremos de la arteria y del stent. La restricción es distribuida (MPC), de modo que los extremos pueden abrirse en dirección radial.
- **Condiciones naturales:** la presión $p$ actúa sobre la pared interna y sigue su deformación. La superficie externa está libre.
- **Contacto:** sin fricción, entre el eje del alambre (CONTA177) y la pared interna de la placa (TARGE170).

## Comparación con el Technology Showcase

| Resultado | Este modelo, malla fina | Showcase | Diferencia |
|---|---|---|---|
| Desplazamiento máximo con el balón | 0,356 mm | 0,355 mm | 0,3 % |
| Desplazamiento máximo con el stent | 0,147 mm | 0,151 mm | −3,0 % |
| Esfuerzo de von Mises máximo con el stent | 0,224 MPa | 0,263 MPa | −15 % |
| Desplazamiento máximo del stent | 0,041 mm | 0,024 mm | +73 % |

El desplazamiento del vaso, que es la variable principal, queda dentro del 5 %. Hay dos cifras que no coinciden:

- **Esfuerzo máximo.** Al resolver el archivo de entrada original del Showcase obtuvimos 0,214 MPa, prácticamente lo mismo que da este modelo con una malla de densidad parecida (0,215 MPa). La diferencia no viene entonces de haber rehecho el modelo.
- **Desplazamiento del stent.** El máximo aparece en las coronas de los dos extremos; el promedio en todo el stent es 0,026 mm. No identificamos la causa de esta diferencia.

![Esfuerzo de von Mises en el vaso](figuras/von-mises-acero.jpg)

*Esfuerzo de von Mises a presión sanguínea, en MPa. Los máximos siguen la huella del alambre.*

![Desplazamiento del stent](figuras/stent.jpg)

*Desplazamiento del stent, en mm. Los extremos ceden más que el centro.*

## Convergencia de malla

| Malla | Divisiones (circunferencia × espesor de cada capa × largo) | Nodos | Desplazamiento máximo | Radio interno medio | Esfuerzo máximo |
|---|---|---|---|---|---|
| Gruesa | 20 × 2 × 66 | 11.888 | 0,159 mm | 1,741 mm | 0,213 MPa |
| Media | 30 × 3 × 100 | 26.398 | 0,151 mm | 1,731 mm | 0,215 MPa |
| Fina | 44 × 4 × 150 | 64.984 | 0,147 mm | 1,726 mm | 0,224 MPa |

![Convergencia de malla](figuras/convergencia-malla.png)

De la malla media a la fina, el desplazamiento cambia 2,6 % y el radio interno 0,3 %. El esfuerzo máximo todavía sube 4,2 %: aparece en el punto de contacto con el alambre y sigue creciendo al refinar, así que conviene leerlo como un valor local y no como un resultado convergido.

![Malla fina](figuras/malla-fina.jpg)

También se cambió la formulación del contacto, de Lagrange normal a Lagrange aumentado. En la malla media el desplazamiento varió 0,1 % y el esfuerzo 0,3 %.

## Extensión 1: stent de Nitinol

Se cambió el acero por Nitinol en fase austenítica (E = 75 GPa, ν = 0,33), con la malla media y todo lo demás igual.

| Resultado con el stent puesto | Acero 316L | Nitinol | Cambio |
|---|---|---|---|
| Desplazamiento máximo del vaso | 0,151 mm | 0,129 mm | −14 % |
| Esfuerzo máximo en el vaso | 0,215 MPa | 0,178 MPa | −17 % |
| Desplazamiento máximo del stent | 0,043 mm | 0,077 mm | +77 % |
| Radio interno medio | 1,731 mm | 1,709 mm | −1,3 % |
| Caudal respecto al vaso sin stent | +25 % | +19 % | |

![Radio interno a lo largo del vaso](figuras/radio-eje.png)

El stent menos rígido carga menos el tejido, a cambio de dejar el vaso un poco más cerrado. El caudal es una estimación con la ley de Poiseuille ($Q \propto r^4$) para una misma caída de presión.

| Acero 316L | Nitinol |
|---|---|
| ![Von Mises con stent de acero](figuras/von-mises-acero-media.jpg) | ![Von Mises con stent de Nitinol](figuras/von-mises-nitinol.jpg) |

*Esfuerzo de von Mises a presión sanguínea, en MPa. Cada figura tiene su propia escala de color.*

## Extensión 2: placa densa

Con E = 12 MPa y ν = 0,30, valor reportado para depósitos calcificados [2], la presión normal del balón lleva el radio interno solo a 1,65 mm. El stent tiene 1,75 mm de radio: no cabe sin quedar metido en la placa.

![Radio interno según la presión del balón](figuras/presion-radio.png)

Con 0,35 MPa el vaso llega a 1,82 mm y el stent cabe. Al bajar la presión, la solución dejó de converger cuando faltaba cerca de 14 % de la descarga. En ese punto el esfuerzo en el alambre ya era de unos 1.790 MPa, muy por encima de lo que resiste el acero 316L. Los valores del paso 4 de este caso son parciales y no se usan como resultado.

## Modelo 1D en Python

Para revisar el paso del balón de forma independiente se programó un modelo radial de elementos finitos ([`modelo-1d/cilindro.py`](modelo-1d/cilindro.py)) con el método de Galerkin: cilindro de dos capas, longitud constante, grandes deformaciones, los mismos materiales y elementos lineales, cuadráticos o cúbicos.

| Caso | Expansión interna, modelo 1D | ANSYS, zona central | Diferencia |
|---|---|---|---|
| Placa del Showcase, 0,10 MPa | 0,333 mm | 0,338 mm | −1,6 % |
| Placa densa, 0,35 MPa | 0,218 mm | 0,222 mm | −2,2 % |

El modelo 1D supone que el vaso no cambia de longitud. Si se le permite acortarse sin fuerza axial, la expansión del primer caso sube a 0,370 mm, y el valor de ANSYS queda entre los dos extremos, como corresponde a un vaso sujeto solo en sus puntas.

![Convergencia del modelo 1D](figuras/convergencia-1d.png)

## Limitaciones

- **Stent elástico.** En el caso base el esfuerzo máximo en el alambre es de unos 690 MPa, y el 316L recocido empieza a ceder cerca de 207 MPa [4]. Falta repetir los casos con plasticidad.
- **Colocación simplificada.** El stent aparece en su diámetro final, sin esfuerzos. No se simula cómo se comprime en el catéter ni cómo lo abre el balón.
- **Nitinol elástico.** No incluye superelasticidad.
- **Geometría ideal.** La placa y la arteria son cilindros concéntricos, y el flujo de sangre no se resuelve.

## Archivos

- [`ansys/`](ansys): scripts de SpaceClaim, Workbench y Mechanical (ANSYS Student 2027 R1). Se corren en orden numérico: `02`, `05` y `07` desde Workbench, que llaman a `01`, `04` y `06`; luego `08`, `09` y `10` desde Mechanical. Antes hay que cambiar la carpeta `DIR` al inicio de cada archivo.
- [`modelo-1d/`](modelo-1d): modelo en Python y gráficas (`python graficas.py`, con NumPy y Matplotlib).
- [`resultados/`](resultados): mínimos, máximos y promedios de cada corrida, y radio interno a lo largo del vaso.
- [`informe/`](informe) y [`presentacion/`](presentacion): documentos en PDF y sus fuentes en LaTeX.

## Referencias

1. ANSYS, *Mechanical APDL Technology Showcase: Example Problems*, cap. 25, "Cardiovascular Stent Simulation".
2. J. Henriques, A. M. Amaro y A. P. Piedade, "Understanding Atherosclerosis Pathophysiology: Can Additive Manufacturing Be Helpful?", *Polymers*, 15(3), 480, 2023. [doi:10.3390/polym15030480](https://doi.org/10.3390/polym15030480)
3. C. Lally, F. Dolan y P. J. Prendergast, "Cardiovascular stent design and vessel stresses: a finite element analysis", *Journal of Biomechanics*, 38(8), 1574–1581, 2005. [doi:10.1016/j.jbiomech.2004.07.022](https://doi.org/10.1016/j.jbiomech.2004.07.022)
4. COMSOL, *Biomedical Stent*, Application Library: propiedades del acero inoxidable del stent. [Documentación](https://doc.comsol.com/6.4/doc/com.comsol.help.models.nsm.biomedical_stent/biomedical_stent.html)

<sub>Desarrollado con apoyo de Claude (Anthropic) en los scripts, las simulaciones y la redacción.</sub>
