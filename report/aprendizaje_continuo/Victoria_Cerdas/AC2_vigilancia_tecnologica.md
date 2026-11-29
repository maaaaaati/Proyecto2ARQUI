# AC2 · Ficha de vigilancia tecnológica

**Estudiante:** Victoria Slyn Cerdas López (Integrante 2)
**Fecha:** 10 noviembre 2026

## Tecnología 1 · Arm SME / SME2 (Scalable Matrix Extension)

- **Qué es:** extensión de Arm construida sobre SVE y SVE2. Agrega una matriz de registros (ZA) dividida en *tiles* e instrucciones de producto externo (p. ej. FMOPA) que multiplican dos vectores y acumulan el resultado en un tile. Es agnóstica a la longitud vectorial y usa predicados, igual que SVE.
- **Por qué importa:** ataca directamente la multiplicación de matrices, el mismo núcleo de este proyecto. Ya existe en silicio comercial: en el Apple M4 un solo núcleo alcanzó unos 2 000 GFLOPS en FP32 con productos externos (Remke y Breuer, 2024).
- **Cómo contribuye a mi aprendizaje:** al principio no entendía qué tenía de distinto multiplicar matrices con SME en lugar de con vectores. Lo que me ayudó fue compararlo con mi propio código: en `gemm_sve.c`, por cada multiplicación-suma vectorial hago dos cargas y un almacenamiento, así que el procesador pasa más tiempo moviendo datos que calculando. Con SME cada dato cargado se reutiliza muchas veces y el resultado se queda en los registros. Ahora tengo una explicación para el informe de por qué el speedup de SVE no crece igual que la VL, y una idea de qué cambiaría en E6 si el presupuesto lo permitiera.
- **Fuentes:**
  - Xiu, Z. (2024). *Part 1: Arm Scalable Matrix Extension (SME) Introduction*. Arm Community Blog. https://developer.arm.com/community/arm-community-blogs/b/architectures-and-processors-blog/posts/arm-scalable-matrix-extension-introduction
  - Remke, S. y Breuer, A. (2024). *Hello SME! Generating Fast Matrix Multiplication Kernels Using the Scalable Matrix Extension*. arXiv:2409.18779. https://arxiv.org/abs/2409.18779

## Tecnología 2 · Extensión vectorial de RISC-V (RVV 1.0)

- **Qué es:** extensión vectorial del ISA abierto RISC-V, ratificada por RISC-V International en 2021. También es agnóstica a la longitud vectorial: el mismo programa corre sin cambios en procesadores con registros vectoriales de distinto tamaño.
- **Por qué importa:** es la alternativa abierta y sin licencias a SVE, y se está adoptando en procesadores para el borde y para IA, que es justo el escenario del proyecto.
- **Cómo contribuye a mi aprendizaje:** en `gemm_sve.c` uso `svcntw()` para saber cuántos floats caben en un vector y `svwhilelt` para apagar los carriles que sobran al final de la fila. RVV resuelve lo mismo con una sola instrucción, `vsetvli`, que en cada vuelta fija cuántos elementos procesar. Para un bucle sencillo como el de GEMM, RVV me parece más fácil de leer porque no hay que manejar predicados; los predicados de SVE, en cambio, son más flexibles para bucles con condiciones. Entender que ambas siguen la misma idea me ayudó a justificar por qué puedo barrer VL de 128 a 1024 bits en gem5 con un solo binario.
- **Fuentes:**
  - RISC-V International. *RISC-V "V" Vector Extension, v1.0*. https://github.com/riscv/riscv-v-spec
  - RISC-V Community News (2022). *RISC-V Vector Processing is Taking Off*. https://riscv.org/?p=63077

## Recurso de aprendizaje

| Recurso | Para qué lo usé | Evidencia |
|---|---|---|
| Stephens, N. et al. (2017). *The ARM Scalable Vector Extension*. IEEE Micro, 37(2), 26–39. https://doi.org/10.1109/MM.2017.35 | Lo leí en la semana 1 mientras escribía `gemm_sve.c`. La sección sobre predicados y el modelo agnóstico a la longitud vectorial fue la más útil: ahí entendí para qué sirve `svwhilelt` y por qué el mismo código funciona con cualquier VL. | `806a49f` (`gemm_sve.c`) |
| Arm C Language Extensions (ACLE), referencia de intrínsecos SVE. https://github.com/ARM-software/acle | Consultar los intrínsecos `sv*` (`svld1`, `svmla`, `svwhilelt`, `svst1`). | `806a49f` |
| Asistente de IA generativa (Claude), declarado según las reglas del grupo | Apoyo para escribir y explicar código y para buscar fuentes; cada resultado se verificó compilando y ejecutando en QEMU y gem5. | Declaración en `AC3_bitacora.md` |
