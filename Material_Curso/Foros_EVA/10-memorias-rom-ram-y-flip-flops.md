# Memorias ROM y RAM, Flip Flops

- **Curso:** Arquitectura de Computadoras (arqcomp)
- **Sección:** 7- Memorias
- **Debates publicados:** 3
- **Foro en EVA:** [Abrir foro](https://eva.fing.edu.uy/mod/forum/view.php?f=4212)

## Descripción

Foro de preguntas sobre Memorias ROM, Flip Flops y memorias RAM.

## Debates (3)

### ejercicio 2bi taller 4 (grupo 4)

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=15459)

#### Mensaje 1

**ejercicio 2bi taller 4 (grupo 4) · de MARIA LUCIANA SILVERA BETANCOR - martes, 22 de septiembre de 2026, 22:37 · Número de respuestas: 4**

> Buenas noches, tenemos la duda de si la idea planteada por los docentes en la corrección sería implementar una ROM de 64kx1 usando adentro una sola ROM de 16kx4 con un multiplexor de 4x1.
>
> Sino, sería válido usar solamente la ROM de 16kx4 junto a un multiplexor, sin usar la de 64kx1?

#### Mensaje 2

**En respuesta a MARIA LUCIANA SILVERA BETANCOR · Re: ejercicio 2bi taller 4 (grupo 4) · de BRUNO SEBASTIÁN ALVEZ DA CRUZ MARTINEZ - martes, 22 de septiembre de 2026, 23:20**

> Nosotros hicimos justamente eso, en lugar de hacer la de 64x1 aparte con la de 16k4 y multiplexores, la hicimos directo en la rom final que te pedían construir, entiendo que es valido, o por lo menos a nosotros nos lo dieron como bien.

#### Mensaje 3

**En respuesta a BRUNO SEBASTIÁN ALVEZ DA CRUZ MARTINEZ · Re: ejercicio 2bi taller 4 (grupo 4) · de MARIA LUCIANA SILVERA BETANCOR - martes, 22 de septiembre de 2026, 23:51 · Genial, muchas gracias! Igual tengo la duda de si no se debería conectar el OE a la salida del multiplexor, para que no haya una entrada al mismo en tercer estado**

_(Mensaje sin texto.)_

#### Mensaje 4

**En respuesta a MARIA LUCIANA SILVERA BETANCOR · Re: ejercicio 2bi taller 4 (grupo 4) · de Gustavo Brown - miércoles, 23 de septiembre de 2026, 12:19**

> Hola,
>
>   Tienen que colocar un TRI a la salida del OR del multiplexor con entrada de habilitación la señal OE. sino la ROM que construyeron (la de 64Kx17) no tiene un OE funcional (con OE=0 la salida no es todo tercer estado)
>
> Saludos,
>
>    Gustavo 

#### Mensaje 5

**En respuesta a Gustavo Brown · Re: ejercicio 2bi taller 4 (grupo 4) · de MARIA LUCIANA SILVERA BETANCOR - miércoles, 23 de septiembre de 2026, 15:18 · Perfecto, muchas gracias!**

_(Mensaje sin texto.)_

### Ejercicio Practico de ROMs

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=15018)

#### Mensaje 1

**Ejercicio Practico de ROMs · de FELIPE ALFREDO FÜLLGRAFF GARCIA - miércoles, 16 de septiembre de 2026, 18:39 · Número de respuestas: 1**

> Buenas tardes, tenia un problema con este ejercicio practico:
>
>
>
> En la parte b, me piden construir la ROM solicitada en base a las ROMs disponibles. 
> Queria saber si el minimo necesario serian 5 en total y si mi respuesta cumple con el ejercicio, que es armar 1 ROM 2^7x8 y con 2 de esas roms recien creadas mas una tercera de 2^7x4 usada especialmente para el bit restante de overflow y agregando 1 entrada mas (A7) obtener la rom solicitada.
>
>
>
>
> Muchas gracias!

#### Mensaje 2

**En respuesta a FELIPE ALFREDO FÜLLGRAFF GARCIA · Re: Ejercicio Practico de ROMs · de Federico Rivero - jueves, 17 de septiembre de 2026, 10:22 · Hola!**

> Primero te pregunto. Ese ejercicio está generado por IA, no? No me suena que sea nuestro.
>
> Luego, sí, está bien. La ROM final tiene capacidad 256 x 9 y sí, tenés que desperdiciar media ROM de 128 x 4.
>
> Saludos,
> Federico

### Notas 2026

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=13897)

#### Mensaje 1

**Notas 2026 · de FLORENCIA MARIA TRINIDAD VILA - domingo, 6 de septiembre de 2026, 12:35 · Número de respuestas: 1**

> Hola, quería consultar si las notas teóricas de esta semana, correspondientes a los temas de flip-flops, contadores y memoria RAM, van a ser las mismas que las de 2025. 
> Gracias.

#### Mensaje 2

**En respuesta a FLORENCIA MARIA TRINIDAD VILA · Re: Notas 2026 · de Federico Rivero - domingo, 6 de septiembre de 2026, 16:33 · Buen día Florencia,**

> Acabamos de actualizar las notas de flip flops con algunos agregados menores. Esperamos poder actualizar las otras también a lo largo de la semana. Si bien esperamos que las notas actualizadas sean un poco mejores (alguna actualización adicional, alguna explicación adicional, alguna aclaración confusa eliminada, etc), las notas actuales sirven.
>
> Saludos,
> Federico
