# AC4 · Reflexión crítica individual

**Estudiante:** Matías Camacho Abarca (Integrante 3)
**Fecha:** 28 noviembre 2026
**Extensión:** 1 página (el enunciado lo exige). Esta guía se reemplaza por tu texto.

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

[COMPLETAR. Un párrafo corto por estrategia: ¿funcionó?, ¿con qué evidencia?, ¿qué haría distinto? Algunas preguntas que lo hacen crítico y no descriptivo:]

- **Experimentación incremental:** probar con un caso pequeño (`CORES="1 2" SIZES=64`) antes del barrido completo. ¿Cuánto tiempo ahorró? ¿Habría detectado antes el problema de `wbWidth`?
- **Verificación cruzada:** QEMU vs. gem5 y datos sintéticos para el parser. ¿Atrapó algún error real (p. ej., la stat de fallos que gem5 omite)?
- **IA generativa:** ¿en qué fue útil y en qué hubo que corregirla? ¿Entiendo cada línea de los scripts que escribí con su ayuda? ¿Podría reescribir `amdahl.py` sin ayuda?
- **Documentación oficial:** ¿fue suficiente para gem5 v26, o la documentación estaba desactualizada (Kconfig, `se.py` *deprecated*)?
- **Pares:** ¿las revisiones cruzadas y reuniones sirvieron? ¿Qué pasó con la revisión de E5?

## 3. Mejoras transferibles

[COMPLETAR 2–3 mejoras concretas para un próximo proyecto. Por ejemplo: escribir el parser y validarlo con datos sintéticos antes de la primera simulación real; fijar al inicio la versión de la herramienta y leer sus notas de versión; detectar antes que un experimento del grupo no avanza y redistribuir la tarea.]

## 4. Guion para el video (2 min, bloque de aprendizaje continuo)

Tu bloque cubre al **grupo**, no solo a ti: qué necesitábamos, qué hicimos y qué funcionó. Propuesta de estructura:

1. **Qué necesitábamos (30 s):** nadie dominaba gem5, SVE ni Ruby al inicio. [Mencionar 1 brecha común de los AC1 de los cuatro.]
2. **Qué hicimos (45 s):** estrategias comunes (documentación, pruebas pequeñas, verificación en QEMU, IA con verificación) y una evidencia concreta de cada integrante.
3. **Qué funcionó y qué no (45 s):** juicio honesto, con un ejemplo de algo que no funcionó.

[COMPLETAR: pedir a los otros tres sus AC1 y AC4 para tomar un ejemplo de cada uno.]
