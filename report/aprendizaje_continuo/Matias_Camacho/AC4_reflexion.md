# AC4 · Reflexión crítica individual

**Estudiante:** Matías Camacho Abarca (Integrante 3)
**Fecha:** 28 noviembre 2026
**Extensión:** 1 página (el enunciado lo exige). Esta guía se reemplaza por tu texto.

## 1. Diagnóstico inicial vs. final

| Competencia (de AC1) | Inicial | Final | Evidencia del cambio |
|---|---:|---:|---|
| Interpretar `stats.txt` y aislar la ROI | [ ] | [ ] | `parse_stats.py`, `roi_ok` en todos los CSV |
| Programación paralela con pthreads | [ ] | [ ] | `gemm_omp.c` validado con T = 1–8 |
| Speedup, Amdahl y Karp-Flatt | [ ] | [ ] | E4: *f* ≈ 10⁻⁴ (ROI) vs. 1,6 % (programa completo) |
| Automatización con Bash | [ ] | [ ] | `common.sh`, `run_e1/e4/e6.sh` usados por todo el grupo |
| Compilar y configurar gem5 | [ ] | [ ] | `build_gem5.sh`, diagnóstico de `wbWidth` |
| Coherencia MESI/MOESI | [ ] | [ ] | [COMPLETAR: honesto si E5 no avanzó] |
| [resto de AC1] | | | |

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
