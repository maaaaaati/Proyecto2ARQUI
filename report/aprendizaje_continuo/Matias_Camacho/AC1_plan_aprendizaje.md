# AC1 · Plan de aprendizaje individual

**Estudiante:** Matías Camacho Abarca (Integrante 3 · líder de E4, automatización)
**Proyecto:** Arquitecturas paralelas para la multiplicación de matrices en gem5
**Fecha:** 7 noviembre 2026

## 1. Escala

| Nivel | Significado |
|---|---|
| 0 | No lo he usado ni estudiado. |
| 1 | Lo conozco en teoría; no podría hacerlo solo. |
| 2 | Puedo hacerlo con documentación y prueba y error. |
| 3 | Lo hago de forma autónoma y podría explicárselo a otro. |

## 2. Matriz de competencias

Cada nivel se justifica con un ejemplo concreto de lo que podía o no podía hacer al empezar.

| # | Competencia | Nivel inicial | Justificación (ejemplo) |
|---|---|---:|---|
| 1 | Compilar y configurar gem5 (scons/Kconfig, variantes Ruby) | [0] | No lo había usado antes |
| 2 | Ejecutar simulaciones en modo SE con `se.py` y `--param` | [0] | No lo había usado antes |
| 3 | Interpretar `stats.txt` y aislar la ROI (`m5_reset_stats` / `m5_dump_stats`) | [0] | No lo había usado antes |
| 4 | Compilación cruzada AArch64 estática y enlace con `libm5.a` | [0] | No lo había usado antes |
| 5 | Programación paralela con pthreads / OpenMP | [0] | No lo había usado antes |
| 6 | Medir speedup y eficiencia; ley de Amdahl y métrica de Karp-Flatt | [3] | Se aprendió durante el curso |
| 7 | Jerarquía de caché multinúcleo (L1 privadas, L2 compartida) | [3] | Se aprendió durante el curso |
| 8 | Protocolos de coherencia MESI / MOESI y falso compartido | [3] | Se aprendió durante el curso |
| 9 | Automatización con Bash (corridas en paralelo, una carpeta por corrida) | [1] | Conocía cómo usar el Bash pero no esos usos |
| 10 | Python para análisis de datos (CSV, gráficos con Matplotlib) | [3] | Ya he trabajado antes con Python para análisis de datos |
| 11 | Git en equipo (ramas, Pull Requests, resolución de conflictos) | [2] | Ya he trabajado antes con Git pero nunca había hecho tantas ramas ni resolución de conflictos |
| 12 | Redacción técnica en LaTeX con formato IEEE | [3] | Ya he trabajado varios proyectos en LaTeX |

## 3. Brechas prioritarias

Elegí las tres brechas que más bloqueaban mis tareas (infraestructura de la semana 1 y E4).

| Brecha | Por qué es prioritaria | Meta medible | Fecha | Evidencia esperada |
|---|---|---|---|---|
| **B1.** Extraer métricas de gem5 solo para la ROI | Sin esto, ningún experimento del grupo es válido (rúbrica: "métricas con inicialización") | `parse_stats.py` lee solo el primer bloque de la ROI, marca `roi_ok=0` si falta y suma contadores de varios núcleos | [Poder compilar y usar correctamente gem5 antes del 19/11, finalizó 21/11] | `scripts/parse_stats.py` (`5776be1`) |
| **B2.** GEMM paralelo que funcione en gem5 modo SE | E4 y E6 dependen de un binario multihilo que corra en SE | `gemm_omp.c` validado con T = 1, 2, 3, 4, 8 y el mismo checksum que la versión escalar | [el 21/11 se empezó a trabajar y se terminó es mismo día] | `38539da`, `make test` |
| **B3.** Relacionar speedup medido con Amdahl | Es la pregunta guía de E4 | Estimar la fracción serial *f* por ajuste y por Karp-Flatt, y explicar la diferencia entre ROI y programa completo | [finalizó el 24/11. Fue el último paso (usa los datos finales)] | `scripts/amdahl.py`, `results/e4*/`, informe §E4 |

## 4. Relación con el cambio tecnológico

Estas brechas son importantes principalmente porque al diseñar procesadores no se puede esperar fabricar un chip cada vez que se tenga un diseño o se realiza un cambio. Sin saber utilizar herramientas como gem5 no se podría calcular costos de fabricación ni parámetros como tasa de fallos.
Sobre relacionar el speedup con ley de Amdahl, este paso es importante porque es el que amarra todo el trabajo del experimento 4 y requiere de poder interpretar los datos simulados.