# Superescalares {#nota-sup}

<!-- Fuente: Material_Curso/Temario/15_Superescalares/Notas_Superescalares_2025.pdf -->

<!-- Nota SUP, p. 1 -->

![](img/SUP_Superescalares/nsup-p001-fig-01.png){width=100%}

![](img/SUP_Superescalares/nsup-p001-fig-02.png){width=91%}

<!-- Nota SUP, p. 2 -->

**CPU MIPS SIN Pipeline**

![](img/SUP_Superescalares/nsup-p002-fig-03.png){width=100%}

<!-- Nota SUP, p. 3 -->

**Pipeline MIPS**

![](img/SUP_Superescalares/nsup-p003-fig-04.png){width=100%}

<!-- Nota SUP, p. 4 -->

**Pipeline MIPS: Forwarding**

![](img/SUP_Superescalares/nsup-p004-fig-05.png){width=100%}

<!-- Nota SUP, p. 5 -->

**Diagramas de tiempos**

- La ejecución del pipeline se puede expresar con un diagrama de tiempo vs instrucciones.

![](img/SUP_Superescalares/nsup-p005-fig-06.png){width=100%}

<!-- Nota SUP, p. 6 -->

**Operaciones Multiciclo (1/11)**

- Una simplificación introducida en el pipeline MIPS de 5 etapas es que todas las operaciones tienen la misma duración en etapa de ejecución.

- En la práctica esto no ocurre, ya que por ejemplo, se diferencian:

        - Operaciones de ALU enteras

        - Multiplicaciones/Divisiones enteras

        - Operaciones de ALU PF

<!-- Nota SUP, p. 7 -->

**Operaciones Multiciclo (2/11)**

- Al agregar operaciones multiciclo, hay dos alternativas:

        - Alargar el ciclo de reloj para mantener el pipeline.

        - Separar las unidades funcionales como diferentes *paths* de ejecución, cada una con diferente cantidad de etapas de duración.

<!-- Nota SUP, p. 8 -->

**Operaciones Multiciclo (3/11)**

![](img/SUP_Superescalares/nsup-p008-fig-07.png){width=100%}

Imagen tomada del libro Computer Architecture, a Quantitative Approach. John L. Hennessy y David Patterson (2011)

<!-- Nota SUP, p. 9 -->

**Operaciones Multiciclo (4/11)**

- El pipeline presentado tiene las siguientes unidades funcionales:

        - ALU entera (1 ciclo)

        - Multiplicador FP/Entero (7 ciclos, en pipeline)

        - Sumador FP (4 ciclos, en pipeline)

        - Divisor (24 ciclos, sin pipeline)

<!-- Nota SUP, p. 10 -->

**Operaciones Multiciclo (5/11)**

![](img/SUP_Superescalares/nsup-p010-fig-08.png){width=100%}

Imagen tomada del libro Computer Architecture, a Quantitative Approach. John L. Hennessy y David Patterson (2011)

<!-- Nota SUP, p. 11 -->

**Operaciones Multiciclo (6/11)**

**Nuevos Posibles Hazards**

![](img/SUP_Superescalares/nsup-p011-fig-09.png){width=100%}

<!-- Nota SUP, p. 12 -->

**Operaciones Multiciclo (7/11)**

- Dado que múltiples instrucciones pueden llegar a la etapa MEM a la misma vez, se debe decidir si a partir de ahí se multiplicarán las conexiones (permitiendo la finalización de múltiples instrucciones a la misma vez), o si se obligará a finalizar una instrucción por vez, obteniendo un *hazard estructural* en el caso de que varias instrucciones completen la ejecución a la vez.

<!-- Nota SUP, p. 13 -->

**Operaciones Multiciclo (8/11)**

![](img/SUP_Superescalares/nsup-p013-fig-10.png){width=100%}

puedan ocurrir hazards estructurales

<!-- Nota SUP, p. 14 -->

**Operaciones Multiciclo (9/11)**

![](img/SUP_Superescalares/nsup-p014-fig-11.png){width=100%}

![](img/SUP_Superescalares/nsup-p014-fig-12.png){width=100%}

<!-- Nota SUP, p. 15 -->

**Operaciones Multiciclo (10/11)**

![](img/SUP_Superescalares/nsup-p015-fig-13.png){width=100%}

estructural en etapa MEM.

<!-- Nota SUP, p. 16 -->

**Operaciones Multiciclo (11/11)**

![](img/SUP_Superescalares/nsup-p016-fig-14.png){width=100%}

- Notar que hay múltiples instrucciones en etapas MEM/WB en el mismo ciclo!

<!-- Nota SUP, p. 17 -->

**Instrucciones Complejas (1/2)**

![](img/SUP_Superescalares/nsup-p017-fig-15.png){width=100%}

<!-- Nota SUP, p. 18 -->

**Instrucciones Complejas (2/2)**

![](img/SUP_Superescalares/nsup-p018-fig-16.png){width=100%}

<!-- Nota SUP, p. 19 -->

**Hazards WAW (1/2)**

![](img/SUP_Superescalares/nsup-p019-fig-17.png){width=100%}

<!-- Nota SUP, p. 20 -->

**Hazards WAW (2/2)**

![](img/SUP_Superescalares/nsup-p020-fig-18.png){width=100%}

![](img/SUP_Superescalares/nsup-p020-fig-19.png){width=100%}

![](img/SUP_Superescalares/nsup-p020-fig-20.png){width=100%}

<!-- Nota SUP, p. 21 -->

**Interrupciones (1/3)**

![](img/SUP_Superescalares/nsup-p021-fig-21.png){width=100%}

- Ejemplo:

DIV.D F0, F2, F4

ADD.D F10,F10,F8

SUB.D F12,F12,F14

<!-- Nota SUP, p. 22 -->

**Interrupciones (2/3)**

![](img/SUP_Superescalares/nsup-p022-fig-22.png){width=100%}

<!-- Nota SUP, p. 23 -->

**Interrupciones (3/3)**

![](img/SUP_Superescalares/nsup-p023-fig-23.png){width=100%}

<!-- Nota SUP, p. 24 -->

**Commit Stage (1/3)**

![](img/SUP_Superescalares/nsup-p024-fig-24.png){width=100%}

<!-- Nota SUP, p. 25 -->

**Commit Stage (2/3)**

![](img/SUP_Superescalares/nsup-p025-fig-25.png){width=100%}

<!-- Nota SUP, p. 26 -->

**Commit Stage (3/3)**

![](img/SUP_Superescalares/nsup-p026-fig-26.png){width=100%}

<!-- Nota SUP, p. 27 -->

**Reorder Buffer (1/2)**

![](img/SUP_Superescalares/nsup-p027-fig-27.png){width=100%}

<!-- Nota SUP, p. 28 -->

**Reorder Buffer (2/2)**

![](img/SUP_Superescalares/nsup-p028-fig-28.png){width=100%}

<!-- Nota SUP, p. 29 -->

**Instruction Level Parallelism**

![](img/SUP_Superescalares/nsup-p029-fig-29.png){width=100%}

<!-- Nota SUP, p. 30 -->

**Machine Level Parallelism**

![](img/SUP_Superescalares/nsup-p030-fig-30.png){width=100%}

<!-- Nota SUP, p. 31 -->

**Técnicas de explotación de ILP**

![](img/SUP_Superescalares/nsup-p031-fig-31.png){width=100%}

<!-- Nota SUP, p. 32 -->

**Técnicas Estáticas**

**Reordenar instrucciones (1/2)**

- Supongamos el pipeline MIPS de 5 etapas sin forwarding y el código:

        - addi \$3, \$5, 4000

        - xor \$4, \$3, \$2

        - sub \$1, \$5, \$6

![](img/SUP_Superescalares/nsup-p032-fig-32.png){width=97%}

<!-- Nota SUP, p. 33 -->

**Técnicas Estáticas**

**Reordenar instrucciones (2/2)**

![](img/SUP_Superescalares/nsup-p033-fig-33.png){width=96%}

<!-- Nota SUP, p. 34 -->

![](img/SUP_Superescalares/nsup-p034-fig-34.png){width=85%}

procesador.

- Funcionan si se tiene conocimiento del hardware subyacente.

<!-- Nota SUP, p. 35 -->

**Organización Superescalar (1/2)**

![](img/SUP_Superescalares/nsup-p035-fig-35.png){width=100%}

<!-- Nota SUP, p. 36 -->

**Organización Superescalar (2/2)**

![](img/SUP_Superescalares/nsup-p036-fig-36.png){width=100%}

<!-- Nota SUP, p. 37 -->

**Recursos de Hardware (1/3)**

![](img/SUP_Superescalares/nsup-p037-fig-37.png){width=100%}

<!-- Nota SUP, p. 38 -->

**Recursos de Hardware (2/3)**

**Fetch Logic**

![](img/SUP_Superescalares/nsup-p038-fig-38.png){width=96%}

<!-- Nota SUP, p. 39 -->

**Recursos de Hardware (3/3)**

**Fetch Logic**

![](img/SUP_Superescalares/nsup-p039-fig-39.png){width=96%}

<!-- Nota SUP, p. 40 -->

**Diagramas de Pipeline**

**Superescalar**

![](img/SUP_Superescalares/nsup-p040-fig-40.png){width=96%}

![](img/SUP_Superescalares/nsup-p040-fig-41.png){width=100%}

<!-- Nota SUP, p. 41 -->

**Forwarding (1/2)**

- ¿Cómo se implementa el forwarding?

        - De la misma manera que en el pipeline de 5 etapas, pero la cantidad de conexiones crece con el número de etapas del pipeline y el ancho del superescalar.

        - En el pipeline MIPS de 5 etapas, basta con un multiplexor de 4 entradas.

        - ¿Para el Intel Pentium 4, con más de 40 etapas y varios pipelines?

<!-- Nota SUP, p. 42 -->

**Forwarding (2/2)**

- ¿Solución?

1. No implementar todas las conexiones de forwarding. Incluir solo conexiones más probables.

2. Agregar etapa dedicada y estructuras de datos especiales.

3. Cambiar a lógica distribuida:

        - Tomasulo (más adelante)

<!-- Nota SUP, p. 43 -->

**Issue Stage**

- A medida que el hardware de control aumenta, no es extraño dedicar una etapa completa para la generación de las señales. Típicamente se denomina *‘Issue Stage’*

- En esta etapa se realiza generalmente la actualización de las estructuras de datos para control del pipeline.

<!-- Nota SUP, p. 44 -->

**Superescalares Out of Order (1/2)**

![](img/SUP_Superescalares/nsup-p044-fig-42.png){width=100%}

<!-- Nota SUP, p. 45 -->

**Superescalares Out of Order (2/2)**

![](img/SUP_Superescalares/nsup-p045-fig-43.png){width=100%}

<!-- Nota SUP, p. 46 -->

**Out of Order Issue (1/2)**

![](img/SUP_Superescalares/nsup-p046-fig-44.png){width=100%}

<!-- Nota SUP, p. 47 -->

**Out of Order Issue (2/2)**

![](img/SUP_Superescalares/nsup-p047-fig-45.png){width=96%}

<!-- Nota SUP, p. 48 -->

**Instruction Window (1/2)**

- ¿Cuándo una instrucción está lista para ser ejecutada?

        - Todos los registros necesarios están disponibles (no están siendo utilizados por otra instrucción).

        - La emisión de la instrucción no provoca hazards estructurales.

<!-- Nota SUP, p. 49 -->

**Instruction Window (2/2)**

![](img/SUP_Superescalares/nsup-p049-fig-46.png){width=96%}

![](img/SUP_Superescalares/nsup-p049-fig-47.png){width=100%}

<!-- Nota SUP, p. 50 -->

**Hazards WAR (1/2)**

![](img/SUP_Superescalares/nsup-p050-fig-48.png){width=100%}

El valor de R3 resulta incorrecto pues se utiliza un valor de R4 calculado posteriormente en el código!

<!-- Nota SUP, p. 51 -->

**Hazards WAR (2/2)**

![](img/SUP_Superescalares/nsup-p051-fig-49.png){width=100%}

<!-- Nota SUP, p. 52 -->

**Register Renaming (1/5)**

![](img/SUP_Superescalares/nsup-p052-fig-50.png){width=100%}

<!-- Nota SUP, p. 53 -->

**Register Renaming (2/5)**

![](img/SUP_Superescalares/nsup-p053-fig-51.png){width=100%}

<!-- Nota SUP, p. 54 -->

**Register Renaming (3/5)**

![](img/SUP_Superescalares/nsup-p054-fig-52.png){width=100%}

<!-- Nota SUP, p. 55 -->

**Register Renaming (4/5)**

**Estructuras de hardware**

![](img/SUP_Superescalares/nsup-p055-fig-53.png){width=100%}

mantiene una arreglo de bits para indicar cuáles registros físicos están libres para realizar el renombrado.

<!-- Nota SUP, p. 56 -->

**Register Renaming (5/5)**

**Algoritmo de Renombrado**

![](img/SUP_Superescalares/nsup-p056-fig-54.png){width=100%}

<!-- Nota SUP, p. 57 -->

**Ejecución Especulativa (1/5)**

![](img/SUP_Superescalares/nsup-p057-fig-55.png){width=100%}

<!-- Nota SUP, p. 58 -->

**Ejecución Especulativa (2/5)**

![](img/SUP_Superescalares/nsup-p058-fig-56.png){width=100%}

<!-- Nota SUP, p. 59 -->

**Ejecución Especulativa (3/5)**

![](img/SUP_Superescalares/nsup-p059-fig-57.png){width=100%}

<!-- Nota SUP, p. 60 -->

**Ejecución Especulativa (4/5)**

![](img/SUP_Superescalares/nsup-p060-fig-58.png){width=100%}

![](img/SUP_Superescalares/nsup-p060-fig-59.png){width=100%}

<!-- Nota SUP, p. 61 -->

**Ejecución Especulativa (5/5)**

![](img/SUP_Superescalares/nsup-p061-fig-60.png){width=100%}

<!-- Nota SUP, p. 62 -->

**Fin**

¿Preguntas?

