# Coevaluación individual del trabajo en equipo

**Institución:** Tecnológico de Costa Rica
**Curso:** EL4314 — Arquitectura de Computadores
**Proyecto:** Arquitecturas paralelas para la multiplicación de matrices en gem5
**Estudiante evaluadora:** Victoria Slyn Cerdas López (Integrante 2)
**Fecha:** 29 de noviembre de 2026

## 1. Objetivo

Valorar el aporte de cada integrante del equipo, tomando como referencia las responsabilidades del documento *Repartición equitativa del trabajo entre 4 integrantes*. Las afirmaciones sobre cada aporte se verificaron en el historial del repositorio (commits, ramas y Pull Requests) y en `tablero.md`.

## 2. Criterios de evaluación

- **Cumplimiento:** realización de las tareas asignadas en la repartición.
- **Calidad del trabajo:** aportes técnicos correctos, verificables y documentados.
- **Responsabilidad:** compromiso con el grupo, incluso cuando hubo atrasos o bloqueos.
- **Trabajo en equipo:** comunicación, ayuda a los demás, revisiones cruzadas e integración de resultados.

La calificación global se expresa en una escala de 0 a 100. Los criterios sirven para justificar la valoración, sin ponderaciones que no estén establecidas en la documentación del proyecto.

## 3. Calificaciones

| Integrante | Nombre | Calificación |
|---|---|---:|
| 1 | Marvin Zelaya | 100/100 |
| 2 | Victoria Cerdas (autoevaluación) | 100/100 |
| 3 | Matías Camacho | 100/100 |
| 4 | Wilbert Román | 100/100 |

## 4. Justificación individual

### 4.1. Marvin Zelaya (Integrante 1 · líder de E2) — 100/100

Marvin completó E2, con las 12 configuraciones de ancho × ROB y el análisis de dónde se satura el IPC. Además corrió E1 con O3 y con Minor; esta última me tocaba a mí y no pude hacerla porque no tenía gem5 en la semana 1. Escribió la Introducción y la Metodología del informe e hizo la revisión cruzada de E3, mi experimento.

También fue quien revisó e integró a `main` los Pull Requests #1 a #6. Gracias a eso el trabajo de los cuatro quedó unido en una sola versión. Valoro que, a pesar de las limitaciones de su computadora para compilar gem5, buscó alternativas y cumplió con su parte.

**Calificación: 100/100.**

### 4.2. Victoria Cerdas (Integrante 2 · líder de E3, coordinación de E6) — 100/100

Entregué los benchmarks (`gemm_scalar.c`, `gemm_sve.c`) y el Makefile el 10/11, validados en QEMU, y el resto del grupo los usó en sus experimentos. Completé E3 (10 corridas, escalar vs. SVE con VL de 128 a 1024) y coordiné E6: corrí 8 configuraciones, la sensibilidad con N = 256 y redacté las secciones E3 y E6 del informe. También preparé las diapositivas y el guion de E3 y E6 para el video.

Reconozco que E3 llegó con 8 días de atraso: no tenía espacio en disco para compilar gem5 y tardé en pedir ayuda. Tampoco corrí E1 con Minor, que hizo Marvin. Aun así, cuando conseguí el simulador terminé mi experimento y la coordinación de E6 en una sola sesión, y considero que cumplí con lo que me correspondía.

**Calificación: 100/100.**

### 4.3. Matías Camacho (Integrante 3 · líder de E4, automatización) — 100/100

Matías hizo la infraestructura que usamos todos: `common.sh`, `parse_stats.py`, `plot.py` y los scripts de corrida, además de `gemm_omp.c` y `gemm_omp_sve`. Completó E4 en dos modos de medición, la sección E4 del informe, la plantilla LaTeX, el README de reproducción, el tablero y la revisión cruzada de E5.

En lo personal, su ayuda me desbloqueó: me compartió el `gem5.opt` ya compilado y con eso pude correr E3 y E6. Los scripts comunes también hicieron que mis resultados tuvieran el mismo formato que los de los demás.

**Calificación: 100/100.**

### 4.4. Wilbert Román (Integrante 4 · líder de E5) — 100/100

Wilbert completó E5, la parte con más configuración de todo el proyecto: `false_sharing.c`, `run_e5.sh` y 18 corridas con Ruby comparando MESI_Two_Level y MOESI_CMP_directory. También corrió las 2 configuraciones de E6 con protocolo, que me permitieron agregar al informe que el protocolo no cambia el tiempo de GEMM. Además escribió la sección E5 y las Conclusiones.

Su experimento llegó tarde, pero lo terminó completo y verificado, y conectó sus resultados con los del resto del grupo.

**Calificación: 100/100.**

## 5. Valoración general del equipo

Los seis experimentos se completaron, y cada uno tiene datos crudos, CSV, gráficos y un comando de reproducción en el repositorio. Las revisiones por Pull Request y los scripts comunes hicieron que el trabajo de cada uno encajara con el de los demás.

La principal debilidad del equipo fue el **ritmo**: la mayor parte del trabajo se concentró en la última semana en lugar de repartirse en las cuatro planificadas. Eso redujo el margen para las revisiones cruzadas y el formato final. Aun así, cada integrante cumplió su parte, y cuando alguien estuvo bloqueado, otro lo ayudó. Por eso asigno 100/100 a los cuatro, incluida mi autoevaluación.

## 6. Reflexión final

Aprendí que en un equipo los bloqueos de uno afectan a todos, y que pedir ayuda a tiempo vale más que intentar resolver todo sola. Mi experimento se atrasó por esperar a tener el entorno, cuando un compañero podía compartirme el simulador en minutos. La próxima vez, el primer día revisaría qué necesita cada uno para empezar y acordaríamos revisiones semanales cortas, en lugar de concentrar todo al final.
