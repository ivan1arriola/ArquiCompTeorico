# Capítulo SUP · Superescalares {#cap-sup}

::: pendiente
**Base convertida automáticamente (segunda extracción); cotejo visual pendiente.** No equivale a una transcripción certificada ni a un capítulo enriquecido.
:::

## Fuente 1: Notas_Superescalares_2025

Origen: Material_Curso/Temario/15_Superescalares/Notas_Superescalares_2025.pdf (blob 382b1bfa2d7e5ac2dbbc38646bb8a09f81d04903).

### Página PDF 1 {#nota-sup-n01-p001}

![Diapositiva original, página PDF 1](verificaciones/paginas/SUP-n01-p001-pagina.jpg)

![Recurso de la Nota, página PDF 1; pie pendiente de cotejo](diagramas/SUP-n01-p001-visual-02.png)

![Recurso de la Nota, página PDF 1; pie pendiente de cotejo](ilustraciones/SUP-n01-p001-visual-01.png)

Arquitectura de computadoras

Superescalares

Facultad de Ingeniería - Universidad de la República

Curso 2025

### Página PDF 2 {#nota-sup-n01-p002}

![Diapositiva original, página PDF 2](verificaciones/paginas/SUP-n01-p002-pagina.jpg)

![Recurso de la Nota, página PDF 2; pie pendiente de cotejo](diagramas/SUP-n01-p002-visual-03.png)

![Recurso de la Nota, página PDF 2; pie pendiente de cotejo](ilustraciones/SUP-n01-p002-visual-01.png)

CPU MIPS SIN Pipeline

![Recurso de la Nota, página PDF 2; pie pendiente de cotejo](ilustraciones/SUP-n01-p002-visual-02.png)

### Página PDF 3 {#nota-sup-n01-p003}

![Diapositiva original, página PDF 3](verificaciones/paginas/SUP-n01-p003-pagina.jpg)

![Recurso de la Nota, página PDF 3; pie pendiente de cotejo](diagramas/SUP-n01-p003-visual-03.png)

![Recurso de la Nota, página PDF 3; pie pendiente de cotejo](ilustraciones/SUP-n01-p003-visual-01.png)

Pipeline MIPS

![Recurso de la Nota, página PDF 3; pie pendiente de cotejo](ilustraciones/SUP-n01-p003-visual-02.png)

### Página PDF 4 {#nota-sup-n01-p004}

![Diapositiva original, página PDF 4](verificaciones/paginas/SUP-n01-p004-pagina.jpg)

![Recurso de la Nota, página PDF 4; pie pendiente de cotejo](diagramas/SUP-n01-p004-visual-03.png)

![Recurso de la Nota, página PDF 4; pie pendiente de cotejo](ilustraciones/SUP-n01-p004-visual-01.png)

Pipeline MIPS: Forwarding

![Recurso de la Nota, página PDF 4; pie pendiente de cotejo](ilustraciones/SUP-n01-p004-visual-02.png)

### Página PDF 5 {#nota-sup-n01-p005}

![Diapositiva original, página PDF 5](verificaciones/paginas/SUP-n01-p005-pagina.jpg)

![Recurso de la Nota, página PDF 5; pie pendiente de cotejo](diagramas/SUP-n01-p005-visual-03.png)

![Recurso de la Nota, página PDF 5; pie pendiente de cotejo](ilustraciones/SUP-n01-p005-visual-01.png)

Diagramas de tiempos

●La ejecución del pipeline se puede 
expresar con un diagrama de tiempo 
vs instrucciones.

![Recurso de la Nota, página PDF 5; pie pendiente de cotejo](ilustraciones/SUP-n01-p005-visual-02.png)

### Página PDF 6 {#nota-sup-n01-p006}

![Diapositiva original, página PDF 6](verificaciones/paginas/SUP-n01-p006-pagina.jpg)

![Recurso de la Nota, página PDF 6; pie pendiente de cotejo](diagramas/SUP-n01-p006-visual-02.png)

![Recurso de la Nota, página PDF 6; pie pendiente de cotejo](ilustraciones/SUP-n01-p006-visual-01.png)

Operaciones Multiciclo (1/11)

●Una simplificación introducida en el 
pipeline MIPS de 5 etapas es que todas 
las operaciones tienen la misma duración 
en etapa de ejecución.

●En la práctica esto no ocurre, ya que por 
ejemplo, se diferencian:

○Operaciones de ALU enteras

○Multiplicaciones/Divisiones enteras

○Operaciones de ALU PF

### Página PDF 7 {#nota-sup-n01-p007}

![Diapositiva original, página PDF 7](verificaciones/paginas/SUP-n01-p007-pagina.jpg)

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](diagramas/SUP-n01-p007-visual-02.png)

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](ilustraciones/SUP-n01-p007-visual-01.png)

Operaciones Multiciclo (2/11)

●Al agregar operaciones multiciclo, hay dos 
alternativas:

○Alargar el ciclo de reloj para mantener 
el pipeline.

○Separar las unidades funcionales como 
diferentes paths de ejecución, cada una 
con diferente cantidad de etapas de 
duración.

### Página PDF 8 {#nota-sup-n01-p008}

![Diapositiva original, página PDF 8](verificaciones/paginas/SUP-n01-p008-pagina.jpg)

![Recurso de la Nota, página PDF 8; pie pendiente de cotejo](diagramas/SUP-n01-p008-visual-03.png)

![Recurso de la Nota, página PDF 8; pie pendiente de cotejo](ilustraciones/SUP-n01-p008-visual-01.png)

Operaciones Multiciclo (3/11)

![Recurso de la Nota, página PDF 8; pie pendiente de cotejo](ilustraciones/SUP-n01-p008-visual-02.png)

Imagen tomada del libro Computer Architecture, a Quantitative Approach. John L. Hennessy y David Patterson (2011)

### Página PDF 9 {#nota-sup-n01-p009}

![Diapositiva original, página PDF 9](verificaciones/paginas/SUP-n01-p009-pagina.jpg)

![Recurso de la Nota, página PDF 9; pie pendiente de cotejo](diagramas/SUP-n01-p009-visual-02.png)

![Recurso de la Nota, página PDF 9; pie pendiente de cotejo](ilustraciones/SUP-n01-p009-visual-01.png)

Operaciones Multiciclo (4/11)

●El pipeline presentado tiene las siguientes 
unidades funcionales:

○ALU entera (1 ciclo)

○Multiplicador FP/Entero (7 ciclos, en 
pipeline)

○Sumador FP (4 ciclos, en pipeline)

○Divisor (24 ciclos, sin pipeline)

### Página PDF 10 {#nota-sup-n01-p010}

![Diapositiva original, página PDF 10](verificaciones/paginas/SUP-n01-p010-pagina.jpg)

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](diagramas/SUP-n01-p010-visual-03.png)

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](ilustraciones/SUP-n01-p010-visual-01.png)

Operaciones Multiciclo (5/11)

●¿Cómo se ve la ejecución ahora?

![Recurso de la Nota, página PDF 10; pie pendiente de cotejo](ilustraciones/SUP-n01-p010-visual-02.png)

●Como las unidades funcionales tienen 
diferentes latencias, las instrucciones 
pueden finalizar en diferente orden al que 
aparecen en el programa (finalización 
fuera de orden)

Imagen tomada del libro Computer Architecture, a Quantitative Approach. John L. Hennessy y David Patterson (2011)

### Página PDF 11 {#nota-sup-n01-p011}

![Diapositiva original, página PDF 11](verificaciones/paginas/SUP-n01-p011-pagina.jpg)

![Recurso de la Nota, página PDF 11; pie pendiente de cotejo](diagramas/SUP-n01-p011-visual-02.png)

![Recurso de la Nota, página PDF 11; pie pendiente de cotejo](ilustraciones/SUP-n01-p011-visual-01.png)

Operaciones Multiciclo (6/11)
Nuevos Posibles Hazards

●Como los largos de las instrucciones son 
diferentes, es posible que múltiples 
instrucciones lleguen a la etapa MEM a la 
misma vez.

●Es posible tener hazards WAW dado que 
las instrucciones no terminan su ejecución 
en orden.

●Dado que el divisor no está en pipeline, 
pueden ocurrir hazards estructurales 
(múltiples divisiones deben esperar)

### Página PDF 12 {#nota-sup-n01-p012}

![Diapositiva original, página PDF 12](verificaciones/paginas/SUP-n01-p012-pagina.jpg)

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](diagramas/SUP-n01-p012-visual-02.png)

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](ilustraciones/SUP-n01-p012-visual-01.png)

Operaciones Multiciclo (7/11)

●Dado que múltiples instrucciones pueden 
llegar a la etapa MEM a la misma vez, se 
debe decidir si a partir de ahí se 
multiplicarán las conexiones (permitiendo 
la finalización de múltiples instrucciones a 
la misma vez), o si se obligará a finalizar 
una instrucción por vez, obteniendo un 
hazard estructural en el caso de que 
varias instrucciones completen la 
ejecución a la vez.

### Página PDF 13 {#nota-sup-n01-p013}

![Diapositiva original, página PDF 13](verificaciones/paginas/SUP-n01-p013-pagina.jpg)

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](diagramas/SUP-n01-p013-visual-03.png)

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](ilustraciones/SUP-n01-p013-visual-01.png)

Operaciones Multiciclo (8/11)

●Sin múltiples caminos:

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](ilustraciones/SUP-n01-p013-visual-02.png)

●Se debe verificar en etapa ID que no 
puedan ocurrir hazards estructurales

### Página PDF 14 {#nota-sup-n01-p014}

![Diapositiva original, página PDF 14](verificaciones/paginas/SUP-n01-p014-pagina.jpg)

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](diagramas/SUP-n01-p014-visual-03.png)

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](ilustraciones/SUP-n01-p014-visual-01.png)

Operaciones Multiciclo (9/11)

●Ejemplo:

ADD.D F2,F0,F8

XOR
R1, R2, R3

OR
R4, R5, R6

ADD
R7, R8, R9

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](ilustraciones/SUP-n01-p014-visual-02.png)

Hazard Estructural

### Página PDF 15 {#nota-sup-n01-p015}

![Diapositiva original, página PDF 15](verificaciones/paginas/SUP-n01-p015-pagina.jpg)

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](diagramas/SUP-n01-p015-visual-03.png)

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](ilustraciones/SUP-n01-p015-visual-01.png)

Operaciones Multiciclo (10/11)

●Con múltiples caminos:

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](ilustraciones/SUP-n01-p015-visual-02.png)

●Requiere múltiples puertos de escritura en 
banco de registros pero evita hazards 
estructural en etapa MEM.

### Página PDF 16 {#nota-sup-n01-p016}

![Diapositiva original, página PDF 16](verificaciones/paginas/SUP-n01-p016-pagina.jpg)

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](diagramas/SUP-n01-p016-visual-03.png)

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](ilustraciones/SUP-n01-p016-visual-01.png)

Operaciones Multiciclo (11/11)

●Ejemplo:

ADD.D 
F2, F0, F8

XOR
R1, R2, R3

OR
R4, R5, R6

ADD
R7, R8, R9

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](ilustraciones/SUP-n01-p016-visual-02.png)

●Notar que hay múltiples instrucciones en etapas 
MEM/WB en el mismo ciclo!

### Página PDF 17 {#nota-sup-n01-p017}

![Diapositiva original, página PDF 17](verificaciones/paginas/SUP-n01-p017-pagina.jpg)

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](diagramas/SUP-n01-p017-visual-02.png)

![Recurso de la Nota, página PDF 17; pie pendiente de cotejo](ilustraciones/SUP-n01-p017-visual-01.png)

Instrucciones Complejas (1/2)

●El caso extremo de la situación anterior 
se da con instrucciones realmente 
complejas de la arquitectura, como copia 
de strings o movimientos 
memoria-memoria.

●Adaptar el modelo de pipeline a estas 
instrucciones exige incluir unidades 
funcionales de decenas (o cientos!) de 
ciclos.

### Página PDF 18 {#nota-sup-n01-p018}

![Diapositiva original, página PDF 18](verificaciones/paginas/SUP-n01-p018-pagina.jpg)

![Recurso de la Nota, página PDF 18; pie pendiente de cotejo](diagramas/SUP-n01-p018-visual-02.png)

![Recurso de la Nota, página PDF 18; pie pendiente de cotejo](ilustraciones/SUP-n01-p018-visual-01.png)

Instrucciones Complejas (2/2)

●Unidades funcionales largas impactan por 
varios lados:

○Mayor cantidad de conexiones de register 
forwarding.

○Mayor densidad de instrucciones finalizadas 
fuera de orden

●Para evitarlo, una estrategia implementada en 
CPUs de la arquitectura IA-32 es poner en el 
pipeline las microinstrucciones generadas por 
la UC en lugar de las propias instrucciones.

### Página PDF 19 {#nota-sup-n01-p019}

![Diapositiva original, página PDF 19](verificaciones/paginas/SUP-n01-p019-pagina.jpg)

![Recurso de la Nota, página PDF 19; pie pendiente de cotejo](diagramas/SUP-n01-p019-visual-03.png)

![Recurso de la Nota, página PDF 19; pie pendiente de cotejo](ilustraciones/SUP-n01-p019-visual-01.png)

Hazards WAW (1/2)

●La finalización fuera de orden introduce la 
posibilidad de que ocurran hazards WAW.

●Ejemplo:
MUL.D 
F2,F0,F8
ADD.D
F2,F4,F6

![Recurso de la Nota, página PDF 19; pie pendiente de cotejo](ilustraciones/SUP-n01-p019-visual-02.png)

●Hazard WAW!

### Página PDF 20 {#nota-sup-n01-p020}

![Diapositiva original, página PDF 20](verificaciones/paginas/SUP-n01-p020-pagina.jpg)

![Recurso de la Nota, página PDF 20; pie pendiente de cotejo](diagramas/SUP-n01-p020-visual-03.png)

![Recurso de la Nota, página PDF 20; pie pendiente de cotejo](ilustraciones/SUP-n01-p020-visual-01.png)

Hazards WAW (2/2)

●Para evitar el hazard, la dependencia 
puede detectarse en decodificación y 
detener el pipeline.

![Recurso de la Nota, página PDF 20; pie pendiente de cotejo](ilustraciones/SUP-n01-p020-visual-02.png)

●Otra solución es implementar register 
renaming (presentado más adelante)

### Página PDF 21 {#nota-sup-n01-p021}

![Diapositiva original, página PDF 21](verificaciones/paginas/SUP-n01-p021-pagina.jpg)

![Recurso de la Nota, página PDF 21; pie pendiente de cotejo](diagramas/SUP-n01-p021-visual-02.png)

![Recurso de la Nota, página PDF 21; pie pendiente de cotejo](ilustraciones/SUP-n01-p021-visual-01.png)

Interrupciones (1/3)

●El manejo de las interrupciones se vuelve 
más complejo en los pipelines con 
finalización fuera de orden.

●Ejemplo:

DIV.D
F0, F2, F4

ADD.D
F10,F10,F8

SUB.D
F12,F12,F14

### Página PDF 22 {#nota-sup-n01-p022}

![Diapositiva original, página PDF 22](verificaciones/paginas/SUP-n01-p022-pagina.jpg)

![Recurso de la Nota, página PDF 22; pie pendiente de cotejo](diagramas/SUP-n01-p022-visual-03.png)

![Recurso de la Nota, página PDF 22; pie pendiente de cotejo](ilustraciones/SUP-n01-p022-visual-01.png)

Interrupciones (2/3)

●El manejo de las interrupciones se vuelve 
más complejo en los pipelines con 
finalización fuera de orden.

![Recurso de la Nota, página PDF 22; pie pendiente de cotejo](ilustraciones/SUP-n01-p022-visual-02.png)

●Si ocurre una interrupción 
en este momento, no se 
puede atender hasta no 
terminar la división!

### Página PDF 23 {#nota-sup-n01-p023}

![Diapositiva original, página PDF 23](verificaciones/paginas/SUP-n01-p023-pagina.jpg)

![Recurso de la Nota, página PDF 23; pie pendiente de cotejo](diagramas/SUP-n01-p023-visual-02.png)

![Recurso de la Nota, página PDF 23; pie pendiente de cotejo](ilustraciones/SUP-n01-p023-visual-01.png)

Interrupciones (3/3)

●¿Soluciones?

○Mantener un buffer con las 
operaciones finalizadas, impactando 
sus resultados una vez que todas las 
instrucciones que se despacharon 
antes finalizaron, obligando a las 
instrucciones a finalizar en orden.

### Página PDF 24 {#nota-sup-n01-p024}

![Diapositiva original, página PDF 24](verificaciones/paginas/SUP-n01-p024-pagina.jpg)

![Recurso de la Nota, página PDF 24; pie pendiente de cotejo](diagramas/SUP-n01-p024-visual-02.png)

![Recurso de la Nota, página PDF 24; pie pendiente de cotejo](ilustraciones/SUP-n01-p024-visual-01.png)

Commit Stage (1/3)

●Para poder atender interrupciones sin 
importar en qué etapa se produzcan, se 
debe agregar una etapa adicional, 
denominada commit. Al llegar a dicha 
etapa una instrucción se considerará 
finalizada.

### Página PDF 25 {#nota-sup-n01-p025}

![Diapositiva original, página PDF 25](verificaciones/paginas/SUP-n01-p025-pagina.jpg)

![Recurso de la Nota, página PDF 25; pie pendiente de cotejo](diagramas/SUP-n01-p025-visual-02.png)

![Recurso de la Nota, página PDF 25; pie pendiente de cotejo](ilustraciones/SUP-n01-p025-visual-01.png)

Commit Stage (2/3)

●Se agrega un nuevo banco de registros, el 
cual será actualizado en la etapa commit, 
y que tendrá únicamente el propósito de 
servir para restaurar el estado en caso de 
una interrupción.

●De este modo, se diferencian el banco de 
registros físico (el usado hasta el 
momento), del banco de registros de la 
arquitectura (el de la etapa commit).

### Página PDF 26 {#nota-sup-n01-p026}

![Diapositiva original, página PDF 26](verificaciones/paginas/SUP-n01-p026-pagina.jpg)

![Recurso de la Nota, página PDF 26; pie pendiente de cotejo](diagramas/SUP-n01-p026-visual-03.png)

![Recurso de la Nota, página PDF 26; pie pendiente de cotejo](ilustraciones/SUP-n01-p026-visual-01.png)

Commit Stage (3/3)

![Recurso de la Nota, página PDF 26; pie pendiente de cotejo](ilustraciones/SUP-n01-p026-visual-02.png)

●El pipeline presentado tiene ejecución 
fuera de orden y commit en orden.

### Página PDF 27 {#nota-sup-n01-p027}

![Diapositiva original, página PDF 27](verificaciones/paginas/SUP-n01-p027-pagina.jpg)

![Recurso de la Nota, página PDF 27; pie pendiente de cotejo](diagramas/SUP-n01-p027-visual-02.png)

![Recurso de la Nota, página PDF 27; pie pendiente de cotejo](ilustraciones/SUP-n01-p027-visual-01.png)

Reorder Buffer (1/2)

●Para asegurar el acceso en orden a la 
etapa commit, se puede utilizar una 
estructura de datos llamada Reorder 
Buffer (ROB - Buffer de Reorden).

●El ROB es el encargado de almacenar 
instrucciones que finalicen fuera de 
orden, permitiendo que finalicen solo 
cuando no existan instrucciones 
anteriores pendientes (según el orden 
lógico del programa).

### Página PDF 28 {#nota-sup-n01-p028}

![Diapositiva original, página PDF 28](verificaciones/paginas/SUP-n01-p028-pagina.jpg)

![Recurso de la Nota, página PDF 28; pie pendiente de cotejo](diagramas/SUP-n01-p028-visual-02.png)

![Recurso de la Nota, página PDF 28; pie pendiente de cotejo](ilustraciones/SUP-n01-p028-visual-01.png)

Reorder Buffer (2/2)

●Un ROB es esencialmente una cola circular:

○Al emitir una instrucción, se agrega al 
ROB con estado pendiente (queue)

○Al llegar a la etapa Write Back, se 
marca como finalizada.

○Al final del ciclo, si la última 
instrucción del ROB está finalizada, se 
realiza el commit y se quita de la 
estructura (dequeue).

### Página PDF 29 {#nota-sup-n01-p029}

![Diapositiva original, página PDF 29](verificaciones/paginas/SUP-n01-p029-pagina.jpg)

![Recurso de la Nota, página PDF 29; pie pendiente de cotejo](diagramas/SUP-n01-p029-visual-02.png)

![Recurso de la Nota, página PDF 29; pie pendiente de cotejo](ilustraciones/SUP-n01-p029-visual-01.png)

Instruction Level Parallelism

●Propiedad de un programa. Indica qué tanto se 
puede paralelizar.

a = b + c;

d = e + f;

Estas dos instrucciones pueden ejecutarse en paralelo 
pues no hay dependencias de datos entre sí.

a = b + c;

d = a + f;

Estas dos instrucciones no pueden ser ejecutadas 
completamente en paralelo pues la segunda instrucción 
precisa el primer resultado para poder iniciar!

### Página PDF 30 {#nota-sup-n01-p030}

![Diapositiva original, página PDF 30](verificaciones/paginas/SUP-n01-p030-pagina.jpg)

![Recurso de la Nota, página PDF 30; pie pendiente de cotejo](diagramas/SUP-n01-p030-visual-02.png)

![Recurso de la Nota, página PDF 30; pie pendiente de cotejo](ilustraciones/SUP-n01-p030-visual-01.png)

Machine Level Parallelism

●Propiedad de un CPU. Indica qué tanto 
código puede ejecutar de forma paralela.
●Cuando un programa con ILP se ejecuta 
en un CPU con MLP, se acelera la 
ejecución. 
●Hasta el momento se han estudiado 
procesadores que como máximo pueden 
ejecutar UNA instrucción por ciclo (IPC = 
1)
●Los superescalares son procesadores que 
pueden lograr IPC > 1.

### Página PDF 31 {#nota-sup-n01-p031}

![Diapositiva original, página PDF 31](verificaciones/paginas/SUP-n01-p031-pagina.jpg)

![Recurso de la Nota, página PDF 31; pie pendiente de cotejo](diagramas/SUP-n01-p031-visual-02.png)

![Recurso de la Nota, página PDF 31; pie pendiente de cotejo](ilustraciones/SUP-n01-p031-visual-01.png)

Técnicas de explotación de ILP

●Técnicas del Compilador (Estáticas)

○El compilador detecta el ILP en tiempo 
de compilación y reordena o modifica 
el código, de forma que se aproveche 
mejor el paralelismo a nivel de 
máquina (ej: salto retardado).

●Técnicas de Hardware (Dinámicas)

○El propio hardware detecta el ILP en 
tiempo de ejecución y lo aprovecha 
(ej: forwarding).

### Página PDF 32 {#nota-sup-n01-p032}

![Diapositiva original, página PDF 32](verificaciones/paginas/SUP-n01-p032-pagina.jpg)

![Recurso de la Nota, página PDF 32; pie pendiente de cotejo](diagramas/SUP-n01-p032-visual-03.png)

![Recurso de la Nota, página PDF 32; pie pendiente de cotejo](ilustraciones/SUP-n01-p032-visual-01.png)

Técnicas Estáticas 
Reordenar instrucciones (1/2)

●Supongamos el pipeline MIPS de 5 
etapas sin forwarding y el código:

○addi $3, $5, 4000

○xor $4, $3, $2

○sub $1, $5, $6

![Recurso de la Nota, página PDF 32; pie pendiente de cotejo](ilustraciones/SUP-n01-p032-visual-02.png)

### Página PDF 33 {#nota-sup-n01-p033}

![Diapositiva original, página PDF 33](verificaciones/paginas/SUP-n01-p033-pagina.jpg)

![Recurso de la Nota, página PDF 33; pie pendiente de cotejo](diagramas/SUP-n01-p033-visual-03.png)

![Recurso de la Nota, página PDF 33; pie pendiente de cotejo](ilustraciones/SUP-n01-p033-visual-01.png)

Técnicas Estáticas
Reordenar instrucciones (2/2)

●El compilador, previendo el stall, puede 
reordenar las instrucciones y reducir la 
penalización sin alterar el resultado del 
programa:

○addi $3, $5, 4000

○sub $1, $5, $6

○xor $4, $3, $2

![Recurso de la Nota, página PDF 33; pie pendiente de cotejo](ilustraciones/SUP-n01-p033-visual-02.png)

### Página PDF 34 {#nota-sup-n01-p034}

![Diapositiva original, página PDF 34](verificaciones/paginas/SUP-n01-p034-pagina.jpg)

![Recurso de la Nota, página PDF 34; pie pendiente de cotejo](diagramas/SUP-n01-p034-visual-02.png)

![Recurso de la Nota, página PDF 34; pie pendiente de cotejo](ilustraciones/SUP-n01-p034-visual-01.png)

Técnicas Estáticas: Conclusiones

●Permiten aumentar la performance sin 
tener que realizar mejoras en el 
procesador.

●Funcionan si se tiene conocimiento del 
hardware subyacente.

### Página PDF 35 {#nota-sup-n01-p035}

![Diapositiva original, página PDF 35](verificaciones/paginas/SUP-n01-p035-pagina.jpg)

![Recurso de la Nota, página PDF 35; pie pendiente de cotejo](diagramas/SUP-n01-p035-visual-02.png)

![Recurso de la Nota, página PDF 35; pie pendiente de cotejo](ilustraciones/SUP-n01-p035-visual-01.png)

Organización Superescalar (1/2)

●La implementación superescalar implica 
como mínimo la capacidad de ejecutar 
dos instrucciones por ciclo. Un procesador 
con dichas características se denomina 
two-wide superescalar (superescalar de 
ancho 2)

●Un superescalar con posibilidad de 
ejecutar N instrucciones por ciclo es 
denominado N-wide superescalar 
(superescalar de ancho N)

### Página PDF 36 {#nota-sup-n01-p036}

![Diapositiva original, página PDF 36](verificaciones/paginas/SUP-n01-p036-pagina.jpg)

![Recurso de la Nota, página PDF 36; pie pendiente de cotejo](diagramas/SUP-n01-p036-visual-03.png)

![Recurso de la Nota, página PDF 36; pie pendiente de cotejo](ilustraciones/SUP-n01-p036-visual-01.png)

Organización Superescalar (2/2)

●Ejemplo BÁSICO 2-wide superscalar:

![Recurso de la Nota, página PDF 36; pie pendiente de cotejo](ilustraciones/SUP-n01-p036-visual-02.png)

### Página PDF 37 {#nota-sup-n01-p037}

![Diapositiva original, página PDF 37](verificaciones/paginas/SUP-n01-p037-pagina.jpg)

![Recurso de la Nota, página PDF 37; pie pendiente de cotejo](diagramas/SUP-n01-p037-visual-02.png)

![Recurso de la Nota, página PDF 37; pie pendiente de cotejo](ilustraciones/SUP-n01-p037-visual-01.png)

Recursos de Hardware (1/3)

●¿Qué recursos se requieren como mínimo 
para implementar un 2-wide superscalar?

○Fetch de (al menos) 2 instrucciones a la 
vez.

○Cuatro puertos de lectura y dos de 
escritura en el banco de registros.

○Lógica de despacho (issue logic)

○Lógica de control duplicada

○Al menos dos unidades funcionales (alus, 
multiplicadores, divisores, etc)

### Página PDF 38 {#nota-sup-n01-p038}

![Diapositiva original, página PDF 38](verificaciones/paginas/SUP-n01-p038-pagina.jpg)

![Recurso de la Nota, página PDF 38; pie pendiente de cotejo](diagramas/SUP-n01-p038-visual-02.png)

![Recurso de la Nota, página PDF 38; pie pendiente de cotejo](ilustraciones/SUP-n01-p038-visual-01.png)

Recursos de Hardware (2/3)
Fetch Logic

●Fetch de múltiples instrucciones en un 
mismo ciclo:

○Bus más ancho entre CPU - Caché 
de Instrucciones L1

●Problemas:

○Qué pasa si se realiza fetch desde 
múltiples bloques de caché al mismo 
tiempo?

○Dependencias de control

### Página PDF 39 {#nota-sup-n01-p039}

![Diapositiva original, página PDF 39](verificaciones/paginas/SUP-n01-p039-pagina.jpg)

![Recurso de la Nota, página PDF 39; pie pendiente de cotejo](diagramas/SUP-n01-p039-visual-02.png)

![Recurso de la Nota, página PDF 39; pie pendiente de cotejo](ilustraciones/SUP-n01-p039-visual-01.png)

Recursos de Hardware (3/3)
Fetch Logic

●Típicamente, se realiza el fetch de 
tamaños fijos del caché de 
instrucciones, y luego la etapa fetch 
toma las instrucciones que 
precisa/puede.

○Ocasionalmente con algunas 
restricciones, como cargar de a 
bloques, o solo ciertos segmentos de 
bloques, alineados a medio bloque, 
etc.

### Página PDF 40 {#nota-sup-n01-p040}

![Diapositiva original, página PDF 40](verificaciones/paginas/SUP-n01-p040-pagina.jpg)

![Recurso de la Nota, página PDF 40; pie pendiente de cotejo](diagramas/SUP-n01-p040-visual-03.png)

![Recurso de la Nota, página PDF 40; pie pendiente de cotejo](ilustraciones/SUP-n01-p040-visual-01.png)

Diagramas de Pipeline 
Superescalar

●Se levanta la restricción de que ‘solo 
una instrucción puede estar en una 
etapa en el mismo ciclo’.

●Ejemplo ideal para el pipeline anterior:

![Recurso de la Nota, página PDF 40; pie pendiente de cotejo](ilustraciones/SUP-n01-p040-visual-02.png)

A partir del 
ciclo 5,

IPC = 2

### Página PDF 41 {#nota-sup-n01-p041}

![Diapositiva original, página PDF 41](verificaciones/paginas/SUP-n01-p041-pagina.jpg)

![Recurso de la Nota, página PDF 41; pie pendiente de cotejo](diagramas/SUP-n01-p041-visual-02.png)

![Recurso de la Nota, página PDF 41; pie pendiente de cotejo](ilustraciones/SUP-n01-p041-visual-01.png)

Forwarding (1/2)

●¿Cómo se implementa el forwarding?

○De la misma manera que en el pipeline 
de 5 etapas, pero la cantidad de 
conexiones crece con el número de 
etapas del pipeline y el ancho del 
superescalar.

○En el pipeline MIPS de 5 etapas, basta 
con un multiplexor de 4 entradas.

○¿Para el Intel Pentium 4, con más de 40 
etapas y varios pipelines?

### Página PDF 42 {#nota-sup-n01-p042}

![Diapositiva original, página PDF 42](verificaciones/paginas/SUP-n01-p042-pagina.jpg)

![Recurso de la Nota, página PDF 42; pie pendiente de cotejo](diagramas/SUP-n01-p042-visual-02.png)

![Recurso de la Nota, página PDF 42; pie pendiente de cotejo](ilustraciones/SUP-n01-p042-visual-01.png)

Forwarding (2/2)

●¿Solución?

1. No implementar todas las conexiones 
de forwarding. Incluir solo conexiones 
más probables.

2. Agregar etapa dedicada y estructuras 
de datos especiales.

3. Cambiar a lógica distribuida:

■Tomasulo (más adelante)

### Página PDF 43 {#nota-sup-n01-p043}

![Diapositiva original, página PDF 43](verificaciones/paginas/SUP-n01-p043-pagina.jpg)

![Recurso de la Nota, página PDF 43; pie pendiente de cotejo](diagramas/SUP-n01-p043-visual-02.png)

![Recurso de la Nota, página PDF 43; pie pendiente de cotejo](ilustraciones/SUP-n01-p043-visual-01.png)

Issue Stage

●A medida que el hardware de control 
aumenta, no es extraño dedicar una 
etapa completa para la generación de 
las señales. Típicamente se denomina 
‘Issue Stage’

●En esta etapa se realiza generalmente 
la actualización de las estructuras de 
datos para control del pipeline.

### Página PDF 44 {#nota-sup-n01-p044}

![Diapositiva original, página PDF 44](verificaciones/paginas/SUP-n01-p044-pagina.jpg)

![Recurso de la Nota, página PDF 44; pie pendiente de cotejo](diagramas/SUP-n01-p044-visual-02.png)

![Recurso de la Nota, página PDF 44; pie pendiente de cotejo](ilustraciones/SUP-n01-p044-visual-01.png)

Superescalares Out of Order (1/2)

●Más allá del hardware estudiado, 
generalmente se puede dividir la 
ejecución en cuatro etapas diferentes:

○Fetch: Incluye la lectura de instrucciones 
desde memoria y la decodificación de las 
mismas. Esta etapa se realiza en orden.

○Issue/Dispatch: Esta acción implica reservar 
una unidad funcional para la ejecución de la 
instrucción y enviar la misma para que 
comience a ejecutar. Puede ser realizada 
fuera de orden.

### Página PDF 45 {#nota-sup-n01-p045}

![Diapositiva original, página PDF 45](verificaciones/paginas/SUP-n01-p045-pagina.jpg)

![Recurso de la Nota, página PDF 45; pie pendiente de cotejo](diagramas/SUP-n01-p045-visual-02.png)

![Recurso de la Nota, página PDF 45; pie pendiente de cotejo](ilustraciones/SUP-n01-p045-visual-01.png)

Superescalares Out of Order (2/2)

○Execute: Implica la ejecución de la 
instrucción, y posiblemente el writeback en 
el banco de registros físico. Esta etapa 
puede realizarse fuera de orden.

○Commit: Esta etapa implica la realización de 
acciones definitivas en el hardware, como 
escrituras en memoria y la escritura de 
resultados en el banco de registros de la 
arquitectura. Esta etapa debe realizarse en 
orden.

### Página PDF 46 {#nota-sup-n01-p046}

![Diapositiva original, página PDF 46](verificaciones/paginas/SUP-n01-p046-pagina.jpg)

![Recurso de la Nota, página PDF 46; pie pendiente de cotejo](diagramas/SUP-n01-p046-visual-03.png)

![Recurso de la Nota, página PDF 46; pie pendiente de cotejo](ilustraciones/SUP-n01-p046-visual-01.png)

Out of Order Issue (1/2)

●Motivación:

mul R2, R3, R4

add R4, R2, R6

mul R5, R7, R8

![Recurso de la Nota, página PDF 46; pie pendiente de cotejo](ilustraciones/SUP-n01-p046-visual-02.png)

La tercer instrucción no depende de ninguna 
anterior. La razón por la que no comienza 
antes es que la emisión de instrucciones se 
realiza en orden!

### Página PDF 47 {#nota-sup-n01-p047}

![Diapositiva original, página PDF 47](verificaciones/paginas/SUP-n01-p047-pagina.jpg)

![Recurso de la Nota, página PDF 47; pie pendiente de cotejo](diagramas/SUP-n01-p047-visual-02.png)

![Recurso de la Nota, página PDF 47; pie pendiente de cotejo](ilustraciones/SUP-n01-p047-visual-01.png)

Out of Order Issue (2/2)

●Para lograr la emisión fuera de orden, se 
agrega una estructura de datos, llamada 
‘ventana de instrucciones’ (instruction 
queue, issue queue), donde entran las 
instrucciones decodificadas en orden, y 
son retiradas fuera de orden, a medida 
que las mismas pueden ser ejecutadas sin 
provocar hazards.

●Para la lectura de la instruction window 
agregaremos una nueva etapa 
denominada issue stage (I)

### Página PDF 48 {#nota-sup-n01-p048}

![Diapositiva original, página PDF 48](verificaciones/paginas/SUP-n01-p048-pagina.jpg)

![Recurso de la Nota, página PDF 48; pie pendiente de cotejo](diagramas/SUP-n01-p048-visual-02.png)

![Recurso de la Nota, página PDF 48; pie pendiente de cotejo](ilustraciones/SUP-n01-p048-visual-01.png)

Instruction Window (1/2)

●¿Cuándo una instrucción está lista para 
ser ejecutada?

○Todos los registros necesarios están 
disponibles (no están siendo utilizados 
por otra instrucción).

○La emisión de la instrucción no provoca 
hazards estructurales.

### Página PDF 49 {#nota-sup-n01-p049}

![Diapositiva original, página PDF 49](verificaciones/paginas/SUP-n01-p049-pagina.jpg)

![Recurso de la Nota, página PDF 49; pie pendiente de cotejo](diagramas/SUP-n01-p049-visual-03.png)

![Recurso de la Nota, página PDF 49; pie pendiente de cotejo](ilustraciones/SUP-n01-p049-visual-01.png)

Instruction Window (2/2)

●¿Cómo ejecuta ahora el código 
motivador?

mul R2, R3, R4

add R4, R2, R6

mul R5, R7, R8

![Recurso de la Nota, página PDF 49; pie pendiente de cotejo](ilustraciones/SUP-n01-p049-visual-02.png)

### Página PDF 50 {#nota-sup-n01-p050}

![Diapositiva original, página PDF 50](verificaciones/paginas/SUP-n01-p050-pagina.jpg)

![Recurso de la Nota, página PDF 50; pie pendiente de cotejo](diagramas/SUP-n01-p050-visual-03.png)

![Recurso de la Nota, página PDF 50; pie pendiente de cotejo](ilustraciones/SUP-n01-p050-visual-01.png)

Hazards WAR (1/2)

●La emisión fuera de orden abre (en este 
pipeline), la posibilidad de hazards Write 
after Read

mul R2, R3, R4

add R3, R4, R2

add R4, R6, R7

![Recurso de la Nota, página PDF 50; pie pendiente de cotejo](ilustraciones/SUP-n01-p050-visual-02.png)

El valor de R3 resulta incorrecto pues se utiliza un 
valor de R4 calculado posteriormente en el código!

### Página PDF 51 {#nota-sup-n01-p051}

![Diapositiva original, página PDF 51](verificaciones/paginas/SUP-n01-p051-pagina.jpg)

![Recurso de la Nota, página PDF 51; pie pendiente de cotejo](diagramas/SUP-n01-p051-visual-03.png)

![Recurso de la Nota, página PDF 51; pie pendiente de cotejo](ilustraciones/SUP-n01-p051-visual-01.png)

Hazards WAR (2/2)

●Soluciones?

○Esperar

![Recurso de la Nota, página PDF 51; pie pendiente de cotejo](ilustraciones/SUP-n01-p051-visual-02.png)

■Se debe agregar lógica de control

que permita determinar cuándo 
puede ejecutar la instrucción 
sorteando el hazard.

○Register Renaming

### Página PDF 52 {#nota-sup-n01-p052}

![Diapositiva original, página PDF 52](verificaciones/paginas/SUP-n01-p052-pagina.jpg)

![Recurso de la Nota, página PDF 52; pie pendiente de cotejo](diagramas/SUP-n01-p052-visual-03.png)

![Recurso de la Nota, página PDF 52; pie pendiente de cotejo](ilustraciones/SUP-n01-p052-visual-01.png)

Register Renaming (1/5)

●El problema con los hazards WAW y WAR 
surge por reutilizar registros.

●Si se utiliza un registro adicional, el 
problema se sortea:

mul R2, R3, R4

add R3, R4, R2

add R11, R6, R7

![Recurso de la Nota, página PDF 52; pie pendiente de cotejo](ilustraciones/SUP-n01-p052-visual-02.png)

### Página PDF 53 {#nota-sup-n01-p053}

![Diapositiva original, página PDF 53](verificaciones/paginas/SUP-n01-p053-pagina.jpg)

![Recurso de la Nota, página PDF 53; pie pendiente de cotejo](diagramas/SUP-n01-p053-visual-02.png)

![Recurso de la Nota, página PDF 53; pie pendiente de cotejo](ilustraciones/SUP-n01-p053-visual-01.png)

Register Renaming (2/5)

●El ejemplo anterior soluciona el problema, 
pero requiere trabajo del compilador.

●Alternativamente, la técnica de register 
renaming consiste en generar el mismo 
efecto pero dinámicamente, a través del 
hardware.

●Al entrar en la ventana de instrucciones, 
se mapea el registro destino a uno de los 
registros del banco de registros físico.

### Página PDF 54 {#nota-sup-n01-p054}

![Diapositiva original, página PDF 54](verificaciones/paginas/SUP-n01-p054-pagina.jpg)

![Recurso de la Nota, página PDF 54; pie pendiente de cotejo](diagramas/SUP-n01-p054-visual-02.png)

![Recurso de la Nota, página PDF 54; pie pendiente de cotejo](ilustraciones/SUP-n01-p054-visual-01.png)

Register Renaming (3/5)

●Dado que el renombrado se realiza en 
hardware, los registros del banco de 
registros físico no son visibles para el 
programador.

●Para lograr buena performance, el banco 
de registros físico debe ser más grande 
que el de la arquitectura.

### Página PDF 55 {#nota-sup-n01-p055}

![Diapositiva original, página PDF 55](verificaciones/paginas/SUP-n01-p055-pagina.jpg)

![Recurso de la Nota, página PDF 55; pie pendiente de cotejo](diagramas/SUP-n01-p055-visual-02.png)

![Recurso de la Nota, página PDF 55; pie pendiente de cotejo](ilustraciones/SUP-n01-p055-visual-01.png)

Register Renaming (4/5)
Estructuras de hardware

●Se debe mantener el mapeo de qué 
registro físico contiene el valor de cada 
registro de la arquitectura (Rename 
Table)

●Adicionalmente a la Rename Table, se 
mantiene una arreglo de bits para indicar 
cuáles registros físicos están libres para 
realizar el renombrado.

### Página PDF 56 {#nota-sup-n01-p056}

![Diapositiva original, página PDF 56](verificaciones/paginas/SUP-n01-p056-pagina.jpg)

![Recurso de la Nota, página PDF 56; pie pendiente de cotejo](diagramas/SUP-n01-p056-visual-02.png)

![Recurso de la Nota, página PDF 56; pie pendiente de cotejo](ilustraciones/SUP-n01-p056-visual-01.png)

Register Renaming (5/5)
Algoritmo de Renombrado

●Al ingresar una instrucción a la ventana de 
instrucciones, se realiza el renombrado del 
registro destino. Se elige un registro físico 
de la lista de registros físicos libres y se 
actualiza la tabla de renombrado.

●Adicionalmente, se utiliza la rename table 
para verificar cuáles registros físicos 
contienen los operandos origen de la 
instrucción.

### Página PDF 57 {#nota-sup-n01-p057}

![Diapositiva original, página PDF 57](verificaciones/paginas/SUP-n01-p057-pagina.jpg)

![Recurso de la Nota, página PDF 57; pie pendiente de cotejo](diagramas/SUP-n01-p057-visual-02.png)

![Recurso de la Nota, página PDF 57; pie pendiente de cotejo](ilustraciones/SUP-n01-p057-visual-01.png)

Ejecución Especulativa (1/5)

●La emisión fuera de orden plantea nuevos 
problemas para la ejecución de 
instrucciones.

mul R3, R5, R6
beqz R3, target  ; salta a destino si R3 = 0
addu R2, R4, R5
addu R3, R6, R8
addu R5, R8, R8
addu R8, R4, R2
destino:

subu R2, R4, R5

### Página PDF 58 {#nota-sup-n01-p058}

![Diapositiva original, página PDF 58](verificaciones/paginas/SUP-n01-p058-pagina.jpg)

![Recurso de la Nota, página PDF 58; pie pendiente de cotejo](diagramas/SUP-n01-p058-visual-03.png)

![Recurso de la Nota, página PDF 58; pie pendiente de cotejo](ilustraciones/SUP-n01-p058-visual-01.png)

Ejecución Especulativa (2/5)

![Recurso de la Nota, página PDF 58; pie pendiente de cotejo](ilustraciones/SUP-n01-p058-visual-02.png)

●Si no se toman precauciones, las 
instrucciones posteriores al salto que 
no debían ser ejecutadas podrían 
impactar sus resultados!

### Página PDF 59 {#nota-sup-n01-p059}

![Diapositiva original, página PDF 59](verificaciones/paginas/SUP-n01-p059-pagina.jpg)

![Recurso de la Nota, página PDF 59; pie pendiente de cotejo](diagramas/SUP-n01-p059-visual-02.png)

![Recurso de la Nota, página PDF 59; pie pendiente de cotejo](ilustraciones/SUP-n01-p059-visual-01.png)

Ejecución Especulativa (3/5)

●Cuando un salto condicional (branch) 
entra en la ventana de instrucciones, las 
siguientes instrucciones son marcadas 
como especulativas, pues hasta que el 
resultado del salto no es calculado, es 
posible que las mismas no deban ser 
ejecutadas.

●Al conocerse el resultado del salto, se 
eliminan las instrucciones 
incorrectamente cargadas y se pone en 0 
el bit especulativo de las correctas.

### Página PDF 60 {#nota-sup-n01-p060}

![Diapositiva original, página PDF 60](verificaciones/paginas/SUP-n01-p060-pagina.jpg)

![Recurso de la Nota, página PDF 60; pie pendiente de cotejo](diagramas/SUP-n01-p060-visual-03.png)

![Recurso de la Nota, página PDF 60; pie pendiente de cotejo](ilustraciones/SUP-n01-p060-visual-01.png)

Ejecución Especulativa (4/5)

●Otra de las funciones de la etapa de 
commit es evitar que instrucciones 
especulativas impacten sus resultados.

![Recurso de la Nota, página PDF 60; pie pendiente de cotejo](ilustraciones/SUP-n01-p060-visual-02.png)

### Página PDF 61 {#nota-sup-n01-p061}

![Diapositiva original, página PDF 61](verificaciones/paginas/SUP-n01-p061-pagina.jpg)

![Recurso de la Nota, página PDF 61; pie pendiente de cotejo](diagramas/SUP-n01-p061-visual-02.png)

![Recurso de la Nota, página PDF 61; pie pendiente de cotejo](ilustraciones/SUP-n01-p061-visual-01.png)

Ejecución Especulativa (5/5)

●Si bien una instrucción puede modificar el banco 
de registros físico en la etapa de write back 
siendo especulativa, no podrá impactar en el 
banco de registros de la arquitectura pues 
esperará en el reorder buffer hasta que se 
conozca si el salto se toma o no, pues este es 
anterior en el orden lógico del programa.

●Cuando la instrucción es desechada, los valores 
incorrectamente escritos en el banco de 
registros físico deben ser reemplazados desde 
el banco de registros de la arquitectura.

### Página PDF 62 {#nota-sup-n01-p062}

![Diapositiva original, página PDF 62](verificaciones/paginas/SUP-n01-p062-pagina.jpg)

![Recurso de la Nota, página PDF 62; pie pendiente de cotejo](diagramas/SUP-n01-p062-visual-02.png)

![Recurso de la Nota, página PDF 62; pie pendiente de cotejo](ilustraciones/SUP-n01-p062-visual-01.png)

Fin

¿Preguntas?
