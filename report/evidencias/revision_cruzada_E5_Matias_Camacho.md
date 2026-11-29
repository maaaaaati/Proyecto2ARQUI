# Revisión cruzada del experimento E5

**Proyecto:** Proyecto 2 — Arquitectura de Computadores
**Revisor:** Matías Camacho Abarca — Integrante 3
**Experimento revisado:** E5 — Coherencia de memoria (líder: Wilbert Román, Integrante 4)
**Fecha:** 29 de noviembre de 2026

## 1. Qué se revisó

| Elemento | Archivo |
|---|---|
| Microbenchmark | `src/false_sharing.c` |
| Script de corrida | `scripts/run_e5.sh` |
| Datos crudos | `results/e5/arm_{mesi,moesi}/*/stats.txt`, `sim.log`, `cmd.txt` |
| CSV | `results/e5/e5.csv` |
| Informe | `Informe/informe.tex`, sección E5 y Conclusiones |

Configuración: Ruby (`--ruby`) con `TimingSimpleCPU`, protocolos `MESI_Two_Level` y `MOESI_CMP_directory`, y 2, 4 y 8 núcleos. Las cargas son `false_sharing` con 10 000 iteraciones por hilo, en modo `nopad` y `pad` a 64 B, y `gemm_omp` con N = 64. En total son 18 corridas.

## 2. Verificaciones

| Verificación | Resultado |
|---|---|
| Las 18 corridas tienen ROI (`roi_ok = 1`) | ✅ |
| Las 18 `sim.log` terminan con `OK` (total = hilos × iteraciones) | ✅ |
| `false_sharing.c`: relleno correcto (`aligned(64)` + 56 B, memoria con `posix_memalign` a 64 B) | ✅ |
| `false_sharing.c`: ROI después de crear los hilos y entre las dos barreras; la verificación queda fuera | ✅ |
| Hilos = núcleos simulados (el hilo principal trabaja como tid 0) | ✅ |
| Los valores de la Tabla de E5 coinciden con los `stats.txt` | ✅ |
| Aceleración por relleno con 8 núcleos: 9,70× en MESI y 7,73× en MOESI | ✅ recalculado |
| MOESI vs. MESI en `nopad`: −19,4 a −19,8 % de ciclos y −71 % de fallos de L1D/L2 | ✅ recalculado |
| `gemm_omp`: escalamiento de 1,99× (4 núcleos) y 3,97× (8 núcleos) respecto a 2; diferencia MESI/MOESI < 0,16 % | ✅ recalculado |

## 3. Observaciones

### 3.1 Faltan métricas que pide el enunciado (corregible sin simular)

El enunciado pide para E5 *"invalidaciones, mensajes, latencia de fallo"*. La sección reporta ciclos y fallos de L1D/L2, pero ninguna de esas tres métricas.

Esos datos ya estaban en los `stats.txt`. Se agregaron a `parse_stats.py` para corridas con Ruby (`ruby_invalidations`, `ruby_msgs` y `ruby_miss_latency`) y ahora están en `e5.csv`. Valores para `false_sharing nopad` con 8 núcleos:

| Métrica | MESI | MOESI | Diferencia |
|---|---:|---:|---:|
| Invalidaciones de L1 (`Inv` + `Fwd_GETX`) | 80 060 | 57 221 | −29 % |
| Mensajes en la red de coherencia | 962 462 | 312 265 | −68 % |
| Latencia media de un fallo (ciclos) | 161 | 432 | +169 % |
| Fallos de L1D | 80 136 | 22 981 | −71 % |
| Ciclos de la ROI | 1 782 866 | 1 431 291 | −20 % |

Con relleno (`pad`), las invalidaciones caen a 62 (MESI) y 88 (MOESI), y los mensajes a unos 2 700–3 900.

**Sugerencia:** agregar al informe una frase o una columna con estas tres métricas. Responden directamente a la pregunta del enunciado.

### 3.2 La explicación de por qué gana MOESI está incompleta

El informe atribuye la ventaja de MOESI al estado **O** (*Owned*), que evita escribir a memoria una línea sucia. Los datos muestran algo más:

- MOESI tiene **3,5 veces menos fallos**, pero cada fallo es **2,7 veces más lento** (432 vs. 161 ciclos). La ganancia neta (−20 % de ciclos) es la combinación de ambos efectos.
- En MOESI, los eventos `Use_Timeout` del controlador L1 (22 924 con 8 núcleos) son casi exactamente iguales a los fallos de L1D (22 981). En la implementación de gem5 de `MOESI_CMP_directory`, el L1 que recibe una línea la retiene durante un tiempo mínimo antes de atender las peticiones reenviadas de otros núcleos. Así, cada núcleo hace varios incrementos por cada vez que obtiene la línea: menos fallos, pero más espera para quien la pide.
- Los contadores solo se leen y escriben juntos (`val++`), así que no hay lecturas de una línea sucia por parte de terceros, que es lo que el estado O optimiza.

**Sugerencia:** matizar la frase. Por ejemplo: *"La ventaja de MOESI en esta implementación se debe en buena parte al mecanismo de retención (`Use_Timeout`) del controlador L1 de `MOESI_CMP_directory`: cada núcleo agrupa varias escrituras por cada adquisición de la línea, lo que reduce los fallos un 71 % aunque cada fallo tarde más."* Conviene confirmarlo en el código del protocolo (`src/mem/ruby/protocol/MOESI_CMP_directory-L1cache.sm` en gem5) antes de afirmarlo.

### 3.3 La recomendación final dice "MESI" sin una corrida con MESI

Las Conclusiones recomiendan *"2 núcleos O3 de ancho 4 con SVE de 1024 bits y protocolo MESI"*. Esa configuración solo se corrió con la jerarquía clásica (`c2_w4_vl1024_classic`), no con Ruby MESI.

El argumento sí se sostiene con los datos de E6: para 8 núcleos · ancho 2 · VL 128, el tiempo es 0,27511 ms (clásica), 0,27515 ms (MESI) y 0,27531 ms (MOESI), es decir, diferencias < 0,08 %.

**Sugerencia:** decirlo de forma explícita. Por ejemplo: *"La configuración se midió con la jerarquía clásica. Como en E5 y en E6 el protocolo cambia el tiempo de GEMM en menos de 0,16 %, se recomienda MESI por ser el protocolo más simple."*

### 3.4 Reproducibilidad (ya corregido)

- `run_e5.sh` generaba solo el CSV. Ahora llama a `scripts/e5_plots.py`, que regenera los tres gráficos de `results/e5/`.
- `e5.csv` tenía vacías las columnas `l1d_misses` y `l2_misses`, porque el parser solo conocía las caches clásicas. Los valores del informe se habían tomado directamente de las estadísticas de Ruby y son correctos. El CSV se regeneró con el parser corregido, sin cambiar ningún valor existente.

### 3.5 Menores

- E5 usa `TimingSimpleCPU` y el resto de experimentos usa O3. Es razonable porque Ruby con O3 es mucho más lento, pero conviene mencionarlo en una línea de la metodología.
- La carpeta `report/aprendizaje_continuo/Wilbert_Román/` lleva tilde. Funciona, pero puede dar problemas en algunas terminales.

## 4. Conclusión de la revisión

Las simulaciones de E5 son correctas y completas: 18 corridas, ROI bien delimitada, resultados validados y números del informe verificados. La conclusión principal se sostiene: el falso compartido cuesta hasta 9,7× en ciclos y el relleno a 64 B lo elimina, mientras que en GEMM bien particionado el protocolo es irrelevante.

Para cerrar quedan tres ajustes de redacción: agregar las métricas de 3.1, matizar la explicación de 3.2 y precisar la frase de 3.3. Ninguno requiere simulaciones nuevas.

## 5. Guion para la explicación oral (5 min)

1. **Qué mide E5 (1 min):** dos protocolos, tres cargas y 2–8 núcleos con Ruby. `false_sharing` fuerza que todos escriban la misma línea de 64 B; `pad` le da a cada contador su propia línea.
2. **Costo del falso compartido (1,5 min):** sin relleno, los ciclos crecen linealmente con los núcleos (0,46M → 1,78M en MESI) porque la línea viaja de núcleo en núcleo. Con relleno se mantienen en ~0,18M. Hasta 9,7× de diferencia.
3. **MESI vs. MOESI (1,5 min):** MOESI tiene 71 % menos fallos y 68 % menos mensajes, pero cada fallo tarda 2,7 veces más. El resultado neto es un 20 % menos de ciclos. La causa principal parece ser la retención de la línea (`Use_Timeout`).
4. **GEMM (1 min):** cada hilo escribe filas distintas, así que no hay falso compartido. El protocolo cambia menos del 0,16 % y el escalamiento es casi lineal. Por eso, en E6 el protocolo no decide la arquitectura.
