# Capítulo SUP · Superescalares {#cap-sup}

::: pendiente
**Base convertida automáticamente; cotejo visual pendiente.** No equivale a una transcripción certificada ni a un capítulo enriquecido.
:::

## Fuente 1: Notas_Superescalares_2025

Origen: Material_Curso/Temario/15_Superescalares/Notas_Superescalares_2025.pdf (blob 382b1bfa2d7e5ac2dbbc38646bb8a09f81d04903).

### Página PDF 1

| Arquitectura de computadoras<br>Superescalares |  |  |
| --- | --- | --- |
|  | Arquitectura de computadoras<br>Superescalares |  |
|  |  |  |
| Facultad de Ingeniería - Universidad de la República<br>Curso 2025 |  |  |

[Datos CSV](tablas/SUP-n01-p001-tabla-01.csv)

### Página PDF 2

| CPU MIPS SIN Pipeline |  |  |
| --- | --- | --- |
|  | CPU MIPS SIN Pipeline |  |
|  |  |  |
|  |  |  |
|  |  |  |

[Datos CSV](tablas/SUP-n01-p002-tabla-01.csv)

### Página PDF 3

| Pipeline MIPS |  |  |
| --- | --- | --- |
|  | Pipeline MIPS |  |
|  |  |  |
|  |  |  |
|  |  |  |

[Datos CSV](tablas/SUP-n01-p003-tabla-01.csv)

### Página PDF 4

|  | Pipeline MIPS: Forwarding |  |  |
| --- | --- | --- | --- |
|  |  | Pipeline MIPS: Forwarding |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

[Datos CSV](tablas/SUP-n01-p004-tabla-01.csv)

### Página PDF 5

|  | Diagramas de tiempos |  |  |  |
| --- | --- | --- | --- | --- |
|  |  | Diagramas de tiempos |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  | ● La ejecución del pipeline se puede<br>expresar con un diagrama de tiempo<br>vs instrucciones. |  |  |  |
|  |  | ● La ejecución del pipeline se puede<br>expresar con un diagrama de tiempo<br>vs instrucciones. |  |  |
|  |  |  |  |  |
|  |  |  |  |  |

[Datos CSV](tablas/SUP-n01-p005-tabla-01.csv)

### Página PDF 6

| Operaciones Multiciclo (1/11) |  |  |
| --- | --- | --- |
|  | Operaciones Multiciclo (1/11) |  |
|  |  |  |
|  |  |  |
| ● Una simplificación introducida en el<br>pipeline MIPS de 5 etapas es que todas<br>las operaciones tienen la misma duración<br>en etapa de ejecución.<br>● En la práctica esto no ocurre, ya que por<br>ejemplo, se diferencian:<br>○ Operaciones de ALU enteras<br>○ Multiplicaciones/Divisiones enteras<br>○ Operaciones de ALU PF |  |  |

[Datos CSV](tablas/SUP-n01-p006-tabla-01.csv)

### Página PDF 7

| Operaciones Multiciclo (2/11) |  |  |
| --- | --- | --- |
|  | Operaciones Multiciclo (2/11) |  |
|  |  |  |
|  |  |  |
| ● Al agregar operaciones multiciclo, hay dos<br>alternativas:<br>○ Alargar el ciclo de reloj para mantener<br>el pipeline.<br>○ Separar las unidades funcionales como<br>diferentes paths de ejecución, cada una<br>con diferente cantidad de etapas de<br>duración. |  |  |

[Datos CSV](tablas/SUP-n01-p007-tabla-01.csv)

### Página PDF 8

| Operaciones Multiciclo (3/11) |  |  |
| --- | --- | --- |
|  | Operaciones Multiciclo (3/11) |  |
|  |  |  |
|  |  |  |
| Imagen tomada del libro Computer Architecture, a Quantitative Approach. John L. Hennessy y David Patterson (2011) |  |  |

[Datos CSV](tablas/SUP-n01-p008-tabla-01.csv)

### Página PDF 9

| Operaciones Multiciclo (4/11) |  |  |
| --- | --- | --- |
|  | Operaciones Multiciclo (4/11) |  |
|  |  |  |
|  |  |  |
| ● El pipeline presentado tiene las siguientes<br>unidades funcionales:<br>○ ALU entera (1 ciclo)<br>○ Multiplicador FP/Entero (7 ciclos, en<br>pipeline)<br>○ Sumador FP (4 ciclos, en pipeline)<br>○ Divisor (24 ciclos, sin pipeline) |  |  |

[Datos CSV](tablas/SUP-n01-p009-tabla-01.csv)

### Página PDF 10

|  | Operaciones Multiciclo (5/11) |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | Operaciones Multiciclo (5/11) |  |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  | ● ¿Cómo se ve la ejecución ahora? |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
|  | ● Como las unidades funcionales tienen<br>diferentes latencias, las instrucciones<br>pueden finalizar en diferente orden al que<br>aparecen en el programa (finalización<br>fuera de orden)<br>Imagen tomada del libro Computer Architecture, a Quantitative Approach. John L. Hennessy y David Patterson (2011) | ● Como las unidades funcionales tienen<br>diferentes latencias, las instrucciones<br>pueden finalizar en diferente orden al que<br>aparecen en el programa (finalización<br>fuera de orden) |  |  |  |  |
|  |  |  |  |  |  |  |
|  |  |  | Imagen tomada del libro Computer Architecture, a Quantitative Approach. John L. Hennessy y David Patterson (2011) |  |  |  |

[Datos CSV](tablas/SUP-n01-p010-tabla-01.csv)

### Página PDF 11

| Operaciones Multiciclo (6/11)<br>Nuevos Posibles Hazards |  | 11) |
| --- | --- | --- |
|  | Operaciones Multiciclo (6/11)<br>Nuevos Posibles Hazards | 11) |
|  |  |  |
|  |  |  |
| ● Como los largos de las instrucciones son<br>diferentes, es posible que múltiples<br>instrucciones lleguen a la etapa MEM a la<br>misma vez.<br>● Es posible tener hazards WAW dado que<br>las instrucciones no terminan su ejecución<br>en orden.<br>● Dado que el divisor no está en pipeline,<br>pueden ocurrir hazards estructurales<br>(múltiples divisiones deben esperar) |  |  |

[Datos CSV](tablas/SUP-n01-p011-tabla-01.csv)

### Página PDF 12

| Operaciones Multiciclo (7/11) |  |  |
| --- | --- | --- |
|  | Operaciones Multiciclo (7/11) |  |
|  |  |  |
|  |  |  |
| ● Dado que múltiples instrucciones pueden<br>llegar a la etapa MEM a la misma vez, se<br>debe decidir si a partir de ahí se<br>multiplicarán las conexiones (permitiendo<br>la finalización de múltiples instrucciones a<br>la misma vez), o si se obligará a finalizar<br>una instrucción por vez, obteniendo un<br>hazard estructural en el caso de que<br>varias instrucciones completen la<br>ejecución a la vez. |  |  |

[Datos CSV](tablas/SUP-n01-p012-tabla-01.csv)

### Página PDF 13

|  | Operaciones Multiciclo (8/11) |  |  |
| --- | --- | --- | --- |
|  |  | Operaciones Multiciclo (8/11) |  |
|  |  |  |  |
|  |  |  |  |
|  | ● Sin múltiples caminos:<br>● Se debe verificar en etapa ID que no<br>puedan ocurrir hazards estructurales |  |  |

[Datos CSV](tablas/SUP-n01-p013-tabla-01.csv)

|  |  | ● Sin múltiples caminos: |
| --- | --- | --- |
|  |  |  |
|  |  |  |
|  | ● Se debe verificar en etapa ID que no |  |

[Datos CSV](tablas/SUP-n01-p013-tabla-02.csv)

### Página PDF 14

| Operaciones Multiciclo (9/11) |  |  |
| --- | --- | --- |
|  | Operaciones Multiciclo (9/11) |  |
|  |  |  |
|  |  |  |
| ● Ejemplo:<br>ADD.D F2,F0,F8<br>XOR R1, R2, R3<br>OR R4, R5, R6<br>ADD R7, R8, R9<br>Hazard Estructural |  |  |

[Datos CSV](tablas/SUP-n01-p014-tabla-01.csv)

### Página PDF 15

| Operaciones Multiciclo (10/11) |  |  |
| --- | --- | --- |
|  | Operaciones Multiciclo (10/11) |  |
|  |  |  |
|  |  |  |
| ● Con múltiples caminos:<br>● Requiere múltiples puertos de escritura en<br>banco de registros pero evita hazards<br>estructural en etapa MEM. |  |  |

[Datos CSV](tablas/SUP-n01-p015-tabla-01.csv)

### Página PDF 16

| Operaciones Multiciclo (11/11) |  |  |  |  |
| --- | --- | --- | --- | --- |
|  |  | Operaciones Multiciclo (11/11) |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  | ● Ejemplo:<br>ADD.D F2, F0, F8<br>XOR R1, R2, R3<br>OR R4, R5, R6<br>ADD R7, R8, R9 |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  | ● Notar que hay múltiples instrucciones en etapas<br>MEM/WB en el mismo ciclo! |  |  |  |

[Datos CSV](tablas/SUP-n01-p016-tabla-01.csv)

### Página PDF 17

| Instrucciones Complejas (1/2) |  |  |
| --- | --- | --- |
|  | Instrucciones Complejas (1/2) |  |
|  |  |  |
|  |  |  |
| ● El caso extremo de la situación anterior<br>se da con instrucciones realmente<br>complejas de la arquitectura, como copia<br>de strings o movimientos<br>memoria-memoria.<br>● Adaptar el modelo de pipeline a estas<br>instrucciones exige incluir unidades<br>funcionales de decenas (o cientos!) de<br>ciclos. |  |  |

[Datos CSV](tablas/SUP-n01-p017-tabla-01.csv)

### Página PDF 18

| Instrucciones Complejas (2/2) |  |  |
| --- | --- | --- |
|  | Instrucciones Complejas (2/2) |  |
|  |  |  |
|  |  |  |
| ● Unidades funcionales largas impactan por<br>varios lados:<br>○ Mayor cantidad de conexiones de register<br>forwarding.<br>○ Mayor densidad de instrucciones finalizadas<br>fuera de orden<br>● Para evitarlo, una estrategia implementada en<br>CPUs de la arquitectura IA-32 es poner en el<br>pipeline las microinstrucciones generadas por<br>la UC en lugar de las propias instrucciones. |  |  |

[Datos CSV](tablas/SUP-n01-p018-tabla-01.csv)

### Página PDF 19

| Hazards WAW (1/2) |  |  |
| --- | --- | --- |
|  | Hazards WAW (1/2) |  |
|  |  |  |
|  |  |  |
| ● La finalización fuera de orden introduce la<br>posibilidad de que ocurran hazards WAW.<br>● Ejemplo:<br>MUL.D F2,F0,F8<br>ADD.D F2,F4,F6<br>● Hazard WAW! |  |  |

[Datos CSV](tablas/SUP-n01-p019-tabla-01.csv)

### Página PDF 20

| Hazards WAW (2/2) |  |  |
| --- | --- | --- |
|  | Hazards WAW (2/2) |  |
|  |  |  |
|  |  |  |
| ● Para evitar el hazard, la dependencia<br>puede detectarse en decodificación y<br>detener el pipeline.<br>● Otra solución es implementar register<br>renaming (presentado más adelante) |  |  |

[Datos CSV](tablas/SUP-n01-p020-tabla-01.csv)

### Página PDF 21

| Interrupciones (1/3) |  |  |
| --- | --- | --- |
|  | Interrupciones (1/3) |  |
|  |  |  |
|  |  |  |
| ● El manejo de las interrupciones se vuelve<br>más complejo en los pipelines con<br>finalización fuera de orden.<br>● Ejemplo:<br>DIV.D F0, F2, F4<br>ADD.D F10,F10,F8<br>SUB.D F12,F12,F14 |  |  |

[Datos CSV](tablas/SUP-n01-p021-tabla-01.csv)

### Página PDF 22

| Interrupciones (2/3) |  |  |
| --- | --- | --- |
|  | Interrupciones (2/3) |  |
|  |  |  |
|  |  |  |
| ● El manejo de las interrupciones se vuelve<br>más complejo en los pipelines con<br>finalización fuera de orden.<br>● Si ocurre una interrupción<br>en este momento, no se<br>puede atender hasta no<br>terminar la división! |  |  |

[Datos CSV](tablas/SUP-n01-p022-tabla-01.csv)

### Página PDF 23

| Interrupciones (3/3) |  |  |
| --- | --- | --- |
|  | Interrupciones (3/3) |  |
|  |  |  |
|  |  |  |
| ● ¿Soluciones?<br>○ Mantener un buffer con las<br>operaciones finalizadas, impactando<br>sus resultados una vez que todas las<br>instrucciones que se despacharon<br>antes finalizaron, obligando a las<br>instrucciones a finalizar en orden. |  |  |

[Datos CSV](tablas/SUP-n01-p023-tabla-01.csv)

### Página PDF 24

| Commit Stage (1/3) |  |  |
| --- | --- | --- |
|  | Commit Stage (1/3) |  |
|  |  |  |
|  |  |  |
| ● Para poder atender interrupciones sin<br>importar en qué etapa se produzcan, se<br>debe agregar una etapa adicional,<br>denominada commit. Al llegar a dicha<br>etapa una instrucción se considerará<br>finalizada. |  |  |

[Datos CSV](tablas/SUP-n01-p024-tabla-01.csv)

### Página PDF 25

| Commit Stage (2/3) |  |  |
| --- | --- | --- |
|  | Commit Stage (2/3) |  |
|  |  |  |
|  |  |  |
| ● Se agrega un nuevo banco de registros, el<br>cual será actualizado en la etapa commit,<br>y que tendrá únicamente el propósito de<br>servir para restaurar el estado en caso de<br>una interrupción.<br>● De este modo, se diferencian el banco de<br>registros físico (el usado hasta el<br>momento), del banco de registros de la<br>arquitectura (el de la etapa commit). |  |  |

[Datos CSV](tablas/SUP-n01-p025-tabla-01.csv)

### Página PDF 26

| Commit Stage (3/3) |  |  |
| --- | --- | --- |
|  | Commit Stage (3/3) |  |
|  |  |  |
|  |  |  |
| ● El pipeline presentado tiene ejecución<br>fuera de orden y commit en orden. |  |  |

[Datos CSV](tablas/SUP-n01-p026-tabla-01.csv)

### Página PDF 27

| Reorder Buffer (1/2) |  |  |
| --- | --- | --- |
|  | Reorder Buffer (1/2) |  |
|  |  |  |
|  |  |  |
| ● Para asegurar el acceso en orden a la<br>etapa commit, se puede utilizar una<br>estructura de datos llamada Reorder<br>Buffer (ROB - Buffer de Reorden).<br>● El ROB es el encargado de almacenar<br>instrucciones que finalicen fuera de<br>orden, permitiendo que finalicen solo<br>cuando no existan instrucciones<br>anteriores pendientes (según el orden<br>lógico del programa). |  |  |

[Datos CSV](tablas/SUP-n01-p027-tabla-01.csv)

### Página PDF 28

| Reorder Buffer (2/2) |  |  |
| --- | --- | --- |
|  | Reorder Buffer (2/2) |  |
|  |  |  |
|  |  |  |
| ● Un ROB es esencialmente una cola circular:<br>○ Al emitir una instrucción, se agrega al<br>ROB con estado pendiente (queue)<br>○ Al llegar a la etapa Write Back, se<br>marca como finalizada.<br>○ Al final del ciclo, si la última<br>instrucción del ROB está finalizada, se<br>realiza el commit y se quita de la<br>estructura (dequeue). |  |  |

[Datos CSV](tablas/SUP-n01-p028-tabla-01.csv)

### Página PDF 29

| Instruction Level Parallelism |  |  |
| --- | --- | --- |
|  | Instruction Level Parallelism |  |
|  |  |  |
|  |  |  |
| ● Propiedad de un programa. Indica qué tanto se<br>puede paralelizar.<br>a = b + c;<br>d = e + f;<br>Estas dos instrucciones pueden ejecutarse en paralelo<br>pues no hay dependencias de datos entre sí.<br>a = b + c;<br>d = a + f;<br>Estas dos instrucciones no pueden ser ejecutadas<br>completamente en paralelo pues la segunda instrucción<br>precisa el primer resultado para poder iniciar! |  |  |

[Datos CSV](tablas/SUP-n01-p029-tabla-01.csv)

### Página PDF 30

| Machine Level Parallelism |  |  |
| --- | --- | --- |
|  | Machine Level Parallelism |  |
|  |  |  |
|  |  |  |
| ● Propiedad de un CPU. Indica qué tanto<br>código puede ejecutar de forma paralela.<br>● Cuando un programa con ILP se ejecuta<br>en un CPU con MLP, se acelera la<br>ejecución.<br>● Hasta el momento se han estudiado<br>procesadores que como máximo pueden<br>ejecutar UNA instrucción por ciclo (IPC =<br>1)<br>● Los superescalares son procesadores que<br>pueden lograr IPC > 1. |  |  |

[Datos CSV](tablas/SUP-n01-p030-tabla-01.csv)

### Página PDF 31

| Técnicas de explotación de ILP |  |  |
| --- | --- | --- |
|  | Técnicas de explotación de ILP |  |
|  |  |  |
|  |  |  |
| ● Técnicas del Compilador (Estáticas)<br>○ El compilador detecta el ILP en tiempo<br>de compilación y reordena o modifica<br>el código, de forma que se aproveche<br>mejor el paralelismo a nivel de<br>máquina (ej: salto retardado).<br>● Técnicas de Hardware (Dinámicas)<br>○ El propio hardware detecta el ILP en<br>tiempo de ejecución y lo aprovecha<br>(ej: forwarding). |  |  |

[Datos CSV](tablas/SUP-n01-p031-tabla-01.csv)

### Página PDF 32

| Técnicas Estáticas<br>Reordenar instrucciones (1/2) |  |  |
| --- | --- | --- |
|  | Técnicas Estáticas<br>Reordenar instrucciones (1/2) |  |
|  |  |  |
|  |  |  |
| ● Supongamos el pipeline MIPS de 5<br>etapas sin forwarding y el código:<br>○ addi $3, $5, 4000<br>○ xor $4, $3, $2<br>○ sub $1, $5, $6 |  |  |

[Datos CSV](tablas/SUP-n01-p032-tabla-01.csv)

### Página PDF 33

| Técnicas Estáticas<br>Reordenar instrucciones (2/2) |  |  |  |
| --- | --- | --- | --- |
|  | Técnicas Estáticas<br>Reordenar instrucciones (2/2) |  |  |
|  |  |  |  |
|  |  |  |  |
| ● El compilador, previendo el stall, puede<br>reordenar las instrucciones y reducir la<br>penalización sin alterar el resultado del<br>programa:<br>○ addi $3, $5, 4000<br>○ sub $1, $5, $6<br>○ xor $4, $3, $2 | ● El compilador, previendo el stall, puede<br>reordenar las instrucciones y reducir la<br>penalización sin alterar el resultado del<br>programa:<br>○ addi $3, $5, 4000<br>○ sub $1, $5, $6<br>○ xor $4, $3, $2 |  |  |

[Datos CSV](tablas/SUP-n01-p033-tabla-01.csv)

### Página PDF 34

|  | Técnicas Es |  |  |  |
| --- | --- | --- | --- | --- |
|  |  | Técnicas Es | táticas: Conclusiones |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  | ● Permiten a<br>tener que |  |  |  |
|  |  | ● Permiten a<br>tener que |  |  |
|  |  |  |  |  |

[Datos CSV](tablas/SUP-n01-p034-tabla-01.csv)

### Página PDF 35

| Organización Superescalar (1/2) |  |  |
| --- | --- | --- |
|  | Organización Superescalar (1/2) |  |
|  |  |  |
|  |  |  |
| ● La implementación superescalar implica<br>como mínimo la capacidad de ejecutar<br>dos instrucciones por ciclo. Un procesador<br>con dichas características se denomina<br>two-wide superescalar (superescalar de<br>ancho 2)<br>● Un superescalar con posibilidad de<br>ejecutar N instrucciones por ciclo es<br>denominado N-wide superescalar<br>(superescalar de ancho N) |  |  |

[Datos CSV](tablas/SUP-n01-p035-tabla-01.csv)

### Página PDF 36

| Organización Superescalar (2/2) |  |  |
| --- | --- | --- |
|  | Organización Superescalar (2/2) |  |
|  |  |  |
|  |  |  |
| ● Ejemplo BÁSICO 2-wide superscalar: |  |  |

[Datos CSV](tablas/SUP-n01-p036-tabla-01.csv)

### Página PDF 37

| Recursos de Hardware (1/3) |  |  |
| --- | --- | --- |
|  | Recursos de Hardware (1/3) |  |
|  |  |  |
|  |  |  |
| ● ¿Qué recursos se requieren como mínimo<br>para implementar un 2-wide superscalar?<br>○ Fetch de (al menos) 2 instrucciones a la<br>vez.<br>○ Cuatro puertos de lectura y dos de<br>escritura en el banco de registros.<br>○ Lógica de despacho (issue logic)<br>○ Lógica de control duplicada<br>○ Al menos dos unidades funcionales (alus,<br>multiplicadores, divisores, etc) |  |  |

[Datos CSV](tablas/SUP-n01-p037-tabla-01.csv)

### Página PDF 38

| Recursos de Hardware (2/3)<br>Fetch Logic |  | ) |
| --- | --- | --- |
|  | Recursos de Hardware (2/3)<br>Fetch Logic | ) |
|  |  |  |
|  |  |  |
| ● Fetch de múltiples instrucciones en un<br>mismo ciclo:<br>○ Bus más ancho entre CPU - Caché<br>de Instrucciones L1<br>● Problemas:<br>○ Qué pasa si se realiza fetch desde<br>múltiples bloques de caché al mismo<br>tiempo?<br>○ Dependencias de control |  |  |

[Datos CSV](tablas/SUP-n01-p038-tabla-01.csv)

### Página PDF 39

| Recursos de Hardware (3/3)<br>Fetch Logic |  | ) |
| --- | --- | --- |
|  | Recursos de Hardware (3/3)<br>Fetch Logic | ) |
|  |  |  |
|  |  |  |
| ● Típicamente, se realiza el fetch de<br>tamaños fijos del caché de<br>instrucciones, y luego la etapa fetch<br>toma las instrucciones que<br>precisa/puede.<br>○ Ocasionalmente con algunas<br>restricciones, como cargar de a<br>bloques, o solo ciertos segmentos de<br>bloques, alineados a medio bloque,<br>etc. |  |  |

[Datos CSV](tablas/SUP-n01-p039-tabla-01.csv)

### Página PDF 40

| Diagramas de Pipeline<br>Superescalar |  |  |
| --- | --- | --- |
|  | Diagramas de Pipeline<br>Superescalar |  |
|  |  |  |
|  |  |  |
| ● Se levanta la restricción de que ‘solo<br>una instrucción puede estar en una<br>etapa en el mismo ciclo’.<br>● Ejemplo ideal para el pipeline anterior:<br>A partir del<br>ciclo 5,<br>IPC = 2 |  |  |

[Datos CSV](tablas/SUP-n01-p040-tabla-01.csv)

### Página PDF 41

| Forwarding (1/2) |  |  |  |  |
| --- | --- | --- | --- | --- |
|  |  | Forwarding (1/2) |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  | ● ¿Cómo se implementa el forwarding?<br>○ De la misma manera que en el pipeline<br>de 5 etapas, pero la cantidad de<br>conexiones crece con el número de<br>etapas del pipeline y el ancho del<br>superescalar.<br>○ En el pipeline MIPS de 5 etapas, basta<br>con un multiplexor de 4 entradas.<br>○ ¿Para el Intel Pentium 4, con más de 40<br>etapas y varios pipelines? |  |  |  |

[Datos CSV](tablas/SUP-n01-p041-tabla-01.csv)

### Página PDF 42

| Forwarding (2/2) |  |  |  |  |
| --- | --- | --- | --- | --- |
|  |  | Forwarding (2/2) |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  | ● ¿Solución?<br>1. No implementar todas las conexiones<br>de forwarding. Incluir solo conexiones<br>más probables.<br>2. Agregar etapa dedicada y estructuras<br>de datos especiales.<br>3. Cambiar a lógica distribuida:<br>■ Tomasulo (más adelante) |  |  |  |

[Datos CSV](tablas/SUP-n01-p042-tabla-01.csv)

### Página PDF 43

| Issue Stage |  |  |
| --- | --- | --- |
|  | Issue Stage |  |
|  |  |  |
|  |  |  |
| ● A medida que el hardware de control<br>aumenta, no es extraño dedicar una<br>etapa completa para la generación de<br>las señales. Típicamente se denomina<br>‘Issue Stage’<br>● En esta etapa se realiza generalmente<br>la actualización de las estructuras de<br>datos para control del pipeline. |  |  |

[Datos CSV](tablas/SUP-n01-p043-tabla-01.csv)

### Página PDF 44

| Superescalares Out of Order (1/2) |  |  |
| --- | --- | --- |
|  | Superescalares Out of Order (1/2) |  |
|  |  |  |
|  |  |  |
| ● Más allá del hardware estudiado,<br>generalmente se puede dividir la<br>ejecución en cuatro etapas diferentes:<br>○ Fetch: Incluye la lectura de instrucciones<br>desde memoria y la decodificación de las<br>mismas. Esta etapa se realiza en orden.<br>○ Issue/Dispatch: Esta acción implica reservar<br>una unidad funcional para la ejecución de la<br>instrucción y enviar la misma para que<br>comience a ejecutar. Puede ser realizada<br>fuera de orden. |  |  |

[Datos CSV](tablas/SUP-n01-p044-tabla-01.csv)

### Página PDF 45

| Superescalares Out of Order (2/2) |  |  |
| --- | --- | --- |
|  | Superescalares Out of Order (2/2) |  |
|  |  |  |
|  |  |  |
| ○ Execute: Implica la ejecución de la<br>instrucción, y posiblemente el writeback en<br>el banco de registros físico. Esta etapa<br>puede realizarse fuera de orden.<br>○ Commit: Esta etapa implica la realización de<br>acciones definitivas en el hardware, como<br>escrituras en memoria y la escritura de<br>resultados en el banco de registros de la<br>arquitectura. Esta etapa debe realizarse en<br>orden. |  |  |

[Datos CSV](tablas/SUP-n01-p045-tabla-01.csv)

### Página PDF 46

| Out of Order Issue (1/2) |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  |  |  | Out of Order Issue (1/2) |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  | ● Motivación:<br>mul R2, R3, R4<br>add R4, R2, R6<br>mul R5, R7, R8 |  |  |  |
|  |  |  |  |  |  |
| La tercer instrucción no depende de ninguna<br>anterior. La razón por la que no comienza<br>antes es que la emisión de instrucciones se<br>realiza en orden! |  | La tercer instrucción no depende de ninguna<br>anterior. La razón por la que no comienza<br>antes es que la emisión de instrucciones se<br>realiza en orden! |  |  |  |

[Datos CSV](tablas/SUP-n01-p046-tabla-01.csv)

### Página PDF 47

| Out of Order Issue (2/2) |  |  |
| --- | --- | --- |
|  | Out of Order Issue (2/2) |  |
|  |  |  |
|  |  |  |
| ● Para lograr la emisión fuera de orden, se<br>agrega una estructura de datos, llamada<br>‘ventana de instrucciones’ (instruction<br>queue, issue queue), donde entran las<br>instrucciones decodificadas en orden, y<br>son retiradas fuera de orden, a medida<br>que las mismas pueden ser ejecutadas sin<br>provocar hazards.<br>● Para la lectura de la instruction window<br>agregaremos una nueva etapa<br>denominada issue stage (I) |  |  |

[Datos CSV](tablas/SUP-n01-p047-tabla-01.csv)

### Página PDF 48

| Instruction Window (1/2) |  |  |
| --- | --- | --- |
|  | Instruction Window (1/2) |  |
|  |  |  |
|  |  |  |
| ● ¿Cuándo una instrucción está lista para<br>ser ejecutada?<br>○ Todos los registros necesarios están<br>disponibles (no están siendo utilizados<br>por otra instrucción).<br>○ La emisión de la instrucción no provoca<br>hazards estructurales. |  |  |

[Datos CSV](tablas/SUP-n01-p048-tabla-01.csv)

### Página PDF 49

| Instruction Window (2/2) |  |  |
| --- | --- | --- |
|  | Instruction Window (2/2) |  |
|  |  |  |
|  |  |  |
| ● ¿Cómo ejecuta ahora el código<br>motivador?<br>mul R2, R3, R4<br>add R4, R2, R6<br>mul R5, R7, R8 |  |  |
|  |  |  |
|  |  |  |

[Datos CSV](tablas/SUP-n01-p049-tabla-01.csv)

### Página PDF 50

| Hazards WAR (1/2) |  |  |
| --- | --- | --- |
|  | Hazards WAR (1/2) |  |
|  |  |  |
|  |  |  |
| ● La emisión fuera de orden abre (en este<br>pipeline), la posibilidad de hazards Write<br>after Read<br>mul R2, R3, R4<br>add R3, R4, R2<br>add R4, R6, R7<br>El valor de R3 resulta incorrecto pues se utiliza un<br>valor de R4 calculado posteriormente en el código! |  |  |

[Datos CSV](tablas/SUP-n01-p050-tabla-01.csv)

### Página PDF 51

| Hazards WAR (2/2) |  |  |
| --- | --- | --- |
|  | Hazards WAR (2/2) |  |
|  |  |  |
|  |  |  |
| ● Soluciones?<br>○ Esperar<br>■ Se debe agregar lógica de control<br>que permita determinar cuándo<br>puede ejecutar la instrucción<br>sorteando el hazard.<br>○ Register Renaming |  |  |

[Datos CSV](tablas/SUP-n01-p051-tabla-01.csv)

### Página PDF 52

| Register Renaming (1/5) |  |  |
| --- | --- | --- |
|  | Register Renaming (1/5) |  |
|  |  |  |
|  |  |  |
| ● El problema con los hazards WAW y WAR<br>surge por reutilizar registros.<br>● Si se utiliza un registro adicional, el<br>problema se sortea:<br>mul R2, R3, R4<br>add R3, R4, R2<br>add R11, R6, R7 |  |  |

[Datos CSV](tablas/SUP-n01-p052-tabla-01.csv)

### Página PDF 53

| Register Renaming (2/5) |  |  |
| --- | --- | --- |
|  | Register Renaming (2/5) |  |
|  |  |  |
|  |  |  |
| ● El ejemplo anterior soluciona el problema,<br>pero requiere trabajo del compilador.<br>● Alternativamente, la técnica de register<br>renaming consiste en generar el mismo<br>efecto pero dinámicamente, a través del<br>hardware.<br>● Al entrar en la ventana de instrucciones,<br>se mapea el registro destino a uno de los<br>registros del banco de registros físico. |  |  |

[Datos CSV](tablas/SUP-n01-p053-tabla-01.csv)

### Página PDF 54

| Register Renaming (3/5) |  |  |
| --- | --- | --- |
|  | Register Renaming (3/5) |  |
|  |  |  |
|  |  |  |
| ● Dado que el renombrado se realiza en<br>hardware, los registros del banco de<br>registros físico no son visibles para el<br>programador.<br>● Para lograr buena performance, el banco<br>de registros físico debe ser más grande<br>que el de la arquitectura. |  |  |

[Datos CSV](tablas/SUP-n01-p054-tabla-01.csv)

### Página PDF 55

| Register Renaming (4/5)<br>Estructuras de hardware |  |  |
| --- | --- | --- |
|  | Register Renaming (4/5)<br>Estructuras de hardware |  |
|  |  |  |
|  |  |  |
| ● Se debe mantener el mapeo de qué<br>registro físico contiene el valor de cada<br>registro de la arquitectura (Rename<br>Table)<br>● Adicionalmente a la Rename Table, se<br>mantiene una arreglo de bits para indicar<br>cuáles registros físicos están libres para<br>realizar el renombrado. |  |  |

[Datos CSV](tablas/SUP-n01-p055-tabla-01.csv)

### Página PDF 56

| Register Renaming (5/5)<br>Algoritmo de Renombrado |  |  |
| --- | --- | --- |
|  | Register Renaming (5/5)<br>Algoritmo de Renombrado |  |
|  |  |  |
|  |  |  |
| ● Al ingresar una instrucción a la ventana de<br>instrucciones, se realiza el renombrado del<br>registro destino. Se elige un registro físico<br>de la lista de registros físicos libres y se<br>actualiza la tabla de renombrado.<br>● Adicionalmente, se utiliza la rename table<br>para verificar cuáles registros físicos<br>contienen los operandos origen de la<br>instrucción. |  |  |

[Datos CSV](tablas/SUP-n01-p056-tabla-01.csv)

### Página PDF 57

| Ejecución Especulativa (1/5) |  |  |
| --- | --- | --- |
|  | Ejecución Especulativa (1/5) |  |
|  |  |  |
|  |  |  |
| ● La emisión fuera de orden plantea nuevos<br>problemas para la ejecución de<br>instrucciones.<br>mul R3, R5, R6<br>beqz R3, target ; salta a destino si R3 = 0<br>addu R2, R4, R5<br>addu R3, R6, R8<br>addu R5, R8, R8<br>addu R8, R4, R2<br>destino:<br>subu R2, R4, R5 |  |  |

[Datos CSV](tablas/SUP-n01-p057-tabla-01.csv)

### Página PDF 58

| Ejecución Especulativa (2/5) |  |  |
| --- | --- | --- |
|  | Ejecución Especulativa (2/5) |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
| ● Si no se toman precauciones, las<br>instrucciones posteriores al salto que<br>no debían ser ejecutadas podrían<br>impactar sus resultados! |  |  |

[Datos CSV](tablas/SUP-n01-p058-tabla-01.csv)

### Página PDF 59

| Ejecución Especulativa (3/5) |  |  |  |  |
| --- | --- | --- | --- | --- |
|  |  | Ejecución Especulativa (3/5) |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
| ● Cuando un salto condicional (branch)<br>entra en la ventana de instrucciones, las<br>siguientes instrucciones son marcadas<br>como especulativas, pues hasta que el<br>resultado del salto no es calculado, es<br>posible que las mismas no deban ser<br>ejecutadas.<br>● Al conocerse el resultado del salto, se<br>eliminan las instrucciones<br>incorrectamente cargadas y se pone en 0<br>el bit especulativo de las correctas. | ● Cuando un salto condicional (branch)<br>entra en la ventana de instrucciones, las<br>siguientes instrucciones son marcadas<br>como especulativas, pues hasta que el<br>resultado del salto no es calculado, es<br>posible que las mismas no deban ser<br>ejecutadas.<br>● Al conocerse el resultado del salto, se<br>eliminan las instrucciones<br>incorrectamente cargadas y se pone en 0<br>el bit especulativo de las correctas. |  |  |  |

[Datos CSV](tablas/SUP-n01-p059-tabla-01.csv)

### Página PDF 60

|  | Ejecución Especulativa (4/5) |  |  |
| --- | --- | --- | --- |
|  |  | Ejecución Especulativa (4/5) |  |
|  |  |  |  |
|  |  |  |  |
|  | ● Otra de las funciones de la etapa de<br>commit es evitar que instrucciones<br>especulativas impacten sus resultados. |  |  |
|  |  |  |  |
|  |  |  |  |

[Datos CSV](tablas/SUP-n01-p060-tabla-01.csv)

### Página PDF 61

| Ejecución Especulativa (5/5) |  |  |
| --- | --- | --- |
|  | Ejecución Especulativa (5/5) |  |
|  |  |  |
|  |  |  |
| ● Si bien una instrucción puede modificar el banco<br>de registros físico en la etapa de write back<br>siendo especulativa, no podrá impactar en el<br>banco de registros de la arquitectura pues<br>esperará en el reorder buffer hasta que se<br>conozca si el salto se toma o no, pues este es<br>anterior en el orden lógico del programa.<br>● Cuando la instrucción es desechada, los valores<br>incorrectamente escritos en el banco de<br>registros físico deben ser reemplazados desde<br>el banco de registros de la arquitectura. |  |  |

[Datos CSV](tablas/SUP-n01-p061-tabla-01.csv)

### Página PDF 62

| Fin |  |  |
| --- | --- | --- |
|  | Fin |  |
|  |  |  |
|  |  |  |
| ¿Preguntas? |  |  |

[Datos CSV](tablas/SUP-n01-p062-tabla-01.csv)
