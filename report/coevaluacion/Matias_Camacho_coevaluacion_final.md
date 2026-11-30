# Coevaluación individual del trabajo en equipo

**Institución:** Tecnológico de Costa Rica
**Curso:** Arquitectura de Computadores
**Proyecto:** Arquitecturas paralelas para la multiplicación de matrices en gem5
**Estudiante evaluador:** Matías Camacho Abarca (Integrante 3)
**Fecha:** 29 de noviembre de 2026

## 1. Objetivo

Valorar el aporte de cada integrante del equipo.

Las afirmaciones sobre cumplimiento se verificaron en el historial del repositorio (commits, ramas y Pull Requests) y en `tablero.md`.

## 2. Criterios de evaluación

- **Cumplimiento:** realización de las tareas asignadas en la repartición.
- **Puntualidad:** si la entrega atrasó catastróficamente el proyecto.
- **Calidad del trabajo:** aportes técnicos correctos, verificables y documentados.
- **Trabajo en equipo:** comunicación, revisiones cruzadas e integración de resultados.

La calificación global se expresa en una escala de 0 a 100. Los criterios sirven para justificar la valoración, sin ponderaciones que no estén establecidas en la documentación del proyecto.

## 3. Calificaciones

| Integrante | Nombre | Calificación |
|---|---|---:|
| 1 | Marvin Zelaya | 100/100 |
| 2 | Victoria Cerdas | 100/100 |
| 3 | Matías Camacho (autoevaluación) | 100/100 |
| 4 | Wilbert Román | 100/100 |

## 4. Justificación individual

### 4.1. Marvin Zelaya (Integrante 1 · líder de E2) — 100/100

**Cumplido (con evidencia en el repositorio):**
- E1 con O3 y E2 completo: 12 configuraciones de ancho × ROB, con análisis de saturación (`44cd67f`).
- Introducción y Metodología del informe, y revisión cruzada de E3 (`revision_cruzada_E3_Marvin_Zelaya.md`).
- Aprobó e integró a `main` los Pull Requests #1 a #6.
- AC1–AC4 y coevaluación entregados.


### 4.2. Victoria Cerdas (Integrante 2 · líder de E3, coordinación de E6) — 100/100

**Cumplido (con evidencia en el repositorio):**
- `gemm_scalar.c`, `gemm_sve.c` y `Makefile` con validación en QEMU, entregados el 10/11, antes que el resto del grupo.
- E1 con Minor y E3 completo: escalar vs. SVE con VL de 128 a 1024 y N = 64 y 128 (10 corridas).
- Coordinación de E6: 8 configuraciones propias, la tabla final, la sensibilidad con N = 256 y la sección E6 del informe.
- Integración final de E6 con 12 configuraciones (PR #6), y AC1–AC4 entregados.


### 4.3. Matías Camacho (Integrante 3 · líder de E4, automatización) — 100/100

**Cumplido (con evidencia en el repositorio):**
- Infraestructura común usada por todo el grupo: `common.sh`, `parse_stats.py`, `plot.py` y los scripts de corrida (`5776be1`).
- E1 con TimingSimple, `gemm_omp.c` y `gemm_omp_sve`, y E4 completo en dos modos de medición (`38539da`, `4eab8a4`).
- 2 configuraciones de E6, la sección E4 del informe y la plantilla LaTeX del informe.
- README de reproducción, tablero, minutas, revisión cruzada de E5 y AC1–AC4.


### 4.4. Wilbert Román (Integrante 4 · líder de E5) — 100/100

**Cumplido (con evidencia en el repositorio):**
- `false_sharing.c`, `run_e5.sh` y E5 completo: 18 corridas con Ruby MESI/MOESI, todas verificadas (`52e0f76`).
- 2 configuraciones de E6 con protocolo (MESI y MOESI).
- Sección E5 y Conclusiones del informe, y AC1–AC4 entregados.



## 5. Valoración general del equipo

Los seis experimentos se completaron, y cada resultado tiene datos crudos, CSV y un comando de reproducción en el repositorio.

La principal debilidad fue el **ritmo**. La mayor parte del trabajo se concentró en la última semana, entre el 21 y el 29 de noviembre, en lugar de repartirse en las cuatro semanas planificadas, sin embargo, aun así se logró finalizar el proyecto.


## 6. Reflexión final

Fue bueno trabajar con mis compañeros. Además, usé Git más que nunca antes lo había usado.