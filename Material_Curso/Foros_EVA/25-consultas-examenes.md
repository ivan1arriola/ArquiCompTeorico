# Foro de consultas - Exámenes

- **Curso:** Arquitectura de Computadoras (arqcomp)
- **Sección:** Exámenes
- **Debates publicados:** 2
- **Foro en EVA:** [Abrir foro](https://eva.fing.edu.uy/mod/forum/view.php?f=4223)

## Descripción

Foro de consultas sobre exámenes. Formato sugerido para el asunto: [Año][Período][Problema X | Pregunta X].

## Debates (2)

### 2026 Febrero Problema 2

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=19321)

#### Mensaje 1

**2026 Febrero Problema 2 · de FELIPE ALFREDO FÜLLGRAFF GARCIA - viernes, 20 de noviembre de 2026, 16:03 · Número de respuestas: 1**

> Buenas tardes, tengo una duda sobre el examen que consiste en:
>
> En esta solución noto que no preserva el contexto del registro AX, cuando en el teórico del curso se nos insentiva a hacerlo siempre. Esto conduce a que en la segunda parte, al calcular el consumo del stack, el resultado sea otro al provisto por la solución. Si mi resultado coincide con lo planteado por mi código, la respuesta sería dada como correcta o no.
>
> Muchisimas gracias.

#### Mensaje 2

**En respuesta a FELIPE ALFREDO FÜLLGRAFF GARCIA · Re: 2026 Febrero Problema 2 · de Analia Arimon - lunes, 23 de noviembre de 2026, 08:57 · Hola Felipe, · Si la letra no indica que debe preservar todos los registros, no es obligatorio hacerlo, siempre y cuando la llamada recursiva se resuelva correctamente y no se utilicen parámetros incorrectos ni se generen problemas en el stack a raiz de eso.**

> El clase incentivamos a preservar siempre los registros porque es mas facil no cometer errores y es una buena practica.
>
> Respecto al calculo del stack, eso siempre esta condicionado a como hiciste el codigo, que contexto que preservaste, etc. Por lo tanto, el cálculo es correcto si es consistente con tu implementación, no simplemente por coincidir con el de la solución.
>
> Saludos,
> Analía

### [2024][Julio][Problema 2]

[Abrir debate](https://eva.fing.edu.uy/mod/forum/discuss.php?d=177)

#### Mensaje 1

**[2024][Julio][Problema 2] · de SANTIAGO VALENTE PETRONE - martes, 10 de febrero de 2026, 11:48 · Número de respuestas: 0**

> Buenas, quería consultar por si esta solución al problema de llenar la rom en el ejercicio del reloj también es valida o si tiene errores conceptuales.
>
> Muchas gracias, 
> Santiago
>
>
>
> void llenar_reloj() {
>     short rom[1 << 24];
>
>     for (int i = 0; i < 43200; i++) {
>         short resul = 0;
>         char a, b;
>         short c;
>
>         for (char k = 0; k <= 2; k++) {
>             a = (i >> (8 * k)) & 0x0F;
>             b = ((i >> (8 * k)) & 0xF0) >> 4;
>
>             c = a + 10 * b;
>
>             if (k == 1)
>                 c = c * 60;
>             if (k == 2)
>                 c = c * 60 * 60;
>
>             resul += c;
>         }
>
>         rom[i] = resul;
>     }
> }
