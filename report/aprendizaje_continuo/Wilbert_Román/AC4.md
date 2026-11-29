**Estudiante:** Wilbert Román Rodríguez 
**Fecha:** 29 noviembre 2026

## 1. Diagnóstico inicial vs. final

| Competencia (de AC1) | Inicial | Final | Evidencia del cambio |
|---|---:|---:|---|
| Linux y terminal (WSL2) | 2 | 3 | Monitoreé simulaciones con `ps`, `tail` y `pkill`, administré procesos concurrentes y ejecuté barridos completos desde terminal. |
| Git y GitHub | 2 | 3 | Trabajé con ramas separadas e integré código, scripts, resultados y el informe en el repositorio del equipo. |
| **C con `pthreads` y alineación a 64 B** (B2) | 1 | 2 | Implementé `false_sharing.c` con `posix_memalign` y corregí el *deadlock* de `pthread_barrier_t` en modo SE de gem5. |
| Compilación cruzada (AArch64) y GCC | 1 | 2 | Compilé binarios estáticos AArch64 con y sin `USE_M5` y los validé en QEMU antes de simular. |
| **gem5 y subsistema Ruby** (B1) | 1 | 3 | Ejecuté 18 simulaciones de E5 y 2 validaciones de E6 con `ARM_MESI` y `ARM_MOESI`, comprendiendo el uso de `--ruby`. |
| **Protocolos MESI vs. MOESI** (B1) | 1 | 3 | Expliqué con datos reales el papel del estado *Owned* (O) frente a los *write-backs* de MESI bajo falso compartido y por qué en GEMM difieren en <0,16 %. |
| **Falso compartido** (B1) | 1 | 3 | Cuantifiqué su costo (hasta 9,70× en MESI) y demostré que el relleno a 64 B reduce los fallos L1D en >99 %. |
| Interpretar `stats.txt` (ROI y Ruby) | 1 | 2 | Extraje y contrasté ciclos, IPC y fallos de L1D/L2 de la ROI usando `parse_stats.py` y verificación manual. |
| Automatización con Bash | 2 | 2 | Adapté `run_e5.sh` a la infraestructura común (`common.sh`) para correr todo el barrido con un solo comando. |
| Python para gráficos | 2 | 2 | Generé las gráficas de E5 con apoyo de scripts y IA, pero aún necesito practicar más escritura autónoma en `matplotlib`. |
| **LaTeX y formato IEEE** (B3) | 2 | 3 | Redacté II-B, E5, Conclusiones y Resumen; resolví errores de paquetes (`booktabs`), entorno `abstract` sin cerrar y referencias cruzadas. |
| Análisis bajo presupuesto | 2 | 3 | Integré los hallazgos de E1–E6 para justificar `2n·w4·vl1024` (MESI) como recomendación equilibrada y `4n·w4·vl512` por menor tiempo. |

Las tres brechas prioritarias se cumplieron: **B1** (coherencia en Ruby) alcanzó nivel 3, **B2** (`pthreads` y alineación a 64 B) alcanzó su meta de nivel 2 y **B3** (LaTeX IEEE) llegó a nivel 3. La competencia que menos evolucionó fue la escritura autónoma de scripts en Python, ya que me apoyé en herramientas existentes del grupo y en IA para priorizar las simulaciones y el informe.

## 2. Juicio sobre cada estrategia

- **Experimentación propia (QEMU y gem5): muy eficaz.** Fue decisiva para cerrar B1 y B2. Medir que `gemm_omp` apenas cambia (<0,16 % en E5 y <0,08 % en E6) entre MESI y MOESI, mientras `fs-nopad` mejora casi 20 % con MOESI, me permitió entender la teoría desde evidencia real y no solo de memoria.
- **IA generativa verificada: eficaz cuando se valida contra el simulador.** Aceleró mucho la depuración del *deadlock* en `false_sharing.c` y los ajustes de LaTeX. Sin embargo, comprobé que no se puede confiar a ciegas: hubo que probar las hipótesis con corridas cortas en gem5 y revisar cada número contra `stats.txt`.
- **Documentación y lecturas técnicas: eficaz como respaldo.** Consultar el funcionamiento del estado *Owned* y las interconexiones coherentes (AMBA CHI) dio contexto real a las métricas de Ruby, aunque la documentación de gem5 requiere contrastarla siempre con la versión exacta instalada (v26).
- **Trabajo con pares: eficaz en la integración final.** Coordinar la estructura de `common.sh`, los CSV y las secciones del informe evitó duplicar esfuerzo y permitió cerrar una recomendación arquitectónica coherente con todos los experimentos.

## 3. Mejoras transferibles

1. **Validar casos mínimos antes de lanzar barridos largos:** correr primero una simulación corta (pocas iteraciones y 2 núcleos) y revisar `sim.log` evita perder tiempo con procesos colgados por *deadlocks* o mala configuración.
2. **Alinear el modelo de concurrencia con el entorno destino:** en simuladores como gem5 en modo SE, el número de hilos activos debe coincidir exactamente con los núcleos simulados; no asumir que el comportamiento en QEMU será idéntico al de gem5.
3. **Mantener el control de formato desde el inicio del documento:** compilar el `.tex` después de cada sección nueva evita acumular errores de entornos sin cerrar o desbordamientos del límite de páginas al cierre.
4. **Practicar la automatización en Python sin delegarla por completo:** en futuros proyectos de análisis de datos, escribir al menos un script propio de procesamiento y graficación para consolidar esa competencia.