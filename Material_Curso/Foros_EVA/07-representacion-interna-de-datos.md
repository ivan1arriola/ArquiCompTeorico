# Representación Interna de Datos

- **Curso:** Arquitectura de Computadoras (arqcomp)
- **Sección:** 4- Representación Interna de Datos
- **Debates publicados:** 3
- **Foro en EVA:** [Abrir foro](https://eva.fing.edu.uy/mod/forum/view.php?f=4209)

## Descripción

Foro de consulta para el teórico, los talleres y prácticos sobre Representación Interna de Datos.

## Debates (3)

### Duda ejercicio 8 practico 2

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=13057)

#### Mensaje 1

**Duda ejercicio 8 practico 2 · de VALENTINA NICOLE ROLDÓS PEÑA - jueves, 27 de agosto de 2026, 16:11 · Número de respuestas: 1**

> Hola, tengo una duda respecto al ejercicio 8, en el pasaje de números de un esquema de representación a otro (media a simple) es necesario considerar números nan, desnormalizados e infinito o solo con tomar números normalizados el ejercicio estaría bien? 
>
> Gracias!

#### Mensaje 2

**En respuesta a VALENTINA NICOLE ROLDÓS PEÑA · Re: Duda ejercicio 8 practico 2 · de Federico Rivero - viernes, 28 de agosto de 2026, 11:29 · Hola Valentina,**

> Sí, se tienen que manejar todos esos casos especiales de punto flotante.
>
> Saludos,
> Federico

### Duda practico 2 ejercicio 3

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=13093)

#### Mensaje 1

**Duda practico 2 ejercicio 3 · de INTI NAHUEL LABORA CARCAMAN - jueves, 27 de agosto de 2026, 21:07 · Número de respuestas: 1**

> Buenas,
>
> En el ejercicio 3 parte a, si el primer bit es 0 se devuelve el número que se ingresó a la función pero si es 1 se devolvería negado a excepción del primer bit, si no estoy mal, como escribiría eso?
>
> Por ahora me está quedando como short DeC1aMag (short a){
>
> If primer _bit a == 0 then
>
>    return short res = a
>
> Else
>
> ...
>
> }
>
> Muchas gracias

#### Mensaje 2

**En respuesta a INTI NAHUEL LABORA CARCAMAN · Re: Duda practico 2 ejercicio 3 · de Gonzalo Tejera - viernes, 28 de agosto de 2026, 10:07**

> Hola Inti, cómo estàs?
>
> Comentarios:
>
> 1- primer_bit es ambiguo. cuàl sería? tenés que extraerlo. si es el más significativo, viene bien.
>
> 2- el operador ? puede simplificar algo la lógica
>
> Saludos, Gonzalo

### variables, signed y unsigned

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=12918)

#### Mensaje 1

**variables, signed y unsigned · de JULIETA RECOBA ARGUL - martes, 25 de agosto de 2026, 15:48 · Número de respuestas: 1**

> Buenas tardes , una consulta en el practico si una variable char,short,int,etc.. no se especifica si es signed o unsigned asumimos que queda signed por defecto? 

#### Mensaje 2

**En respuesta a JULIETA RECOBA ARGUL · Re: variables, signed y unsigned · de Belen Brandino - miércoles, 26 de agosto de 2026, 22:35 · buenas · si, en la tercer diapositiva del practico, podes ver que todos esos tipos de datos almacenan enteros con signo**

_(Mensaje sin texto.)_
