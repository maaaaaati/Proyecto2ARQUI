# Revisión cruzada del experimento E4

**Proyecto:** Proyecto 2 — Arquitectura de Computadores
**Revisora:** Victoria Slyn Cerdas López — Integrante 2
**Experimento revisado:** E4 — Multiprocesador de memoria compartida (líder: Matías Camacho, Integrante 3)
**Fecha:** 29 de noviembre de 2026

## 1. Qué se revisó

| Elemento | Archivo |
|---|---|
| Benchmark paralelo | `src/gemm_omp.c` |
| Script de corrida | `scripts/run_e4.sh`, `scripts/amdahl.py` |
| Datos crudos | `results/e4/c{1,2,4,8}_n{64,128}/` y `results/e4_full/` (`stats.txt`, `sim.log`, `cmd.txt`) |
| CSV | `results/e4/e4.csv`, `results/e4_full/e4.csv` |
| Informe | `Informe/informe.tex`, sección E4 |

Configuración: `ArmO3CPU` de ancho 2 (fetch, decode, rename, issue y commit), cachés clásicas L1 privadas y L2 compartida, 1, 2, 4 y 8 núcleos, N = 64 y 128, con dos modos de medición: ROI solo del cálculo y programa completo (`full`). En total son 16 corridas.

## 2. Verificaciones

| Verificación | Resultado |
|---|---|
| Las 16 corridas tienen ROI (`roi_ok = 1`) | Correcto |
| Hilos = núcleos simulados (p. ej. `-n 8` y `-o "128 8"` en `cmd.txt`) | Correcto |
| `sim.log` termina con OK, y el checksum coincide con el de mis benchmarks: −14,0 con N = 128, igual que `gemm_scalar` y `gemm_sve` | Correcto (verificación cruzada entre E3 y E4) |
| ROI del cálculo después de crear los hilos y entre barreras; la verificación queda fuera | Correcto (`gemm_omp.c`, líneas 134–138) |
| Ciclos, *S(p)*, *E(p)* y fallos de L1D y L2 de la Tabla de E4 coinciden con `e4.csv` | Correcto (recalculados) |
| Karp-Flatt *e(p)* por cada *p* | Correcto (recalculado, ver 3.1) |
| Ajuste de Amdahl: *f* = 6,0 × 10⁻⁴ (N = 64) y 8,1 × 10⁻⁵ (N = 128) | Correcto (recalculado por mínimos cuadrados) |
| Modo `full`: *S*(8) = 7,169 (N = 128) y 6,040 (N = 64); *f* = 0,0164 y 0,0447 | Correcto (recalculado) |
| Instrucciones de la ROI casi constantes con *p* (+0,006 % de 1 a 8 núcleos, N = 128) | Correcto |
| Fallos de L2 crecen exactamente 3 por núcleo (3, 6, 12, 24) | Correcto |

## 3. Observaciones

### 3.1 Redondeo de *e(p)* con N = 128 (menor)

En la tabla de E4, *e(p)* con N = 128 aparece como 0,00005 (*p* = 2), 0,0001 (*p* = 4) y 0,0001 (*p* = 8). Los valores recalculados son 5 × 10⁻⁵, 1,2 × 10⁻⁴ y 6 × 10⁻⁵. Con *p* = 8 el valor se redondeó hacia arriba, y con *p* = 2 se usó una cifra más. No cambia ninguna conclusión, pero conviene usar la misma precisión en toda la columna, por ejemplo en unidades de 10⁻⁵.

**Sugerencia:** escribir la columna como *e(p)* × 10⁵: 113, 63 y 42 para N = 64, y 5, 12 y 6 para N = 128.

### 3.2 Conexión con E2 y E3 (sugerencia)

Con un núcleo, E4 da un IPC de 0,782 (N = 128). Coincide con la saturación del IPC escalar que encontró E2 (≈ 0,78 con cualquier ancho) y con la corrida escalar de E3 (0,784). Vale la pena una frase que lo diga, porque muestra que las tres mediciones son consistentes entre sí.

También conecta con E6: con 8 núcleos de ancho 2, la versión SVE con VL de 128 bits termina en 550 102 ciclos, frente a 2 363 489 de E4 (4,3× más rápida). El escalamiento casi lineal entre núcleos de E4 se mantiene, y se multiplica con la ganancia del vector de E3.

### 3.3 Fortaleza del análisis

La comparación entre la ROI del cálculo (*f* ≈ 10⁻⁴) y el programa completo (*f* ≈ 1,6 %) es la parte más valiosa de la sección: muestra que dónde se pone la ROI cambia la respuesta a la pregunta guía de Amdahl. La explicación de por qué los fallos de L1D crecen con *p* con N = 64 y se mantienen con N = 128 está bien argumentada con los datos.

## 4. Conclusión

E4 está completo, es reproducible con `bash scripts/run_e4.sh` y sus números coinciden con los datos crudos. Solo hay una corrección menor de formato (3.1) y una sugerencia de conexión con E2, E3 y E6 (3.2). **Aprobado.**
