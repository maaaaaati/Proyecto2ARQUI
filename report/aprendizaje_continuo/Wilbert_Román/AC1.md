**Estudiante:** Wilbert Román Rodríguez 
**Proyecto:** Arquitecturas paralelas para la multiplicación de matrices en gem5
**Fecha:** 10 noviembre 2026

## 1. Escala

| Nivel | Significado |
|---|---|
| 0 | Nunca lo he usado. |
| 1 | Lo entiendo en teoría. |
| 2 | Lo he hecho con guía. |
| 3 | Lo hago solo y podría explicarlo. |

## 2. Matriz de competencias

Niveles al **inicio** del proyecto. Cada nivel se justifica con un ejemplo concreto de lo que podía o no podía hacer.

| # | Competencia | Nivel inicial | Justificación (ejemplo) |
|---|---|---:|---|
| 1 | Linux y terminal (WSL2) | 2 | Navego directorios, compilo programas y corro scripts básicos, pero busco ayuda para redirecciones, procesos en segundo plano y monitoreo (`ps`, `pkill`). |
| 2 | Git y GitHub | 2 | Hago `clone`, `add`, `commit` y `push` en una rama, pero necesito guía para resolver merges entre ramas y revisar Pull Requests. |
| 3 | C con `pthreads` y alineación de memoria | 1 | Conozco hilos y punteros en teoría, pero nunca había programado barreras `pthread_barrier_t` ni estructuras alineadas a 64 B (`posix_memalign`). |
| 4 | Compilación cruzada (AArch64) y GCC | 1 | Conocía el concepto de compilación cruzada, pero no había generado binarios estáticos para ARMv8 ni validado con QEMU. |
| 5 | gem5 y subsistema Ruby | 1 | Sabía que gem5 simula microarquitecturas, pero nunca había usado `--ruby` ni distinguido binarios compilados por protocolo (`ARM_MESI`, `ARM_MOESI`). |
| 6 | Protocolos de coherencia (MESI vs. MOESI) | 1 | Conozco los estados de MESI de la teoría del curso, pero no sabía explicar el rol del estado *Owned* (O) en MOESI ni su efecto en *write-backs*. |
| 7 | Falso compartido (*false sharing*) | 1 | Entendía la definición teórica, pero no había diseñado un microbenchmark para provocarlo ni medido su impacto real en ciclos y fallos de L1D. |
| 8 | Interpretar `stats.txt` (ROI y métricas Ruby) | 1 | Entiendo IPC y fallos de caché en ejercicios de clase, pero no había extraído métricas de una ROI delimitada por `m5ops` en `stats.txt`. |
| 9 | Automatización con Bash | 2 | Puedo leer y modificar scripts cortos, pero necesito guía para lanzar barridos de simulaciones en paralelo y recolectar resultados en CSV. |
| 10 | Python para gráficos (`matplotlib`/`pandas`) | 2 | He generado gráficos básicos con ejemplos, pero automatizar comparaciones por protocolo y número de núcleos requiere apoyo. |
| 11 | LaTeX y formato IEEE | 2 | He editado documentos en LaTeX con plantillas, pero ajustar tablas, referencias cruzadas y un límite estricto de 8 páginas me cuesta sin guía. |
| 12 | Análisis de arquitecturas bajo presupuesto | 2 | Entiendo el compromiso entre núcleos, ancho y vectores en teoría, pero no lo había evaluado con datos experimentales reales. |

## 3. Brechas prioritarias

| Brecha | Por qué es prioritaria | Meta medible | Fecha | Evidencia esperada |
|---|---|---|---|---|
| **B1.** Coherencia de memoria en gem5 Ruby (MESI vs. MOESI) (1 → 3) | Lidero E5 y necesito demostrar con datos cómo impactan los protocolos y el falso compartido en el rendimiento y en E6. | Ejecutar el barrido completo de 18 simulaciones en Ruby (2, 4 y 8 núcleos) para `false_sharing` (`nopad`/`pad`) y `gemm_omp`, explicando el rol del estado O. | Semana 3 | `scripts/run_e5.sh`, `results/e5/e5.csv`, `fig/e5_false_sharing_cycles.png` |
| **B2.** Programación multihilo en C con `pthreads` y alineación a 64 B (1 → 2) | Sin un microbenchmark funcional y sin *deadlocks* en modo SE, no es posible aislar el costo del falso compartido. | Implementar y validar `src/false_sharing.c` con modos `nopad` y `pad` (64 B) en QEMU y gem5, verificando resultados exactos (`OK`) y ROI limpia. | Semana 2 | `src/false_sharing.c`, logs de validación en QEMU y gem5 |
| **B3.** Escritura técnica en LaTeX IEEE e integración de resultados (2 → 3) | Soy responsable de redactar E5, las Conclusiones y cerrar el formato final IEEE dentro del límite de 8 páginas. | Integrar tablas, gráficas, Resumen y Conclusiones en formato IEEE sin errores de compilación ni referencias rotas, cumpliendo el límite de 8 páginas. | Semana 4 | `informe.pdf` (Secciones II-B, VII, IX y Resumen) |

**Estrategias previstas** (para la bitácora AC3): documentación oficial de gem5/Ruby, lectura de material de arquitectura sobre coherencia basada en directorios, experimentación directa en QEMU y gem5, depuración guiada con IA generativa verificada contra simulaciones reales y revisión cruzada con el equipo.

## 4. Relación con el cambio tecnológico

A medida que los procesadores para cómputo en el borde y centros de datos escalan en número de núcleos, el costo de mover datos y mantener coherencia entre cachés privadas pesa más que el cómputo aritmético puro. Comprender en la práctica cómo una mala disposición de datos en memoria genera falso compartido —y cuándo un protocolo más complejo como MOESI justifica o no su área frente a MESI— es clave para diseñar tanto hardware (jerarquías de memoria e interconexiones coherentes) como software paralelo eficiente.