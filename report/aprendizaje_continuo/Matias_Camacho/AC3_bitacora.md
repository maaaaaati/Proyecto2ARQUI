# AC3 · Bitácora de aprendizaje

**Estudiante:** Matías Camacho Abarca (Integrante 3 · líder de E4, automatización)
**Periodo real de trabajo:** 30/10/2026 – 28/11/2026

> **Fuente de los datos.** Las fechas y horas salen del historial de git (hora de cada commit), de las marcas de tiempo que `run_sim` escribe en cada `run.meta` y del `hostSeconds` de cada `stats.txt`. Los tiempos de trabajo son estimaciones a partir de esas marcas: el intervalo entre el primer y el último registro de cada sesión. Hay que ajustarlos si trabajé sin dejar registro.

**Tipos de estrategia:** **D** = documentación oficial · **E** = experimentación incremental (caso pequeño antes del barrido) · **V** = verificación cruzada (QEMU vs. gem5, datos sintéticos, repetir corridas) · **IA** = asistente de IA generativa con verificación propia · **P** = trabajo con pares (ramas, PR, integración)

## Resumen: plan vs. realidad

| Tarea | Plan (repartición) | Real | Diferencia |
|---|---|---|---|
| Repositorio, scripts y parser | Semana 1 (05–11/11) | 21/11 | +10 días. La estructura inicial la había creado I2 el 10/11 (`d4b1626`) |
| E1 TimingSimple | Semana 1 | 21/11 | +10 días |
| `gemm_omp.c` | Semana 2 (12–18/11) | 21/11 | +3 días |
| E4 completo | Semana 3 (19–25/11) | 21/11 (primera versión), 24/11 (definitiva) | a tiempo |
| 2 configuraciones de E6 | Semana 3 | 24/11 | a tiempo |
| Sección E4 del informe | Semana 4 | 21/11 y 24/11 | antes de lo previsto |
| README, tablero y minutas | Semanas 1 y 4 | 28/11 | tablero y minutas, con 3 semanas de atraso |

Mi trabajo técnico se concentró en **dos sesiones largas (21/11 y 24/11)** en lugar de repartirse en cuatro semanas.

## Registro

### 30/10 · Inicio

| Hora | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| 11:13 | Subir el enunciado al repositorio del grupo | Organización | P | ~0,5 h | Enunciado disponible para todos | `e0edf04` |

### Antes del 21/11 · Entorno gem5 21/11

| Hora | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| — | Clonar gem5 `stable` (v26.0.0.0) y compilar las variantes ARM_MESI y ARM_MOESI. Descubrir que v26 usa Kconfig y que el comando del enunciado (`scons --default=ARM PROTOCOL=…`) ya no aplica | B3 | D, E | Me tomó más o menos un día entero compilar. Hubo problemas con la asignación de RAM a WSL y eso ralentizó las cosas mucho | gem5 funcionando en `~/gem5` (WSL) | `scripts/build_gem5.sh`, README §1.1, commit de gem5 `9d36889` |

### 21/11 · Sesión 1: infraestructura, E1 y primer E4 (10:34 – 21:28)

| Hora | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| 10:34 | README con el entorno gem5 v26, `build_gem5.sh` y carpetas `configs/`, `results/`, `minutas/` | Infraestructura | D, IA | ~0,3 h | Base del repositorio en la rama `integrante3/infra` | `aa6ac2e` |
| 10:48 | `parse_stats.py` (solo la ROI, `roi_ok`, suma de contadores multinúcleo), `plot.py`, `common.sh` y `run_e1.sh` | B1 | IA, V | ~0,25 h | Parser probado con `stats.txt` sintéticos; todavía sin gem5 real | `5776be1` |
| 10:55 | `gemm_omp.c` con pthreads, `run_e4.sh` y `amdahl.py` | B2, E4 | IA, V | ~0,1 h | Validado en QEMU con T = 1, 2, 3, 4, 8 y N = 16, 64, 128 (mismo checksum que la versión escalar); `amdahl.py` probado con una *f* conocida | `38539da` |
| 11:00–17:13 | Primeras corridas reales en gem5 | B1, B2 | E | ~6 horas | Dos problemas encontrados (filas siguientes) | `2cfba8d` |
| ↳ | **Problema 1:** con 8 núcleos y `wbWidth=2`, gem5 aborta con `TimeBuffer out-of-bounds` en `IEW::instToCommit` | B2 | E, D | | Diagnóstico: fallo de gem5 v26. Solución: fijar solo los 5 anchos del enunciado (fetch, decode, rename, issue, commit) | `2cfba8d`, README §6.1, comentario en `run_e4.sh` |
| ↳ | **Problema 2:** gem5 no imprime la stat de fallos cuando vale 0 (hay accesos pero 0 fallos) y el parser dejaba la celda vacía | B1 | V | | `parse_stats.py` pone 0 cuando hay accesos y falta la stat de fallos | `2cfba8d` |
| 17:13 | E1 con TimingSimple, N = 64 y 128 | E1 | E | 15 s + 2 s de simulación | 2 corridas con `roi_ok=1` | `results/e1/timingsimple_*/run.meta` |
| 17:33 | E4 completo (1/2/4/8 núcleos × N = 64, 128) y commit de resultados | E4 | E | — | Primera versión de E4 | `2cfba8d`, `025c467` |
| 21:16 | Plantilla del informe en LaTeX con las secciones del proyecto | Informe | D | ~0,25 h | "Faltan datos pero de momento hay donde trabajarlo" | `7b35567` |
| 21:23–21:28 | Quitar del repositorio los archivos auxiliares de LaTeX (3 commits) y agregar reglas al `.gitignore` | Comp. 11 (Git) | E | ~0,1 h | Repositorio limpio. Me tomó tres intentos | `f719983`, `00701f0`, `c38dc1d` |

**Qué aprendí:** el parser funcionó con datos sintéticos, pero falló con gem5 real por la stat omitida, así que la verificación con datos reales fue indispensable. Además, un parámetro razonable como `wbWidth=2` puede romper el simulador.

### 24/11 · Sesión 2: integración, E4 definitivo y E6 (12:49 – 13:12)

| Hora | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| 12:49 | Merge de `main` (informe y Makefile de I2) en `integrante3/infra`, resolviendo el conflicto entre los dos `.gitignore` | Comp. 11 (Git) | P | — | Rama al día con `main` | `5182001` |
| 12:52 | `gemm_omp_sve`: mismo fuente que `gemm_omp` con el kernel SVE (`-DUSE_SVE`) | E6 | IA, V | — | Validado en QEMU (VL 128–1024, T 1–8, N 16/64/128) y en gem5 (2 núcleos, VL 128/256/512) | `46d1383` |
| 12:58 | Repetir E4 con el binario recompilado tras el merge | B2, V | V | 8 corridas, de 8 a 95 s cada una | Mismos resultados que el 21/11: speedup de 7,996× con 8 núcleos (N = 128) | `results/e4/*/run.meta`, `46715d7` |
| 13:01 | E4 en modo `full` (ROI con inicialización, creación y espera de hilos) | E4 | E | 8 corridas, de 14 a 183 s cada una | Speedup de 7,17× (N = 128) y 6,04× (N = 64). Amdahl: *f* = 1,64 % y 4,47 %. Karp-Flatt constante en *p* | `results/e4_full/`, `4eab8a4` |
| 13:06 | `run_e6.sh`, `e6_cost.py` y mis 2 configuraciones de E6 | E6 | IA, E | 26 s y 37 s de simulación | 8n·w2·vl128 (costo 16): 0,275 ms. 16n·w2·vl128 (costo 32): 0,138 ms. Ambas ~0,95 GFLOP/s por unidad de costo | `results/e6/c8_*`, `c16_*` |
| 13:12 | Commit de resultados y de las secciones E4 y E6 del informe; PR #1 aprobado e integrado a `main` por I1 | Informe, P | P | — | E4 completo en `main` | `46715d7`, `ffaa9a9` |
| 13:00 | Redactar el análisis de E4 (ROI vs. programa completo, respuesta a la pregunta guía) | E4 | D | Toda una tarde | Sección E4 del informe | `informe.tex` §E4 |

Todas las simulaciones de esta sesión suman ~20 min de cómputo, porque corrieron en paralelo con `JOBS`.

**Qué aprendí:** medir solo el cálculo da *f* ≈ 10⁻⁴, mientras que el programa completo da 1,6 %; dónde se pone la ROI cambia la conclusión de Amdahl. Además, repetir E4 con el binario nuevo confirmó que los resultados eran reproducibles.

### 26/11 · Revisión de la rama de I1

| Hora | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| 19:10 | Revisar localmente la rama `integrante1/experimentos-e1-e2` (cambios propios guardados con `git stash`) | P | P | 1 hora | Ese mismo día se integraron a `main` los PR #2, #3 y #4 | `stash@{0}`, `e195730` |

### 28/11 · Cierre de entregables de I3

| Hora | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| mañana | Revisión del estado del proyecto contra el enunciado y la repartición | Organización | IA | 2 horas | Detectado: E5 no existe, el README estaba desactualizado y faltaban minutas, tablero y AC | rama `integrante3/cierre` |
| mañana | README de reproducción; `run_e2.sh` genera sus gráficos; `run_e6.sh` corre por defecto las 10 configuraciones | Reproducibilidad | IA, V | 1 hora | Un comando por experimento; gráficos de E2 probados con el CSV real | rama `integrante3/cierre` |
| mañana | `tablero.md`, minutas (plantilla y repartición del 05/11), AC1–AC4 | Organización, AC | IA | 1 hora | Entregables pendientes de I3 | rama `integrante3/cierre` |

### 29/11 · Revisión final y edición del video

| Hora | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| — | Revisión final del proyecto contra el enunciado, tras integrar E5 y los PR #5 y #6 | Organización | IA, V | ~1,5 h | Detectado: informe con 9 páginas (máximo 8), rama `integracion-final-marvin` sin integrar, enlace del video pendiente | `tablero.md` actualizado |
| — | `parse_stats.py` con soporte para Ruby; `e5_plots.py`; `run_e5.sh` genera sus gráficos; `run_e6.sh` corre las 12 configuraciones; README actualizado con E5 | Reproducibilidad | IA, V | ~1 h | `e5.csv` con los fallos de L1D/L2 que antes quedaban vacíos, más latencia, mensajes e invalidaciones, sin cambiar ningún valor existente | `scripts/parse_stats.py`, `scripts/e5_plots.py`, `results/e5/e5.csv` |
| — | Revisión cruzada de E5: verificar código, logs y números del informe | Revisión cruzada | V, P | ~1,5 h | Números verificados. Tres observaciones para el líder de E5: faltan métricas, la explicación de MOESI está incompleta (`Use_Timeout`) y la recomendación dice "MESI" sin una corrida con MESI | `report/evidencias/revision_cruzada_E5_Matias_Camacho.md` |
| — | Cierre de AC1, AC2 y AC4 (fuentes, niveles finales, nueva brecha B3) | AC | — | ~1 h | AC1 y AC2 completos; tabla del AC4 terminada | `report/aprendizaje_continuo/Matias_Camacho/` |
| — | Edición del video de conclusiones (encargado) | Entrega | P | ~4 h (estimado) | [COMPLETAR al terminar: duración final y enlace] | video en YouTube (no listado) |

## Lo que no se hizo (según la repartición)

- **Tablero y minutas semanales:** no se mantuvieron durante el proyecto. Se reconstruyeron el 28/11.
- **Lista de bloqueos y plan de la semana 3:** no hay registro.
- **Revisión cruzada de E5:** no se pudo hacer a tiempo, porque E5 llegó al repositorio el 28/11. Se hizo el 29/11.


## Declaración de uso de IA

Usé un asistente de IA generativa (Claude) para escribir los scripts (`parse_stats.py`, `plot.py`, `common.sh`, `run_e*.sh`, `amdahl.py`, `e6_cost.py`), el benchmark `gemm_omp.c`, los mensajes de commit y la documentación de cierre. Los commits correspondientes llevan `Co-Authored-By: Claude`. Por eso los commits del 21/11 entre las 10:34 y las 10:55 tienen tanto código en tan poco tiempo.

Verificación propia de cada resultado:

- `gemm_omp` comparado contra la versión escalar en QEMU (mismo checksum).
- `amdahl.py` probado con una *f* conocida.
- Todas las corridas con `roi_ok=1`.
- E4 repetido el 24/11 con resultados idénticos.

Los dos errores reales (`wbWidth` y la stat omitida) aparecieron al correr gem5, no en el código generado. [Ajustar si la IA no se usó en alguno de estos puntos.]
