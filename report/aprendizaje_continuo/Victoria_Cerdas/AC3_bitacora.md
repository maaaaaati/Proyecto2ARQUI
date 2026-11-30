# AC3 · Bitácora de aprendizaje

**Estudiante:** Victoria Slyn Cerdas López (Integrante 2 · líder de E3, benchmarks y coordinación de E6)
**Periodo real de trabajo:** 10/11/2026 – 28/11/2026

> **Fuente de los datos.** Las horas salen del historial de git (hora de cada commit de `vicerdas`) y de las capturas en `report/evidencias/`. Los tiempos de trabajo son estimaciones: cada sesión fue una tarde larga, de unas 6 horas, y el commit marca el momento en que terminé cada tarea, no cuándo empecé.

**Tipos de estrategia:** **D** = documentación oficial · **L** = lectura de fuentes técnicas · **E** = experimentación propia (QEMU, gem5) · **V** = verificación cruzada (error forzado, comparar con otra corrida) · **IA** = asistente de IA generativa con verificación propia · **P** = trabajo con pares (ramas, PR, pedir ayuda)

**Brechas del AC1:** **B1** SVE e intrínsecos · **B2** jerarquía de caché y localidad · **B3** interpretar `stats.txt`

## Resumen: plan vs. realidad

| Tarea | Plan (repartición) | Real | Diferencia |
|---|---|---|---|
| `gemm_scalar.c`, `gemm_sve.c`, validación N = 16 | Semana 1 (05–11/11) | 10/11 | a tiempo |
| Plan AC1 y ficha AC2 | Semana 1 | 10/11 | a tiempo |
| E1 con Minor | Semana 1 | — | No lo hice: lo corrió I1 el 25/11 (`results/e1/minor_*`) |
| E3: escalar vs. SVE, VL 128–1024 | Semana 2 (12–18/11) | 26/11 | +8 días. Bloqueada sin gem5 (sin espacio en disco para compilarlo) |
| Coordinar E6 y 2 configuraciones propias | Semana 3 (19–25/11) | 26/11 | +1 día. Hice 8 configuraciones y la sensibilidad con N = 256 |
| Sección E6 del informe | Semana 4 | 26/11 | a tiempo |
| Diapositivas y guion de E3 y E6 para el video | Semana 4 | 28/11 | a tiempo |
| Respuestas escritas a preguntas del video | Semana 4 | — | en curso: video publicado el 29/11 (https://youtu.be/uJ73SWN7_0c); plazo de 3 días, hasta el 02/12 |

Mi trabajo técnico se concentró en **dos sesiones largas (10/11 y 26/11)**. Entre ellas estuve bloqueada: no tenía gem5 compilado.

## Registro

### 10/11 · Sesión 1: entorno, benchmarks, Makefile, AC1 y AC2 (≈6 h; commits de 21:50 a 22:31)

| Hora | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| 21:50 | Instalar `gcc-aarch64-linux-gnu` y `qemu-user`; compilar un "hola mundo" estático y ejecutarlo en QEMU. Clonar el repositorio, crear la rama `integrante2/benchmarks` y un `.gitignore` | Comp. 4 (nivel 1) | D, IA | ~1 h | `file` confirma *ARM aarch64, statically linked*. Aprendí que QEMU valida que el código sea correcto, pero no mide ciclos | `d4b1626` |
| 22:00 | `gemm_scalar.c`: orden i-k-j, datos enteros pequeños (sumas exactas en float), verificación independiente i-j-k y ROI con `#ifdef USE_M5`. Compilado con `-fno-tree-vectorize` porque GCC 12+ vectoriza con NEON en `-O2` | Línea base honesta, ROI sin inicialización | E, V | ~1 h | N = 16, 64 y 128 correctos (checksums 20, 5 y −14). Metí un error a propósito y la verificación dio FALLO | `0eaf769`, `paso4_gemm_scalar_ok.png` |
| 22:19 | `gemm_sve.c` con intrínsecos ACLE (`svdup`, `svld1`, `svmla`, `svst1`) y `svwhilelt` para no depender de la VL. Probado en QEMU con VL de 128 a 1024 bits; revisé el desensamblado | B1 | L, E, IA | ~1,5 h | 12/12 pruebas correctas con los mismos checksums del escalar. Identifiqué el bucle `whilelt`–`ld1w`–`ld1w`–`fmad`–`st1w` y que el `fmadd` escalar venía de la verificación. **Meta de B1 cumplida** | `806a49f`, `paso5_desensamblado.png` |
| 22:31 | Clonar gem5 v26.0 (rama `stable`) y compilar solo `util/m5`. Makefile con dos variantes, `bin/gem5/` (con ROI) y `bin/qemu/` (para validar), y `make test` | Comp. 5 (Make) | D, E | ~1 h | `make test` pasa todas las pruebas; `nm` confirma `m5_reset_stats` y `m5_dump_stats`. Aprendí que un binario con m5ops no corre en QEMU (*Illegal instruction*) | `72cf090`, `paso6_libm5_nm.png` |
| — | Intento de compilar gem5: necesita 10–15 GB y tenía 5,5 GB libres. Decidí no arriesgar el sistema y escribí al grupo qué tenía listo, qué necesitaba y para qué | Simular E1 y E3 | P | ~0,5 h | Quedé bloqueada hasta tener gem5 | Mensaje al grupo del 10/11 |
| — | AC1 (matriz de 12 competencias, brechas B1–B3) y AC2 (Arm SME/SME2 y RISC-V RVV 1.0) | Diagnóstico y vigilancia | L, IA | ~1 h | Entendí que SME ataca el mismo límite de memoria que tiene mi bucle SVE (2 cargas y 1 almacenamiento por FMA) | `AC1_plan_aprendizaje.md`, `AC2_vigilancia_tecnologica.md` |

**Qué aprendí:** probar cada paso pequeño en QEMU antes de seguir me dejó los benchmarks listos y verificados sin tener gem5. Pero no resolví a tiempo cómo conseguir el simulador, y eso me costó las dos semanas siguientes.

### 11/11 – 25/11 · Periodo de bloqueo

Sin sesiones de trabajo técnico: dependía de un gem5 compilado. El entorno del grupo estuvo disponible el 21/11 (`aa6ac2e`, I3), pero no lo pedí hasta el 26/11. Mientras tanto, I1 corrió E1 completo, incluida la parte con Minor que me tocaba.

### 26/11 · Sesión 2: gem5, E3, E6 e informe (≈6 h; commits de 19:03 a 21:47)

| Hora | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| — | Revisar el estado del repositorio. Pedirle a Matías (I3) solo el ejecutable `gem5.opt` (1,1 GB). Verificar que mi copia de gem5 fuera la misma versión (`9d36889`) y que no faltaran librerías (`ldd`) | Correr gem5 sin espacio para compilarlo | P, D | ~1 h | gem5 26.0 funcionando en mi computadora | — |
| 19:03 | Primera versión de `run_e3.sh` y `e3_speedup.py` | Un comando por experimento | IA | ~0,5 h | Versión inicial | `35e4156` |
| 20:00 | Primera simulación propia: `gemm_scalar` con N = 16 en TimingSimple | Validar en gem5 | E, V | ~0,2 h | Verificación OK (checksum 20) | `paso8_gem5_primera_corrida.png` |
| 20:04 | `run_e3.sh` siguiendo la estructura de `common.sh` de I3 (10 corridas, chequeo de OK y gráficos) y `e3_speedup.py` (speedup, carriles, eficiencia y reducción de instrucciones) | Reproducibilidad | IA, P | ~0,3 h | Scripts en la rama `integrante2/e3` | `14f866c` |
| 20:12 | Correr las 10 simulaciones de E3. Comparar a mano la corrida escalar N = 128 con la de E1 | B3 | E, V | ~0,5 h | Todas OK. Escalar N = 128: 18 887 201 ciclos frente a 18 887 655 en E1 (< 0,003 %): el script y mi lectura coinciden. **Meta de B3 cumplida** | `572ddd7`, `paso9_e3_tabla.png` |
| 20:24 | Analizar el speedup (7,8× a 47,8×, por encima de los carriles): reducción de instrucciones × aumento de IPC. Contar en el desensamblado 7 instrucciones por elemento (escalar) y 12 por vector (SVE). Redactar la sección E3 | B1, B2 | E, IA | ~1 h | Sección E3 del informe. Avance en B2: expliqué la caída con VL largo por el tamaño de línea y la capacidad de la L1D | `598c58a` |
| 20:37 | E6: configuraciones 4:2:512 y 2:2:1024 | E6 | E | ~0,2 h | 2 núcleos con VL 1024 (costo 18) casi empatan a 16 núcleos simples (costo 32) | `8cd65c0` |
| 20:40 | E6: 2:4:1024 y 1:2:1024 | E6 | E | ~0,1 h | Con SVE el ancho 4 sí ayuda (−27 %), al contrario que en E2 | `cc68388`, `paso10_e6_tabla.png` |
| 21:14 | E6: 2:8:1024, 4:4:512, 1:4:1024 y 1:8:1024. Modificar `run_e6.sh` para guardar en otra carpeta y correr 3 configuraciones con N = 256 (22 min) | E6, B2 | E | ~0,5 h | Con N = 256 el orden se invierte y ganan los 16 núcleos simples: los fallos de L1D suben del 3 % al 27–33 %. **Meta de B2 cumplida** | `e7ca3ef`, `paso11_e6_tabla_completa.png`, `paso12_e6_n256.png` |
| 21:28 | Sección E6 completa: tabla, recomendación, sensibilidad al presupuesto 16 y a N, enlace al repositorio | Informe | IA | ~0,5 h | 10 configuraciones, recomendada 2 núcleos · ancho 4 · VL 1024 (costo 20) | `448c5ee` |
| 21:35 | Traer `main` a mi rama (`git pull`, merge sin conflictos) | Comp. 2 (Git) | P | ~0,1 h | Rama al día con los PR de I1 | `567a341` |
| 21:47 | Quitar el E6 viejo que quedó duplicado al pegar la sección | Informe | V | ~0,1 h | Informe sin pendientes de E6; PR #4 aprobado e integrado a `main` por I1 | `2bc3a3d` |

**Qué aprendí:** el speedup superó al número de carriles, y eso no lo esperaba: la hipótesis de la semana 1 solo decía que crecería menos que la VL. Lo entendí separando el speedup en dos factores y mirando el desensamblado. La sensibilidad con N = 256 me enseñó que la mejor arquitectura depende de si los datos caben en caché.

### 28/11 · Sesión 3: video y cierre (≈6 h)

| Hora | Acción | Necesidad | Estrategia | Tiempo | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| — | Revisar E5 y las 2 configuraciones con Ruby que agregó I4: con 8 núcleos, MESI, MOESI y cachés clásicas difieren en menos de 0,1 % en GEMM | E6 | V | ~0,5 h | E6 queda con 12 configuraciones; actualizar el informe | `results/e6/e6.csv` |
| — | Gráficos grandes y diapositivas de E3 y E6 con el guion de cada una | Video | IA | ~3 h | Bloque de E3 (~1:35) y propuesta de E6 (~3:10) | Presentación del video |
| — | Pasar AC1–AC4 al formato del grupo y subirlos | Entregables | P | ~1 h | Documentos en `report/aprendizaje_continuo/Victoria_Cerdas/` | este commit |

## Lo que no se hizo (según la repartición)

- **E1 con Minor:** lo corrió I1, porque yo no tenía gem5 en la semana 1.
- **Python propio:** usé los scripts de análisis del grupo y los que hice con IA; no escribí uno sola.
- **Respuestas a las preguntas del video:** el video se publicó el 29/11 (https://youtu.be/uJ73SWN7_0c). Las preguntas se responden por escrito hasta el 02/12.

## Resumen de estrategias

| Estrategia | Entradas | Valoración |
|---|---|---|
| Experimentación propia (QEMU, gem5) | 10/11 (todas), 26/11 (20:00–21:14) | La más eficaz: cada resultado raro me obligó a entender el porqué. |
| Documentación oficial | 10/11 (21:50, 22:31), 26/11 (gem5) | Útil para arrancar; los nombres y rutas de gem5 cambian entre versiones. |
| Lectura de fuentes técnicas | 10/11 (22:19, AC2) | Me dio vocabulario y el porqué del diseño (predicados, VLA, SME). |
| Trabajo con pares | 10/11 (gem5), 26/11 (gem5, 20:04, 21:35) | Me desbloqueó, pero depender del entorno de otros me costó dos semanas sin simular. |
| IA generativa (verificada) | 10/11, 26/11, 28/11 | Acelera mucho; solo confié en lo que comprobé compilando o simulando. |

## Declaración de uso de IA

Usé un asistente de IA generativa (Claude) para explicar conceptos, proponer código (`gemm_scalar.c`, `gemm_sve.c`, el Makefile, `run_e3.sh`, `e3_speedup.py`), estructurar las secciones E3 y E6 del informe, preparar los gráficos y el guion del video y redactar estos documentos.

Verificación propia de cada resultado:

- Benchmarks validados en QEMU (N = 16, 64, 128; VL 128–1024) y en gem5, con checksums idénticos entre versiones.
- Error forzado en la verificación para comprobar que detecta fallos.
- Corrida escalar de E3 comparada con la de E1 (< 0,003 % de diferencia).
- Todos los números de las secciones E3 y E6 provienen de mis propias simulaciones (`results/e3/`, `results/e6/`, `results/e6_n256/`).
