# AC2 · Ficha de vigilancia tecnológica

**Estudiante:** Matías Camacho Abarca (Integrante 3)
**Fecha:** 28 noviembre 2026

> El enunciado pide 2 o más tecnologías emergentes y 1 o más recursos de aprendizaje, con fuentes citadas. Las propuestas de abajo se relacionan con E4 y E6. Antes de entregar, revisa cada fuente y escribe con tus palabras el aporte a tu aprendizaje.

## Tecnología 1 · Arm SME (Scalable Matrix Extension)

- **Qué es:** extensión de Armv9 que agrega un registro bidimensional (ZA) y operaciones de producto externo para multiplicar matrices directamente. Complementa a SVE/SVE2.
- **Por qué importa:** GEMM es justamente el núcleo que SME acelera. En E3 y E6, el VL largo de SVE dio la mejor relación rendimiento/costo; SME es el paso siguiente de esa tendencia en procesadores para IA en el borde.
- **Cómo contribuye a mi aprendizaje:** entender por qué un kernel vectorial 1D se queda corto frente a uno de producto externo, y qué limita a mi `gemm_omp_sve`.
- **Fuente:** Arm Developer, documentación de *Scalable Matrix Extension* (developer.arm.com). [COMPLETAR: URL exacta y fecha de consulta]

## Tecnología 2 · Extensión vectorial de RISC-V (RVV 1.0)

- **Qué es:** extensión vectorial abierta de RISC-V, agnóstica a la longitud del vector (como SVE), ratificada en su versión 1.0.
- **Por qué importa:** es la alternativa abierta a SVE para aceleradores de borde, y gem5 también simula RISC-V. Permitiría repetir E3/E6 sobre otra ISA.
- **Cómo contribuye a mi aprendizaje:** herramienta open-source para entender en ensamblador instrucciones vectoriales
- **Fuente:** RISC-V International, *RISC-V "V" Vector Extension*, especificación 1.0 (github.com/riscv/riscv-v-spec). [COMPLETAR: fecha de consulta]

## Tecnología 3 (opcional) · Biblioteca estándar de gem5 (`gem5.components`)

- **Qué es:** la forma moderna de configurar simulaciones en gem5 con componentes (placas, procesadores, jerarquías de caché), en lugar de los scripts `configs/deprecated/example/se.py` que usamos.
- **Por qué importa:** gem5 v26 ya marca `se.py` como *deprecated*. Los proyectos nuevos deberían usar la biblioteca estándar.
- **Cómo contribuye a mi aprendizaje:** herramienta necesaria para poder simular el funcionamiento de procesadores sin tener que fabricar el chip
- **Fuente:** gem5.org, documentación de *gem5 standard library*. [COMPLETAR: URL y fecha]

## Recurso de aprendizaje

| Recurso | Para qué lo usé | Evidencia |
|---|---|---|
| *Learning gem5* (gem5.org) | Simulaciones | Resultados en el informe |
| Asistente de IA generativa (Claude), declarado según las reglas del grupo | Apoyo para escribir scripts y depurar; cada resultado se verificó con simulación propia | Commits con `Co-Authored-By: Claude` (`5776be1`, `38539da`, `2cfba8d`, `4eab8a4`, `46715d7`) |
