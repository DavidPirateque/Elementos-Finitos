# Taller 3: ecuaciones diferenciales en 1D con elementos finitos

Dos problemas resueltos en Python con el método de Galerkin y elementos lineales, cuadráticos y cúbicos.

**[Informe (PDF)](Informe.pdf)** · **[Cuaderno con el código](Taller3.ipynb)**

## Reactor de flujo pistón

Tres especies con reacciones reversibles acopladas, difusión y convección. A la salida quedan 3,912 mol/L de A, 3,759 de B y 1,420 de C. La suma se mantiene en 9,091 mol/L, como exige el balance de masa.

<div align="center">

![Concentraciones y convergencia](figuras/reactor.png)

</div>

## Cable colgante

Se busca por bisección la tensión horizontal de un cable de 60 m con carga variable y peso propio.

<div align="center">

![Cable colgante](figuras/cable.png)

</div>

| Caso | T₀ con elementos finitos | T₀ analítica |
|---|---|---|
| Con peso propio | 84 984,2 N | 84 984,18 N |
| Sin peso propio | 78 984,0 N | 78 984,18 N |

**Corrección sobre la entrega original.** La carga tenía el signo contrario en la forma débil y faltaba la reacción vertical en el apoyo A. La tensión daba 103 771 N y la curva salía inclinada en B, donde debe ser horizontal.

## Autores

David Santiago Pirateque Suárez<br>
Samuel Esteban Bermudez Villarreal

Las funciones base parten de las guías del curso, del profesor David Felipe Torres Arce. La revisión se hizo con apoyo de Claude (Anthropic).
