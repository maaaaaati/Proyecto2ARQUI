# AC4 · Reflexión crítica individual

**Estudiante:** Victoria Slyn Cerdas López (Integrante 2)
**Fecha:** 28 noviembre 2026

## 1. Diagnóstico inicial vs. final

| Competencia (de AC1) | Inicial | Final | Evidencia del cambio |
|---|---:|---:|---|
| Linux y terminal | 2 | 3 | Diagnostiqué yo misma la falta de disco (`df`, `du`) y de librerías (`ldd`); usé `sed`, heredocs y `chmod`. |
| Git y GitHub | 3 | 3 | Ramas por tarea, PR y unión de `main` en mi rama (`567a341`). |
| C con punteros y memoria | 2 | 2 | Escribí los benchmarks, pero el detalle de alineación de `malloc` lo entendí al analizar E3. |
| **Compilación cruzada y GCC** | 1 | 3 | Binarios AArch64 estáticos; sé por qué uso `-fno-tree-vectorize` y `-march=armv8-a+sve` (`0eaf769`, `806a49f`). |
| Make | 2 | 3 | Makefile propio con dos variantes y `make test` (`72cf090`). |
| gem5 | 2 | 3 | 22 simulaciones propias; verifiqué la versión y las librerías del binario. No lo compilé (falta de disco). |
| **Interpretar `stats.txt`** (B3) | 2 | 3 | Control E1 vs. E3 con < 0,003 % de diferencia; separé el speedup en instrucciones × IPC (`572ddd7`, `598c58a`). |
| Superescalar / fuera de orden | 2 | 3 | Expliqué por qué con SVE el ancho ayuda hasta 4 y luego se satura (`cc68388`). |
| **SVE e intrínsecos** (B1) | 1 | 3 | `gemm_sve.c` agnóstico a la VL, validado de 128 a 1024 bits; leo y explico su desensamblado (`806a49f`). |
| **Jerarquía de caché y localidad** (B2) | 1 | 2 | Expliqué la inversión de E6 con N = 256 con fallos de L1D medidos (3 % → 30 %) (`e7ca3ef`). |
| Python para análisis | 2 | 2 | Usé scripts, pero los escribió el grupo o la IA; no practiqué por mi cuenta. |
| Escritura técnica IEEE | 3 | 3 | Secciones E3 y E6 del informe (`598c58a`, `448c5ee`). |

Las tres brechas prioritarias se cerraron: B1 (SVE) llegó a 3, B2 (caché) alcanzó la meta de 2 y B3 (`stats.txt`) llegó a 3. La brecha que no cambió fue Python, porque no la prioricé y dejé que otros escribieran el análisis.

## 2. Juicio sobre cada estrategia

- **Experimentación propia: eficaz.** Fue la que más me enseñó. Forzar un error en la verificación, comparar mi corrida escalar con la de E1 y probar el ancho con SVE me dieron resultados que no esperaba y que tuve que explicar.
- **Documentación oficial: parcialmente eficaz.** Me sirvió para arrancar, pero varios comandos del enunciado ya no aplicaban a gem5 26 (los protocolos ahora se eligen con Kconfig). Aprendí a verificar todo contra la versión instalada.
- **Lectura de fuentes técnicas: eficaz, pero lenta.** El artículo de SVE me dio el porqué de los predicados, y SME me ayudó a entender que mi bucle está limitado por memoria. Tarda más en traducirse a práctica.
- **Trabajo con pares: eficaz, mal planificado.** Pedirle a Matías solo el `gem5.opt` me desbloqueó en minutos, pero lo hice dos semanas tarde: entre mis dos primeras sesiones no pude simular.
- **IA generativa verificada: eficaz con control.** Aceleró mucho el código y la redacción. La verificación fue necesaria: en la semana 1 la hipótesis era que el speedup crecería menos que la VL, y eso se cumplió, pero no anticipaba que superaría al número de carriles por el bajo IPC escalar. Solo lo supe midiendo.

## 3. Mejoras transferibles

1. **Desbloquear la infraestructura el primer día:** revisar disco, memoria y quién tiene qué herramienta antes de aprender la tecnología en sí. Mi mayor pérdida de tiempo no fue técnica sino de dependencia.
2. **Sesiones cortas y frecuentes en lugar de maratones:** con metas medibles por sesión, como en el AC1, pero cada semana.
3. **Escribir la hipótesis antes de medir** y compararla con el resultado: es la forma más rápida que encontré de detectar lo que no entiendo.
4. **Cerrar yo misma las brechas que delego:** la próxima vez escribiría al menos un script de análisis en Python por mi cuenta.
