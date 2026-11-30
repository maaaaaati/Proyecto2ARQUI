# Coevaluación individual del trabajo en equipo

**Institución:** Tecnológico de Costa Rica
**Curso:** EL4314 — Arquitectura de Computadores
**Proyecto:** Arquitecturas paralelas para la multiplicación de matrices en gem5
**Estudiante evaluador:** Wilbert Román (Integrante 4)
**Fecha:** 29 de noviembre de 2026

## 1. Objetivo

Valorar el aporte de cada integrante del equipo, tomando como referencia las responsabilidades del documento *Repartición equitativa del trabajo entre 4 integrantes*. Las afirmaciones sobre cada aporte se verificaron en el historial del repositorio (commits, ramas y Pull Requests) y en `tablero.md`.

## 2. Criterios de evaluación

- **Cumplimiento:** realización de las tareas asignadas en la repartición.
- **Calidad del trabajo:** aportes técnicos correctos, verificables y documentados.
- **Responsabilidad:** compromiso con el grupo, incluso cuando hubo atrasos o bloqueos.
- **Trabajo en equipo:** comunicación, revisiones cruzadas e integración de resultados.

La calificación global se expresa en una escala de 0 a 100. Los criterios sirven para justificar la valoración, sin ponderaciones que no estén establecidas en la documentación del proyecto.

## 3. Calificaciones

| Integrante | Nombre | Calificación |
|---|---|---:|
| 1 | Marvin Zelaya | 100/100 |
| 2 | Victoria Cerdas | 100/100 |
| 3 | Matías Camacho | 100/100 |
| 4 | Wilbert Román (autoevaluación) | 100/100 |

## 4. Justificación individual

### 4.1. Marvin Zelaya (Integrante 1 · líder de E2) — 100/100

Marvin completó E2, con las 12 configuraciones de ancho × ROB y el análisis de dónde se satura el IPC, y corrió E1 con O3. Escribió la Introducción y la Metodología del informe, hizo la revisión cruzada de E3 y corrió 2 configuraciones de E6.

También revisó e integró a `main` los Pull Requests #1 a #6, y gracias a eso el trabajo de los cuatro quedó en una sola versión. A pesar de las limitaciones de su computadora para compilar gem5, buscó alternativas y cumplió con su parte.

**Calificación: 100/100.**

### 4.2. Victoria Cerdas (Integrante 2 · líder de E3, coordinación de E6) — 100/100

Victoria entregó los primeros benchmarks del proyecto (`gemm_scalar.c`, `gemm_sve.c` y el Makefile), validados en QEMU. Completó E3, escalar vs. SVE con VL de 128 a 1024, y coordinó E6: corrió 8 configuraciones y la sensibilidad con N = 256, armó la tabla final con las configuraciones de todos, incluidas mis 2 de protocolo, y redactó las secciones E3 y E6. También hizo la revisión cruzada de E4.

Su experimento llegó con atraso por falta de espacio para compilar gem5, pero cuando consiguió el simulador terminó E3 y la coordinación de E6 completos.

**Calificación: 100/100.**

### 4.3. Matías Camacho (Integrante 3 · líder de E4, automatización) — 100/100

Matías hizo la infraestructura que usamos todos: `common.sh`, `parse_stats.py`, `plot.py` y los scripts de corrida, además de `gemm_omp.c`, que usé para la parte de GEMM de E5. Completó E4 en dos modos de medición, la sección E4 del informe, la plantilla LaTeX, el README de reproducción y el tablero.

Hizo la revisión cruzada de E5, mi experimento. Agregó al parser el soporte para las estadísticas de Ruby (fallos de L1D, latencia, mensajes e invalidaciones) y con esas métricas se pudo explicar mejor el resultado de MOESI en la sección E5. También recortó el informe a 8 páginas.

**Calificación: 100/100.**

### 4.4. Wilbert Román (Integrante 4 · líder de E5) — 100/100

Escribí `false_sharing.c` y `run_e5.sh` y completé E5: 18 corridas con Ruby que comparan MESI_Two_Level y MOESI_CMP_directory con 2, 4 y 8 núcleos, con y sin relleno, y con `gemm_omp`. Antes de eso tuve que encontrar un *deadlock*: `main` creaba un hilo de más y la barrera esperaba más hilos que contextos de hardware en gem5 SE. Al corregirlo, las 18 corridas terminaron con `OK`. También corrí las 2 configuraciones de E6 con protocolo y escribí la sección E5 y las Conclusiones del informe.

Reconozco que E5 llegó tarde, el 28/11, y eso dejó poco margen para revisarlo. Aun así lo entregué completo y verificado, y conecté los resultados de coherencia con la recomendación final de E6.

**Calificación: 100/100.**

## 5. Valoración general del equipo

Los seis experimentos se completaron, y cada uno tiene datos crudos, CSV, gráficos y un comando de reproducción en el repositorio. Los scripts comunes y las revisiones por Pull Request hicieron que el trabajo de cada uno encajara con el de los demás.

La principal debilidad fue el **ritmo**: la mayor parte del trabajo se concentró en la última semana en lugar de repartirse en las cuatro planificadas. Aun así, cada integrante cumplió su parte, y las revisiones cruzadas corrigieron detalles antes de la entrega. Por eso asigno 100/100 a los cuatro, incluida mi autoevaluación.

## 6. Reflexión final

Aprendí que un programa que funciona en QEMU no necesariamente funciona en gem5: el modo SE tiene restricciones, como el número de contextos de hardware, que solo aparecen al simular. Probar primero con pocas iteraciones y revisar `sim.log` me habría ahorrado horas. La próxima vez empezaría antes las pruebas de Ruby, porque es la parte más lenta de configurar, y pediría una revisión cruzada en cuanto tuviera los primeros resultados.
