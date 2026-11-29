# AC1 · Plan de aprendizaje individual

**Estudiante:** Victoria Slyn Cerdas López (Integrante 2 · líder de E3, benchmarks y coordinación de E6)
**Proyecto:** Arquitecturas paralelas para la multiplicación de matrices en gem5
**Fecha:** 10 noviembre 2026

## 1. Escala

| Nivel | Significado |
|---|---|
| 0 | Nunca lo he usado. |
| 1 | Lo entiendo en teoría. |
| 2 | Lo he hecho con guía. |
| 3 | Lo hago sola y podría explicarlo. |

## 2. Matriz de competencias

Niveles al **inicio** del proyecto. Cada nivel se justifica con un ejemplo concreto de lo que podía o no podía hacer.

| # | Competencia | Nivel inicial | Justificación (ejemplo) |
|---|---|---:|---|
| 1 | Linux y terminal | 2 | Navego carpetas, instalo con apt y ejecuto programas, pero todavía busco comandos menos comunes (heredocs, redirecciones, permisos). |
| 2 | Git y GitHub | 3 | Trabajo con ramas, commits y push sin ayuda; configuré la rama del proyecto y el `.gitignore` yo misma. |
| 3 | C con punteros y memoria dinámica | 2 | Uso `malloc`/`free` y arreglos 2D aplanados, pero me cuesta razonar sobre alineamiento y acceso a memoria. |
| 4 | Compilación cruzada y banderas de GCC | 1 | Sabía que existía, pero nunca había compilado para otra arquitectura ni elegido banderas como `-static` o `-march`. |
| 5 | Make | 2 | He usado Makefiles hechos por otros; escribir reglas con variables y dependencias propias lo hice con guía. |
| 6 | gem5 | 2 | Conozco su propósito y los modelos de CPU de la teoría del curso, pero no lo he configurado ni corrido por mi cuenta. |
| 7 | Interpretar `stats.txt` (IPC, CPI, fallos) | 2 | Entiendo IPC y CPI en teoría y los he calculado en ejercicios, pero no he buscado métricas en un `stats.txt` real. |
| 8 | Pipeline superescalar / fuera de orden | 2 | Explico las etapas, el ROB y la cola de instrucciones con apuntes, pero aún no relaciono un parámetro con un resultado medido. |
| 9 | SVE e intrínsecos | 1 | Conocía SIMD en teoría; nunca había programado con vectores ni predicados. |
| 10 | Jerarquía de caché y localidad | 1 | Conozco los conceptos de L1/L2 y localidad, pero no sé predecir cómo afecta el orden de los bucles a los fallos. |
| 11 | Python para análisis (pandas, matplotlib) | 2 | He hecho gráficos simples; unir varios CSV y automatizar gráficos lo hago con ayuda. |
| 12 | Escritura técnica IEEE | 3 | He escrito informes en formato IEEE con figuras, tablas y referencias. |

Las competencias 4, 9 y 10 están en nivel 1. La compilación cruzada (4) no se prioriza porque se empieza a cerrar en la semana 1 al compilar los benchmarks para AArch64 y validarlos en QEMU.

## 3. Brechas prioritarias

| Brecha | Por qué es prioritaria | Meta medible | Fecha | Evidencia esperada |
|---|---|---|---|---|
| **B1.** SVE e intrínsecos (1 → 3) | Lidero E3. Las extensiones vectoriales escalables (SVE2, SME, RVV) son la tendencia actual para IA en el borde. | Escribir `gemm_sve.c` con intrínsecos ACLE agnóstico a la VL y validarlo con VL de 128 a 1024 bits. | Fin de semana 1 | `src/gemm_sve.c`, captura `paso5_desensamblado.png` |
| **B2.** Jerarquía de caché y localidad (1 → 2) | Sin esto no puedo explicar por qué el speedup de SVE no escala con VL (la rúbrica pide causas, no solo números). | Explicar con fallos de L1D medidos en gem5 el límite del speedup de E3. | Fin de semana 2 | Informe §E3 y §E6 |
| **B3.** Interpretar `stats.txt` (2 → 3) | Todas mis conclusiones de E3 y la tabla de E6 dependen de leer bien las métricas de la ROI; las métricas de gem5 cambian entre versiones. | Extraer ciclos, instrucciones, IPC y fallos de L1D/L2 de la ROI con un script de Python y obtener el mismo resultado que a mano en una corrida. | Mitad de semana 2 | `scripts/e3_speedup.py`, `results/e3/e3.csv` |

**Estrategias previstas** (para la bitácora AC3): práctica guiada con documentación oficial (gem5, ACLE), lectura de artículos (Stephens et al., 2017), validación propia con QEMU y gem5, consulta con IA generativa verificada con simulación y explicación a compañeros en las reuniones.

## 4. Relación con el cambio tecnológico

Las tres brechas apuntan a cómo se diseñan hoy los procesadores para IA en el borde. Las extensiones vectoriales escalables como SVE, SVE2 y RVV permiten que un mismo programa aproveche vectores más largos sin recompilar, y la siguiente generación (Arm SME) ya agrega instrucciones específicas para multiplicar matrices. Pero ninguna de estas extensiones sirve si los datos no llegan a tiempo desde la memoria, por eso la jerarquía de caché es la otra mitad del problema. Y como estas decisiones se toman antes de fabricar un chip, saber medirlas en un simulador como gem5 e interpretar bien sus estadísticas es lo que permite justificar un diseño con evidencia.
