

**Estudiante:** Wilbert Román Rodríguez 
**Fecha:** 10 noviembre 2026

## Tecnología 1 · Arm AMBA CHI (Coherent Hub Interface)

- **Qué es:** arquitectura de interconexión coherente de Arm diseñada para sistemas multinúcleo modernos y SoCs de alto rendimiento. Reemplaza buses tradicionales por redes en malla (*mesh*) basadas en paquetes con soporte nativo para coherencia por directorio y protocolo MOESI/MESI avanzado.
- **Por qué importa:** a partir de decenas de núcleos, la coherencia por *snooping* sobre un bus compartido colapsa por tráfico de difusión. AMBA CHI permite escalar sistemas ARMv8/ARMv9 (como Neoverse) con múltiples núcleos, aceleradores e incluso *chiplets* manteniendo coherencia de caché eficiente.
- **Cómo contribuye a mi aprendizaje:** al trabajar con Ruby en gem5 (`MESI_Two_Level` y `MOESI_CMP_directory`), vi directamente cómo el tráfico de invalidaciones y *write-backs* puede serializar la ejecución bajo falso compartido. Investigar AMBA CHI me permitió conectar el protocolo basado en directorio que simulé en E5 con la forma en que los procesadores Arm reales implementan la coherencia y la transferencia caché-a-caché (estado *Owned*) en silicio comercial.
- **Fuentes:**
  - Arm Ltd. *AMBA 5 CHI Architecture Specification*. Arm Developer Documentation. https://developer.arm.com/documentation/ihi0050/latest/
  - Nagarajan, V., Sorin, D. J., Hill, M. D. y Wood, D. A. (2020). *A Primer on Memory Consistency and Cache Coherence* (2.ª ed.). Morgan & Claypool / Springer. https://doi.org/10.2200/S00962ED2V01Y201910CAC049

## Tecnología 2 · CXL (Compute Express Link) y coherencia heterogénea

- **Qué es:** estándar abierto de interconexión de alta velocidad sobre la capa física de PCIe que mantiene coherencia de caché entre la CPU anfitriona y dispositivos externos (aceleradores de IA, GPUs y expansores de memoria) mediante los subprotocolos `CXL.io`, `CXL.cache` y `CXL.mem`.
- **Por qué importa:** en cargas de IA y multiplicación de matrices a gran escala, la memoria local se queda corta (como se evidencia en el análisis de sensibilidad de E6 cuando las matrices desbordan la L2). CXL permite compartir y agrupar memoria (*memory pooling*) con coherencia gestionada por hardware, reduciendo copias redundantes entre CPU y aceleradores.
- **Cómo contribuye a mi aprendizaje:** me ayudó a dimensionar que el problema de coherencia estudiado en E5 no termina dentro de un solo chip. Entender que hoy la coherencia se extiende a aceleradores y memoria externa refuerza por qué elegir el protocolo más simple que cumpla la carga (MESI en lugar de MOESI cuando no hay escrituras compartidas) ahorra complejidad y tráfico en toda la jerarquía.
- **Fuentes:**
  - Compute Express Link Consortium. *Compute Express Link (CXL) Specification*. https://www.computeexpresslink.org/
  - Sharma, D. D. (2022). *Compute Express Link (CXL): Enabling Heterogeneous Data-Centric Computing With Heterogeneous Memory Hierarchy*. IEEE Micro, 43(2), 99–109. https://doi.org/10.1109/MM.2022.3228561

## Recurso de aprendizaje

| Recurso | Para qué lo usé | Evidencia |
|---|---|---|
| Nagarajan, V. et al. (2020). *A Primer on Memory Consistency and Cache Coherence*. | Comprender las transiciones de estados en MESI y cómo el estado *Owned* (O) en MOESI evita volcados inmediatos a memoria principal. | Sección VII (E5) del informe |
| Documentación oficial de gem5 Ruby (`MESI_Two_Level` y `MOESI_CMP_directory`). https://www.gem5.org/documentation/general_docs/ruby/ | Configurar `--ruby`, distinguir los binarios compilados por protocolo y ubicar los contadores de fallos de caché en `stats.txt`. | `scripts/run_e5.sh`, `results/e5/e5.csv` |
| Asistentes de IA generativa (Gemini y Claude), declarados según las reglas del grupo | Apoyo para diagnosticar el *deadlock* en `false_sharing.c`, estructurar `run_e5.sh`, generar gráficos y depurar LaTeX; cada resultado fue verificado en QEMU y gem5. | Declaración en `AC3_bitacora.md` |S