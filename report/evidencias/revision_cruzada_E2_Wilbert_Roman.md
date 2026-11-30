# Revisión cruzada del experimento E2

**Proyecto:** Proyecto 2 — Arquitectura de Computadores
**Revisor:** Wilbert Román — Integrante 4
**Experimento revisado:** E2 — Núcleo superescalar: ancho × ROB (líder: Marvin Zelaya, Integrante 1)
**Fecha:** 29 de noviembre de 2026

## 1. Qué se revisó

| Elemento | Archivo |
|---|---|
| Benchmark | `src/gemm_scalar.c` (binario `bin/gem5/gemm_scalar`) |
| Script de corrida | `scripts/run_e2.sh` |
| Datos crudos | `results/e2/w{1,2,4,8}_rob{32,64,192}_n128/` (`stats.txt`, `cmd.txt`, `run.meta`) |
| CSV | `results/e2/e2.csv`, `e2_analysis.csv`, `e2_counters_verified.csv` |
| Informe | `Informe/informe.tex`, sección E2 (Tabla y Fig. de IPC) |

Configuración: `ArmO3CPU`, un núcleo, cachés clásicas L1 y L2, GEMM escalar con N = 128. Se varían juntos los 5 anchos (fetch, decode, rename, issue y commit) con W = 1, 2, 4 y 8, y el ROB con 32, 64 y 192 entradas. En total son 12 corridas.

## 2. Verificaciones

| Verificación | Resultado |
|---|---|
| Las 12 corridas tienen ROI (`roi_ok = 1` y dos bloques en `stats.txt`, el primero es la ROI) | Correcto |
| `cmd.txt` aplica los 5 anchos y `numROBEntries` con los valores de la carpeta | Correcto |
| Los parámetros tienen efecto: `ROBFullEvents` cambia con W y con el ROB (649 → 5 206 799 con ROB 32) | Correcto |
| Instrucciones de la ROI idénticas en las 12 corridas (14 779 399), es decir, se ejecutó el mismo programa | Correcto |
| Control con E1: W = 8 y ROB 192 son los valores por defecto de `BaseO3CPU` (`fetchWidth = 8`, `numROBEntries = 192`), y esa corrida da **18 887 655 ciclos, exactamente lo mismo que E1 con O3** | Correcto (reproducible entre experimentos) |
| Los 12 IPC de la Tabla y de la Fig. de E2 coinciden con `e2.csv` | Correcto |
| Mejora de 1,21 % de W = 1 a W = 4 con ROB 192 (0,773118 → 0,782490) | Correcto (recalculado) |
| Diferencia de 0,031 % entre W = 8 y W = 2 con ROB 32 | Correcto (0,0305 %) |
| `ROBFullEvents` 649 → 5 206 799 (ROB 32) e `IQFullEvents` 4 y 117 822 (ROB 192, W = 4 y 8) | Correcto |
| Fallos de predicción de saltos "entre 16 518 y 16 524" | Casi: el máximo en el CSV es **16 523** |
| `run_e2.sh` reproduce el barrido con un comando y genera `e2_ipc.png` y `e2_cycles.png` | Correcto |

Las carpetas de E2 no tienen `sim.log`, porque se corrieron en la máquina de I1 con una versión anterior de `common.sh`. Por eso no se puede comprobar el checksum desde el repositorio. Las instrucciones idénticas en las 12 corridas y la coincidencia exacta con E1, que sí verificó el resultado, lo compensan.

## 3. Observaciones

### 3.1 Con ROB 192 el cuello de botella pasa a la cola de *loads* (importante)

El informe dice que el límite viene de dependencias y estructuras internas, "sin atribuirlo a una única causa". Los contadores de la ROI permiten precisarlo más:

| W | ROB 32: `ROBFullEvents` | ROB 192: `LQFullEvents` | IPC (ROB 32 / 192) |
|---:|---:|---:|---|
| 1 | 649 | 8 548 | 0,7725 / 0,7731 |
| 2 | 2 020 648 | 8 226 819 | 0,7894 / 0,7820 |
| 4 | 3 670 180 | 13 392 677 | 0,7819 / 0,7825 |
| 8 | 5 206 799 | **16 252 736** | 0,7896 / 0,7825 |

Con ROB 32 o 64, lo que se llena es el ROB. Con ROB 192, el ROB ya no se llena (`ROBFullEvents` no aparece), pero la cola de *loads* (`LQEntries = 32` por defecto en `BaseO3CPU`) bloquea el renombrado en 16,3 millones de los 18,9 millones de ciclos de la ROI con W = 8, el 86 %. La ventana siempre está llena de *loads* que esperan. Agrandar una estructura solo mueve el bloqueo a la siguiente, y el IPC queda en ≈ 0,78.

Esto respalda con datos la conclusión de E3: el GEMM escalar está limitado por la latencia de cada iteración (≈ 9 ciclos por iteración del bucle interno), no por el ancho ni por el tamaño del ROB.

**Sugerencia:** agregar una frase en "Restricciones microarquitectónicas" con `LQFullEvents` (16 252 736 con W = 8 y ROB 192).

### 3.2 Contadores ausentes (menor)

El informe dice que los contadores ausentes "no se interpretaron como valores nulos". Es una decisión prudente, pero gem5 no imprime algunos contadores cuando valen 0, igual que pasó con los fallos de caché en el parser (`2cfba8d`). Además, la ausencia es coherente con lo esperado: `ROBFullEvents` falta justo con ROB 192, donde se llena antes la LQ. Se puede escribir que "no aparecen porque valen 0", o dejarlo como está.

### 3.3 ROB 32 es ≈ 1 % más rápido que ROB 192 con W = 2 y W = 8 (menor)

El informe lo menciona ("no garantiza una mejora monotónica") sin explicarlo. Los datos muestran una correlación: con ROB 192 hay más fallos de L1D (95 606 vs. 89 366 con W = 2, y 96 731 vs. 89 495 con W = 8). Con más *loads* en vuelo, la ventana grande genera más fallos de L1D. Es una hipótesis compatible con 3.1, no una causa demostrada. La diferencia es pequeña, pero vale una nota si hay espacio.

### 3.4 Fortaleza del análisis

La conclusión principal (el IPC escalar se satura en ≈ 0,78 con cualquier ancho y ROB) está bien sustentada, y el control con E1 (mismos ciclos exactos) da confianza en todo el barrido. La Fig. de E2 usa un eje Y de 0,768 a 0,793, que amplía visualmente diferencias de ≈ 2 %. El texto aclara que las diferencias son pequeñas, así que no induce a error.

## 4. Conclusión

E2 está completo, es reproducible con `bash scripts/run_e2.sh` y sus números coinciden con los datos crudos. Hay una corrección menor (16 523 en vez de 16 524) y una sugerencia de fondo (3.1) que explica la saturación con un contador concreto. **Aprobado.**
