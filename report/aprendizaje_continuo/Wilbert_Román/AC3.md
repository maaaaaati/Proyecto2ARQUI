**Estudiante:** Wilbert Román Rodríguez 
**Periodo de trabajo:** 10/11/2026 – 29/11/2026

> **Fuente de los datos.** Registro basado en las sesiones reales de trabajo, los resultados almacenados en `results/e5/` y `results/e6/`, y la edición del informe en LaTeX. Los tiempos son estimaciones por sesión.

**Tipos de estrategia:** **D** = documentación oficial · **L** = lectura de fuentes técnicas · **E** = experimentación propia (QEMU, gem5) · **V** = verificación cruzada · **IA** = asistente de IA generativa con verificación propia · **P** = trabajo con pares

**Brechas del AC1:** **B1** Coherencia en gem5 Ruby (MESI vs. MOESI) · **B2** `pthreads` y alineación a 64 B · **B3** LaTeX IEEE e integración

## Resumen: plan vs. realidad

| Tarea | Plan (repartición) | Real | Diferencia |
|---|---|---|---|
| `src/false_sharing.c` y validación con/sin relleno | Semana 1 | Semanas 2–3 | Retraso por depuración de *deadlock* en barreras bajo gem5 SE |
| Prueba inicial de Ruby (`ARM_MESI` y `ARM_MOESI`) | Semana 2 | Semana 3 | Ejecutada en conjunto con el barrido completo de E5 |
| Barrido completo de E5 (18 corridas) y gráficos | Semana 3 | Semana 3 (25–28/11) | Completado con `false_sharing` (`nopad`/`pad`) y `gemm_omp` ($N=64$) |
| 2 configuraciones propias en E6 con Ruby | Semana 3 | Semana 4 (28/11) | Completado (`8:2:128:mesi` y `8:2:128:moesi`) |
| Secciones II-B, VII (E5), IX (Conclusiones), Resumen y formato IEEE | Semana 4 | Semana 4 (28–29/11) | A tiempo; ajustado a límite de 8 páginas |
| Revisión cruzada de E2 (PR de I1) | Semana 4 | 29/11 | Completada: `report/evidencias/revision_cruzada_E2_Wilbert_Roman.md` (aprobado; observación sobre `LQFullEvents`) |
| Grabación/edición de video y enlace en informe | Semana 4 | 29/11 | Completado: publicado como no listado (https://youtu.be/uJ73SWN7_0c, 13:51 min) y enlazado en las Conclusiones del informe |

## Registro

### Semanas 1–2 · Preparación del entorno, AC1/AC2 y primera versión de `false_sharing.c` (≈4 h)

| Sesión | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| S1 | Revisar enunciado, repartición de roles y teoría de coherencia (MESI vs. MOESI, líneas de 64 B y falso compartido). Elaborar AC1 y AC2. | Diagnóstico y vigilancia | L, D | ~1,5 h | Brechas B1–B3 definidas; relación con AMBA CHI y CXL documentada. | `AC1_plan_aprendizaje.md`, `AC2_vigilancia_tecnologica.md` |
| S2 | Implementar `src/false_sharing.c` con `pthreads`, `posix_memalign` a 64 B y delimitación de ROI con `m5_reset_stats()` / `m5_dump_stats()`. Compilar para QEMU y gem5. | B2 | D, E, IA | ~2,5 h | Validación funcional `OK` en QEMU para `nopad` y `pad` (4 hilos, 10 000 iteraciones). | `src/false_sharing.c` |

### Semana 3 · Depuración de `false_sharing.c`, barrido completo de E5 y gráficos (≈7 h)

| Sesión | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| S3 | Crear `scripts/run_e5.sh` y lanzar las primeras pruebas de Ruby con `ARM_MESI` y `ARM_MOESI`. Detectar que las simulaciones de `false_sharing` quedaban pegadas al 99 % de CPU tras >20 min. | B1, B2 | E, D | ~2 h | Identifiqué que no era lentitud normal: los procesos se bloqueaban y saturaban el límite `JOBS=4` de `common.sh`. | Logs de `ps aux` y `sim.log` |
| S4 | Analizar el código de `false_sharing.c` con apoyo de IA (Claude y Gemini) y detectar el *deadlock*: `main` creaba `num_threads` hilos extra y usaba barreras de `num_threads + 1`, excediendo los contextos disponibles en gem5 SE (`-n 2/4/8`). Corregir para que `main` sea `tid=0` y solo se creen `num_threads - 1` hilos. | B2 | IA, E, V | ~1,5 h | Recompilado y validado con prueba corta y luego con `ITERS=10000`; todas las corridas imprimieron `OK` y terminaron correctamente. **Meta de B2 cumplida.** | `src/false_sharing.c` |
| S5 | Ejecutar las 18 simulaciones completas de E5 (MESI y MOESI $\times$ 2, 4, 8 núcleos $\times$ `fs-nopad`, `fs-pad`, `gemm_omp` $N=64$). Extraer métricas con `parse_stats.py` y generar gráficos de ciclos y fallos L1D. | B1 | E, V, IA | ~3,5 h | `fs-nopad`: MOESI reduce ciclos 19,4 %–19,8 % y fallos L1D en ~71 % frente a MESI; `fs-pad` logra hasta 9,70× en MESI y 7,73× en MOESI; en `gemm_omp` difieren en <0,16 %. **Meta de B1 cumplida.** | `scripts/run_e5.sh`, `results/e5/e5.csv`, `fig/e5_false_sharing_cycles.png` |

**Qué aprendí:** validar un programa en QEMU garantiza que la lógica sea correcta, pero no detecta restricciones del modo SE de gem5 (como el número exacto de contextos de hardware frente a los hilos de `pthreads`). Probar primero con iteraciones bajas y revisar `sim.log` ahorra horas de simulación desperdiciadas.

### Semana 4 · Validación Ruby en E6, redacción del informe IEEE y cierre (≈6 h)

| Sesión | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| S6 | Correr 2 configuraciones propias en E6 con Ruby (`8:2:128:mesi` y `8:2:128:moesi`) para verificar el efecto del protocolo sobre `gemm_omp_sve` ($N=128$). | E6, B1 | E, V | ~1 h | Clásico: 0,2751 ms; MESI: 0,2751 ms; MOESI: 0,2753 ms (<0,08 % de variación). Confirma que MESI basta para GEMM particionado por filas. | `results/e6/e6.csv` |
| S7 | Redactar la descripción de `false_sharing` (II-B), la Sección VII (E5) completa con Tabla 8 y Fig. 8, las Conclusiones (IX) y el cierre del Resumen. | B3 | IA, V, P | ~3 h | Secciones integradas con datos reales de las simulaciones y coherentes con E1–E6 del equipo. | `informe.pdf` |
| S8 | Depurar errores de formato en LaTeX: adaptar Tabla 8 al estilo de cuadrícula sin `booktabs`, corregir `\end{abstract}` faltante (que ponía todo el PDF en negrita), restaurar `\label{sec:conclusiones}` para quitar `??` y ajustar el documento a 8 páginas. | B3 | E, V, IA | ~2 h | PDF compilado limpio, sin errores de referencia y listo para pegar el enlace del video. **Meta de B3 cumplida.** | `informe.pdf` |

## Cierre de pendientes

- **Revisión cruzada de E2:** completada el 29/11 (`report/evidencias/revision_cruzada_E2_Wilbert_Roman.md`).

## Resumen de estrategias

| Estrategia | Entradas | Valoración |
|---|---|---|
| Experimentación propia (QEMU, gem5) | S2, S3, S4, S5, S6, S8 | Clave para detectar el *deadlock* real en modo SE y comprobar que MOESI no aporta ventaja en GEMM sin falso compartido. |
| IA generativa (verificada) | S2, S4, S5, S7, S8 | Muy útil para diagnosticar el bug de `pthread_barrier_t`, depurar errores de LaTeX y estructurar tablas; todo se validó compilando y simulando. |
| Documentación y lecturas técnicas | S1, S2, S3 | Necesaria para interpretar los estados M y O en Ruby y entender por qué `nopad` dispara *write-backs* en MESI. |
| Trabajo con pares | S7 | Integrar mis secciones con los resultados de E1–E4 y E6 del equipo permitió construir conclusiones consistentes. |

## Declaración de uso de IA

Utilicé asistentes de IA generativa (Gemini y Claude) como apoyo para diagnosticar el *deadlock* de hilos en `false_sharing.c`, estructurar `scripts/run_e5.sh`, generar el código de las gráficas, redactar y ajustar el formato LaTeX de las secciones II-B, VII, IX y Resumen, y organizar estos documentos de aprendizaje continuo.

Verificación propia de cada resultado:
- Compilación y ejecución de `false_sharing.c` en QEMU y gem5 comprobando la salida `OK` y la consistencia del conteo total (`num_threads * iters`).
- Revisión directa de los 18 archivos `stats.txt` de E5 y de las 2 corridas Ruby de E6 para confirmar `roi_ok`, ciclos y fallos de L1D/L2.
- Verificación visual del PDF compilado en LaTeX tras cada ajuste de tablas, etiquetas y límite de páginas.