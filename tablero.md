# Tablero de tareas

Tareas de la repartición del trabajo, con su responsable y estado. El estado se verificó contra el historial de git el 29/11/2026.

**Leyenda:** ✅ hecho (con evidencia en el repositorio) · ⏳ pendiente · ❓ no verificable desde el repositorio · ★ responsable de integración esa semana

## Semana 1 · Arranque y E1 (★ Integrante 3)

| Tarea | Responsable | Estado | Evidencia |
|---|---|---|---|
| Repositorio con `src/`, `configs/`, `scripts/`, `results/`, `report/` | I3 | ✅ | `aa6ac2e` (21/11) |
| Scripts de corrida (`common.sh`, `run_e1.sh`, plantilla) | I3 | ✅ | `5776be1` |
| `parse_stats.py` (solo la ROI) y `plot.py` | I3 | ✅ | `5776be1`, `2cfba8d` |
| E1 con TimingSimple (N = 64 y 128) | I3 | ✅ | `results/e1/timingsimple_*` |
| Entorno gem5 (MESI y MOESI), toolchain, hola mundo | I1 | ✅ | `scripts/build_gem5.sh`, README §1, `report/evidencias/paso8_*` |
| E1 con O3 | I1 | ✅ | `results/e1/o3_*` (`44cd67f`) |
| `gemm_scalar.c`, `gemm_sve.c`, validación N = 16 | I2 | ✅ | `0eaf769`, `806a49f`, `72cf090` |
| E1 con Minor | I2 | ✅ | `results/e1/minor_*` |
| `false_sharing.c` (con y sin relleno) | I4 | ✅ | `52e0f76` (28/11) |
| CSV y gráfico de E1, explicación en orden vs. fuera de orden | I4 | ✅ | `results/e1/e1.csv`, `e1_ipc.png`, informe §E1 |
| Plan AC1 y ficha AC2 (cada integrante) | todos | ✅ | `report/aprendizaje_continuo/` (los 4) |

## Semana 2 · E2, E3 y avance (★ Integrante 4)

| Tarea | Responsable | Estado | Evidencia |
|---|---|---|---|
| E2: 12 configuraciones (ancho × ROB), IPC y diagnóstico | I1 | ✅ | `results/e2/`, `44cd67f` |
| E3: escalar vs. SVE, VL 128–1024 | I2 | ✅ | `results/e3/`, `572ddd7` |
| `gemm_omp.c` (pthreads), validado con 1 y 2 núcleos | I3 | ✅ | `38539da` |
| Lista de bloqueos y plan de la semana 3 | I3 | ❓ | sin minuta |
| Prueba de Ruby (MESI y MOESI) con `false_sharing` | I4 | ✅ | se hizo dentro de E5 (`results/e5/`) |
| Diapositivas del avance (E1–E3) | I4 | ❓ | fuera del repositorio |

## Semana 3 · E4, E5 y E6 (★ Integrante 1)

| Tarea | Responsable | Estado | Evidencia |
|---|---|---|---|
| E4: 1, 2, 4 y 8 núcleos; speedup, eficiencia, L2, Amdahl | I3 | ✅ | `results/e4/`, `results/e4_full/` |
| E6: 2 configuraciones de muchos núcleos simples | I3 | ✅ | `c8_w2_vl128`, `c16_w2_vl128` |
| Coordinar E6: tabla final y sensibilidad | I2 | ✅ | `results/e6/e6.csv`, `results/e6_n256/` |
| E6: 2 configuraciones con VL largo | I2 | ✅ | `8cd65c0`, `cc68388`, `e7ca3ef` |
| E6: 2 configuraciones de núcleos anchos | I1 | ⏳ | `results/e6_marvin/` (`c2_w4_vl512`, `c2_w8_vl512`), solo en la rama `integracion-final-marvin`, sin integrar |
| E5: protocolo × relleno × núcleos | I4 | ✅ | `results/e5/` (18 corridas), `52e0f76` |
| E6: 2 configuraciones de protocolo | I4 | ✅ | `c8_w2_vl128_mesi`, `c8_w2_vl128_moesi` |
| Explicación oral de la revisión cruzada (5 min) | todos | ❓ | sin minuta |

## Semana 4 · Cierre (★ Integrante 2)

| Tarea | Responsable | Estado | Evidencia |
|---|---|---|---|
| Informe: Introducción, Metodología y Configuración | I1 | ✅ | `informe.tex` §1–2 |
| Guion del video | I1 | ❓ | |
| Informe: sección E6 y sensibilidad | I2 | ✅ | `448c5ee` |
| Respuestas escritas a preguntas del video (3 días) | I2 | ⏳ | después de publicar el video |
| Informe: sección E4 | I3 | ✅ | `informe.tex` §E4 |
| README de reproducción | I3 | ✅ | en `main` (`247a02a`); actualizado con E5 el 29/11 |
| Video: subtítulos, subida no listada, prueba del enlace | I3 | ✅ | https://youtu.be/uJ73SWN7_0c |
| Informe: sección E5 y Conclusiones | I4 | ✅ | `informe.tex` §E5 y §Conclusiones |
| Informe: formato IEEE (≤ 8 págs.) | I4 | ✅ | 8 páginas (`6a4b63a`) |
| Enlace del video en el informe | todos | ✅ | `informe.tex` §Conclusiones |
| Video: grabación y edición | I4 | ✅ | https://youtu.be/uJ73SWN7_0c |
| Reflexión AC4 y bitácora AC3 | todos | ✅/⏳ | subidas por los 4; a las de I3 les faltan partes **[COMPLETAR]** |
| Coevaluación | todos | ⏳ | solo la de I1 (rama `integracion-final-marvin`) |

## Revisiones cruzadas

| Revisor | Revisa | Estado |
|---|---|---|
| I1 | E3 | ✅ en la rama `integracion-final-marvin` (`revision_cruzada_E3_Marvin_Zelaya.md`), sin integrar |
| I2 | E4 | ❓ |
| I3 | E5 | ⏳ borrador en `report/evidencias/revision_cruzada_E5_Matias_Camacho.md` |
| I4 | E2 | ❓ |

## Cómo pasarlo a GitHub Projects

1. En GitHub: **Projects → New project → Board**, con las columnas *Pendiente*, *En curso* y *Hecho*.
2. Crear una tarjeta por fila (o un *issue* por fila) con el responsable como *assignee* y la semana como etiqueta.
3. Enlazar el proyecto desde el repositorio y revisarlo en las dos reuniones semanales.
