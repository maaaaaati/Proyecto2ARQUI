# AC2 · Ficha de vigilancia tecnológica

**Estudiante:** Matías Camacho Abarca (Integrante 3)
**Fecha:** 28 noviembre 2026

## Tecnología 1 · Arm SME (Scalable Matrix Extension)

- **Qué es:** extensión de Armv9-A que agrega un registro bidimensional (ZA) y operaciones de producto externo para multiplicar matrices directamente. Complementa a SVE/SVE2.
- **Por qué importa:** GEMM es justamente el núcleo que SME acelera. En E3 y E6, el VL largo de SVE dio la mejor relación rendimiento/costo; SME es el paso siguiente de esa tendencia en procesadores para IA en el borde.
- **Cómo contribuye a mi aprendizaje:** entender por qué un kernel vectorial 1D se queda corto frente a uno de producto externo, y qué limita a mi `gemm_omp_sve`.
- **Fuente:** [1]

## Tecnología 2 · Biblioteca estándar de gem5 (`gem5.components`)

- **Qué es:** la forma moderna de configurar simulaciones en gem5 con componentes (placas, procesadores, jerarquías de caché), en lugar de los scripts `configs/deprecated/example/se.py` que usamos.
- **Por qué importa:** gem5 v26 ya marca `se.py` como *deprecated*. Los proyectos nuevos deberían usar la biblioteca estándar.
- **Cómo contribuye a mi aprendizaje:** herramienta necesaria para poder simular el funcionamiento de procesadores sin tener que fabricar el chip.
- **Fuente:** [2]

## Recursos de aprendizaje

| Recurso | Para qué lo usé | Evidencia |
|---|---|---|
| Documentación de gem5, incluido *Learning gem5* [2] | Compilar gem5 v26, configurar simulaciones en modo SE e interpretar `stats.txt` | `scripts/build_gem5.sh`, `scripts/parse_stats.py`, resultados de E1 y E4 en el informe |
| Asistente de IA generativa (Claude), declarado según las reglas del grupo | Apoyo para escribir scripts y depurar; cada resultado se verificó con simulación propia | Commits con `Co-Authored-By: Claude` (`5776be1`, `38539da`, `2cfba8d`, `4eab8a4`, `46715d7`) |

## Referencias

[1] Arm Ltd., *Arm Architecture Reference Manual for A-profile architecture* (DDI 0487). [En línea]. Disponible en: https://support.arm.com/documentation/ddi0487/latest/. Consultado el 5 nov. 2026.

[2] The gem5 Project, *gem5 Documentation*. [En línea]. Disponible en: https://www.gem5.org/documentation/. Consultado el 5 nov. 2026.
