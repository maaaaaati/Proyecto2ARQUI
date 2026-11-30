# AC4 · Reflexión crítica individual

**Estudiante:** Matías Camacho Abarca (Integrante 3)
**Fecha:** 28 noviembre 2026

## 1. Diagnóstico inicial vs. final

Misma escala que en AC1 (0 = no lo he usado · 1 = teoría · 2 = con documentación y prueba y error · 3 = autónomo y puedo explicarlo).

| # | Competencia (de AC1) | Inicial | Final | Cambio | Evidencia |
|---|---|---:|---:|---:|---|
| 1 | Compilar y configurar gem5 (scons/Kconfig, variantes Ruby) | 0 | 3 | +3 | `scripts/build_gem5.sh` (ARM_MESI y ARM_MOESI con Kconfig en gem5 v26) |
| 2 | Ejecutar simulaciones en modo SE con `se.py` y `--param` | 0 | 3 | +3 | `run_e1.sh`, `run_e4.sh`, `run_e6.sh`; diagnóstico del fallo con `wbWidth` |
| 3 | Interpretar `stats.txt` y aislar la ROI | 0 | 3 | +3 | `parse_stats.py` (solo la ROI, `roi_ok`, soporte para Ruby) |
| 4 | Compilación cruzada AArch64 estática y enlace con `libm5.a` | 0 | 2 | +2 | `gemm_omp` y `gemm_omp_sve` en el `Makefile`, validados en QEMU y gem5 |
| 5 | Programación paralela con pthreads / OpenMP | 0 | 2 | +2 | `gemm_omp.c` validado con T = 1, 2, 3, 4, 8 |
| 6 | Speedup, eficiencia, Amdahl y Karp-Flatt | 3 | 3 | 0 | `amdahl.py`; E4: *f* ≈ 10⁻⁴ (solo cálculo) vs. 1,6 % (programa completo) |
| 7 | Jerarquía de caché multinúcleo (L1 privadas, L2 compartida) | 3 | 3 | 0 | análisis de fallos de L1D y L2 en E4 |
| 8 | Protocolos de coherencia MESI / MOESI y falso compartido | 3 | 3 | 0 | revisión cruzada de E5 (`report/evidencias/revision_cruzada_E5_Matias_Camacho.md`) |
| 9 | Automatización con Bash | 1 | 3 | +2 | `common.sh` (corridas en paralelo, una carpeta por corrida), usado por todo el grupo |
| 10 | Python para análisis de datos (CSV, Matplotlib) | 3 | 3 | 0 | `parse_stats.py`, `plot.py`, `amdahl.py`, `e6_cost.py` |
| 11 | Git en equipo (ramas, Pull Requests, conflictos) | 2 | 3 | +1 | rama `integrante3/infra`, PR #1, conflicto de `.gitignore` resuelto (`5182001`) |
| 12 | Redacción técnica en LaTeX con formato IEEE | 3 | 3 | 0 | plantilla del informe (`7b35567`) y sección E4 |

**Mayor avance:** las competencias de gem5 (1–3), que partían de 0 y eran las que bloqueaban todo el proyecto, terminaron en 3. Compilación cruzada y pthreads (4–5) quedaron en 2: los usé con éxito, pero con apoyo de documentación y de IA. Las competencias que ya traía del curso (6–8, 10, 12) no subieron de nivel, pero se aplicaron a datos reales.

## 2. Juicio sobre cada estrategia

- **Experimentación incremental: funcionó.** Probar con un caso pequeño antes del barrido detectó el fallo de `wbWidth=2` (gem5 aborta con 8 núcleos) en una corrida de segundos y no al final de un barrido de horas. Lo que haría distinto: empezar las pruebas reales la primera semana. Mis dos sesiones técnicas fueron el 21/11 y el 24/11, y eso no dejó margen.
- **Verificación cruzada: funcionó, pero solo con datos reales.** QEMU confirmó que `gemm_omp` daba el mismo checksum que la versión escalar, y el parser pasó las pruebas con `stats.txt` sintéticos. Aun así, el parser falló con la primera salida real de gem5, porque gem5 omite la stat de fallos cuando vale 0. Los datos sintéticos solo prueban lo que uno ya espera. Repetir E4 el 24/11 con resultados idénticos sí demostró que era reproducible.
- **IA generativa: útil para producir rápido, insuficiente sin verificación.** Escribió los scripts y `gemm_omp.c` en minutos, pero no anticipó ninguno de los dos errores reales: los dos aparecieron al correr gem5. Entiendo lo que hace cada script y puedo explicar `amdahl.py` y el cálculo de la ROI, pero para Bash y pthreads sigo dependiendo de la documentación, y por eso los dejé en nivel 2.
- **Documentación oficial: necesaria pero desactualizada.** El comando del enunciado para compilar (`scons … PROTOCOL=`) ya no aplica a gem5 v26, que usa Kconfig. La fuente confiable terminó siendo el código de gem5: por ejemplo, el `use_timeout_latency` de MOESI que usé en la revisión de E5 está en el archivo `.sm` y no en la documentación.
- **Pares: funcionó cuando hubo algo que revisar.** Compartir el `gem5.opt` compilado desbloqueó a Victoria, y las revisiones cruzadas encontraron errores reales: la explicación incompleta de MOESI en E5 y un redondeo de *e(p)* en E4. La revisión de E5 llegó tarde porque E5 llegó el 28/11. No hubo reuniones semanales ni tablero durante el proyecto, y por eso los atrasos se notaron hasta la última semana.

## 3. Mejoras transferibles

1. **Probar la cadena completa con datos reales el primer día:** compilar, correr una simulación mínima y parsearla antes de escribir los scripts definitivos. El parser y el `wbWidth` habrían fallado el 5/11 y no el 21/11.
2. **Fijar la versión de la herramienta y verificar todo contra ella**, incluidos los comandos del enunciado y de los tutoriales. Cuando la documentación no basta, leer el código fuente.
3. **Llevar el tablero desde la semana 1 y revisarlo cada semana.** Un tablero reconstruido al final documenta, pero no ayuda a detectar a tiempo que un experimento no avanza ni a redistribuir el trabajo.

## 4. Guion para el video (2 min, bloque de aprendizaje continuo)

1. **Qué necesitábamos (30 s):** al inicio nadie dominaba gem5. La brecha común en los AC1 de los cuatro fue compilar gem5, correrlo e interpretar `stats.txt`. Además, cada uno tenía la brecha de su experimento: SVE (Victoria), ancho y ROB (Marvin), pthreads y paralelismo (Matías) y coherencia con Ruby (Wilbert).
2. **Qué hicimos (45 s):** documentación oficial, pruebas pequeñas antes de cada barrido, verificación en QEMU e IA con verificación propia. Ejemplos: Victoria validó `gemm_sve.c` en QEMU antes de tener gem5; Marvin encontró dónde se satura el IPC; Wilbert corrigió un *deadlock* de `false_sharing.c` que solo aparecía en gem5; y yo validé el parser contra la salida real de gem5.
3. **Qué funcionó y qué no (45 s):** funcionaron los scripts comunes y las revisiones cruzadas, que encontraron errores reales. No funcionó el ritmo: la documentación de gem5 v26 estaba desactualizada, hubo bloqueos de entorno (disco, RAM) que tardamos en compartir, y la mayor parte del trabajo se concentró en la última semana.
