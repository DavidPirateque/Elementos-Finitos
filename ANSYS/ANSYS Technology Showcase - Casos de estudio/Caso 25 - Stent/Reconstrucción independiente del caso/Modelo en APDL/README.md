# Modelo en Mechanical APDL

El mismo modelo de [Modelo en ANSYS](../Modelo%20en%20ANSYS), escrito directamente para el motor de cálculo de ANSYS. Permite resolver un cuarto del tubo o el tubo completo.

| Archivo | Qué hace |
|---|---|
| `stent_apdl.py` | Escribe los archivos de entrada (`.inp`) de cada caso |

```
python stent_apdl.py
MAPDL.exe -b -np 4 -j normal -i normal.inp -o normal.out
```

## Simetría cíclica

El stent se repite cada 90 grados: 2 de las 8 coronas de cada anillo y una de las 4 uniones. Las caras del corte se acoplan con una rotación de 90 grados. La limitación es que el modelo no admite deformaciones que rompan esa simetría.

Con la placa normal y acero elastoplástico, el cuarto reproduce el tubo completo:

| Resultado con el stent implantado | Tubo completo | Cuarto de tubo | Diferencia |
|---|---|---|---|
| Radio interno medio | 1,722 mm | 1,721 mm | −0,1 % |
| Desplazamiento máximo del vaso | 0,141 mm | 0,140 mm | −0,8 % |
| Desplazamiento máximo del stent | 0,076 mm | 0,074 mm | −2,9 % |
| Esfuerzo máximo en el alambre | 230 MPa | 228 MPa | −0,8 % |
| Tiempo de cálculo | 64 min | 3 min | |

## Cálculo dinámico para la placa densa

Con la placa densa, la descarga presenta inestabilidades locales que el análisis estático no logra seguir. En el paso 4 se activa la inercia, con la masa multiplicada por 10.000 y un esquema que disipa las vibraciones (`TINTP,QUAS`). Para verificar que la solución es cuasiestática se revisa la energía cinética: no superó el 0,3 % de la energía de deformación y al final es 0,009 %.

Con la placa densa se resolvieron las dos versiones y el radio medio es el mismo, 1,624 mm. La [comparación completa](../Iteraciones/Placa%20densa#tubo-completo-frente-al-cuarto) está en el registro de iteraciones.
