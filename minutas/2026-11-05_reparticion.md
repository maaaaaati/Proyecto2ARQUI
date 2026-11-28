# Minuta · Semana 1 · 2026-11-05 · Repartición del trabajo

> Minuta reconstruida después de la reunión, a partir del documento de repartición y del historial del repositorio. Los campos marcados con **[COMPLETAR]** los debe confirmar el grupo.

**Convoca (★):** Integrante 3 (Matías Camacho) · **Duración:** [COMPLETAR] · **Medio:** [COMPLETAR]

**Asistentes:** [COMPLETAR: confirmar que asistieron los 4]

## 1. Temas tratados

- Lectura del enunciado y de la pregunta del proyecto (presupuesto de 32 unidades de costo).
- Repartición de roles según el documento *Repartición equitativa del trabajo entre 4 integrantes*:

| Rol | Nombre | Lidera | Bloque del video |
|---|---|---|---|
| Integrante 1 | Marvin Zelaya | E2 · Superescalar | Problema, metodología y modelo de costo |
| Integrante 2 | Victoria Cerdas | E3 · Vectorial SVE | Propuesta E6 |
| Integrante 3 | Matías Camacho | E4 · Multiprocesador | Aprendizaje continuo |
| Integrante 4 | Wilbert Román | E5 · Coherencia | Conclusiones |

[COMPLETAR: verificar los nombres de I1, I2 e I4. Se dedujeron de los commits y de la bitácora de Marvin.]

## 2. Acuerdos

1. Rol de integración rotativo: semana 1 → I3, semana 2 → I4, semana 3 → I1, semana 4 → I2.
2. Nadie hace commit directo a `main`: cada experimento va en su rama y lo aprueba el revisor cruzado.
3. Revisiones cruzadas: I1 → E3, I2 → E4, I3 → E5, I4 → E2.
4. Todo resultado obtenido con ayuda de IA generativa se verifica con una simulación propia y se declara en la bitácora.
5. Dos reuniones por semana; quien sea ★ las convoca y deja la minuta en `minutas/`.

## 3. Tareas de la semana 1

| Tarea | Responsable | Resultado (verificado en git) |
|---|---|---|
| Repositorio, tablero, scripts y parser · E1 TimingSimple | I3 | ✅ 21/11 (`aa6ac2e`, `5776be1`, `2cfba8d`) |
| Docker + gem5 (MESI y MOESI), toolchain, hola mundo · E1 O3 | I1 | ✅ (`44cd67f`) |
| `gemm_scalar.c`, `gemm_sve.c`, validación · E1 Minor | I2 | ✅ 10/11 (`0eaf769`, `806a49f`, `72cf090`) |
| `false_sharing.c` · CSV y gráfico de E1 | I4 | CSV y gráfico ✅ · `false_sharing.c` ⏳ |
| Plan AC1 y ficha AC2 | todos | [COMPLETAR] |
