# Revisión cruzada del experimento E3

**Proyecto:** Proyecto 2 — Arquitectura de Computadores (EL4314)  
**Revisor:** Marvin Zelaya — Integrante 1  
**Experimento revisado:** E3 — Extensión vectorial SVE  
**Fecha:** 29 de noviembre de 2026

## 1. Objetivo

Verificar la consistencia metodológica, la ejecución correcta de
las simulaciones y la interpretación de los resultados del experimento
E3, que compara la implementación escalar de GEMM con una implementación
vectorizada mediante ARM SVE.

## 2. Configuraciones revisadas

Se revisaron diez simulaciones utilizando un núcleo ArmO3CPU,
cachés clásicas L1 y L2 y dos tamaños de matriz.

| Implementación | N | Longitud vectorial |
|---|---:|---:|
| Escalar | 64 | No aplica |
| Escalar | 128 | No aplica |
| SVE | 64 | 128 bits |
| SVE | 128 | 128 bits |
| SVE | 64 | 256 bits |
| SVE | 128 | 256 bits |
| SVE | 64 | 512 bits |
| SVE | 128 | 512 bits |
| SVE | 64 | 1024 bits |
| SVE | 128 | 1024 bits |

Las diez simulaciones presentan `roi_ok=1`.

## 3. Verificación de los programas

Se revisaron los archivos:

- `src/gemm_scalar.c`
- `src/gemm_sve.c`

Ambas implementaciones:

- Calculan la multiplicación matricial C = A × B.
- Utilizan precisión simple (`float`).
- Inicializan las matrices con los mismos valores.
- Mantienen el orden de bucles i-k-j.
- Delimitan la región de interés alrededor del cálculo GEMM.
- Verifican el resultado contra una implementación escalar de referencia.

La implementación SVE utiliza intrínsecos vectoriales y predicación
para procesar múltiples elementos por iteración.

## 4. Verificación numérica

Se inspeccionaron los registros `sim.log` de las diez configuraciones.

Todas las ejecuciones finalizaron con la indicación `OK`.

Los checksums fueron consistentes:

| Tamaño | Checksum |
|---|---:|
| N = 64 | 5.0 |
| N = 128 | -14.0 |

Además del checksum, los programas verifican los elementos de la
matriz resultante contra una referencia escalar, con tolerancia
absoluta de 1e-3.

No se identificaron discrepancias numéricas en los casos evaluados.

## 5. Revisión de las métricas

Se revisaron:

- `scripts/run_e3.sh`
- `scripts/e3_speedup.py`
- `results/e3/e3.csv`
- La sección E3 de `Informe/informe.tex`

El speedup se calcula como:

    S = ciclos_escalar / ciclos_SVE

Para N = 128 y VL = 1024 bits:

    S = 18887201 / 435278 = 43.3911

El resultado coincide con el CSV y con la tabla del informe.

La reducción de instrucciones y los valores de IPC también son
consistentes con los resultados reportados.

## 6. Observaciones técnicas

### Observación 1. Interpretación de la eficiencia vectorial

La métrica `vec_efficiency` se calcula como el speedup dividido
entre el número de carriles de 32 bits.

Algunos valores superan la unidad. Esto no debe interpretarse como
una eficiencia física superior al 100 %, sino como una aceleración
relativa respecto a una referencia simplificada basada en carriles.

Se recomienda aclarar esta interpretación en el informe.

### Observación 2. Cuello de botella de memoria

El informe relaciona la reducción del escalamiento con el aumento
de las exigencias sobre el subsistema de memoria.

La explicación es plausible, pero los resultados presentados no
permiten demostrar por sí solos que el ancho de banda de memoria
sea el cuello de botella dominante.

Se recomienda presentar esta explicación como una hipótesis
consistente con los resultados.

### Observación 3. Comparación con el modelo de costo de E6

El experimento E3 utiliza un núcleo ArmO3CPU con sus parámetros
predeterminados, mientras que parte de la discusión de costos
considera configuraciones con ancho superescalar de 2.

Esta diferencia debe tenerse presente al extrapolar resultados
de E3 hacia E6.

El informe ya reconoce esta limitación.

## 7. Dictamen

La revisión cruzada no identificó errores críticos en la
configuración de las simulaciones, la implementación de los
programas, la verificación numérica ni los cálculos de speedup.

Los resultados de E3 son técnicamente consistentes para las
configuraciones evaluadas.

**Resultado de la revisión: ACEPTADO CON OBSERVACIONES MENORES.**

Las observaciones corresponden principalmente a la interpretación
de las métricas y a la redacción de las conclusiones. No se
considera necesario repetir las simulaciones a partir de los
hallazgos de esta revisión.

## 8. Evidencias consultadas

- `scripts/run_e3.sh`
- `scripts/e3_speedup.py`
- `src/gemm_scalar.c`
- `src/gemm_sve.c`
- `results/e3/e3.csv`
- `results/e3/*/cmd.txt`
- `results/e3/*/run.meta`
- `results/e3/*/sim.log`
- `Informe/informe.tex`, sección E3

