# Resumen en una página {#resumen}

| Tema | Lo que tenés que poder decir |
|---|---|
| Jerarquía | rápida = cara = chica arriba; lenta = barata = grande abajo. Registros, L1, L2, (L3), RAM, disco, cinta. Busca la mejor relación costo / rendimiento |
| Localidad | los programas usan una porción chica del espacio de direcciones en un lapso. **Temporal**: lo usado se vuelve a usar → guardar lo reciente arriba. **Espacial**: se usa lo cercano → traer **bloques** |
| Términos | hit / miss; hit rate = hits / accesos; miss rate = 1 − hit rate; hit time = acceso en ese nivel; miss penalty = tiempo **adicional** de ir abajo; hit time ≪ miss penalty |
| TPAM | `hit time + miss rate × miss penalty`. Dos niveles: `HT1 + MR1 × (HT2 + MR2 × MP_RAM)` |
| Reemplazo | lo causa un **miss**, nunca un hit (y solo si no hay línea libre) |
| Memoria principal | ciclo = acceso + recuperación. **Entrelazado**: bancos para direcciones contiguas; bancos ≥ ciclo / acceso |
| Caché | entre CPU y RAM; CPU↔caché palabras, caché↔RAM **bloques**; línea = lugar, bloque = contenido; cada línea: TAG, válido, (dirty) |
| Campos | BYTE = log2(línea); L = caché / línea; C = L / N; índice = log2(C); TAG = resto. Bloque = D / línea; conjunto = bloque mod C; TAG = bloque / C |
| Directa (N = 1) | TAG \| LÍNEA \| BYTE; un comparador; barata; conflictos entre bloques a distancia múltiplo del tamaño de la caché |
| Totalmente asociativa (N = L) | TAG \| BYTE; memoria asociativa, L comparadores; cara; sin conflictos |
| N vías | TAG \| CONJUNTO \| BYTE; N comparadores; compromiso; más de 8 vías casi no mejora |
| Hit | elegir línea o conjunto con el índice → comparar TAG con el/los tag(s) guardados → coincide y válida = hit |
| Sustitución | solo N vías y totalmente asociativa. LRU (bit de uso), FIFO (puntero circular), LFU (contadores), random (pseudoaleatorio) |
| Write-through | escribe caché **y** memoria; memoria siempre al día; bus en cada escritura (solo el dato) |
| Write-back | escribe solo caché; dirty bit; al reemplazar un bloque sucio se escribe el **bloque entero**; más rápido, coherencia más difícil |
| Coherencia | pérdida de sincronismo caché–memoria. DMA + WT: invalidar (bus snooping). DMA + WB: si lee, frenar DMA y volcar la línea; si escribe, invalidar. Multiprocesador + WB: el bloque en varias cachés; no alcanza con mirar el bus de memoria |
| Memoria virtual | parte del espacio virtual en disco; el SO pagina; el hardware traduce virtual → física |

# Para practicar {#practica}

Primero intentá cada una sola, después mirá el resultado. Todos los resultados numéricos se comprobaron con el simulador (ver Fuentes). Las respuestas de teoría completas están en el *Banco de preguntas teóricas*.

| # | Consigna (resumida) | Origen | Resultado |
|---:|---|---|---|
| 1 | CPU de 16 bits, memoria de 64 KB, caché de 32 KB de 2 vías, bloques de 16 B: campos | Examen 07/2016 P4 | TAG 2 \| CONJ 10 \| BYTE 4 |
| 2 | Direcciones de 20 bits, caché de 4 KB, líneas de 256 B, 4 vías | Examen 12/2017 P3 | TAG 10 \| CONJ 2 \| BYTE 8 |
| 3 | 8086, caché de 64 KB, 1024 conjuntos, 4 vías | Examen 07/2019 P4 | línea 16 B; TAG 6 \| CONJ 10 \| BYTE 4 |
| 4 | Memoria de 64 KB, caché directa de 4 KB, líneas de 16 B | Examen 02/2026 P4b | TAG 4 \| LÍNEA 8 \| BYTE 4 |
| 5 | RAM de 2 GB, caché de 256 KB, líneas de 32 B: directa, totalmente asociativa, 2 vías | Examen 07/2026 P3 | 31 bits: 13\|13\|5; 26\|5; 14\|12\|5 |
| 6 | Caché de 64 KB, CPU de 32 bits que accede a nivel de **palabras**, bloques de 128 B: directa, 8 vías, totalmente asociativa | Examen 07/2025 P4 | 18\|9\|5; 21\|6\|5; 27\|5 (campo de palabra de 5 bits) |
| 7 | 512 conjuntos, TAG de 16 bits, 128 B por miss, cada línea del conjunto con 25 % de ser reemplazada: dirección, capacidad, correspondencia | Examen 12/2022 P3 | 4 vías; 32 bits; 256 KB |
| 8 | Direcciones de 36 bits, 4 vías, TAG de 21 bits, 2048 conjuntos: capacidad, línea; conjunto, tag y byte de `0xCA1BB827F` | Segundo parcial 25/11/2026 P3 | línea 16 B, 128 KB; conjunto `0x27`, tag `0x194377`, byte `0xF` (resultado propio) |
| 9 | Caché directa de 16 KB, líneas de 32 B, CPU de 32 bits; tiene `0x4C3D2E1F`: una dirección que dé hit y otra que lo reemplace | Examen 12/2016 P3 | 18\|9\|5. Hit: cualquiera de `0x4C3D2E00`–`0x4C3D2E1F`. Reemplazo: misma línea y otro TAG, p. ej. `0x5C3D2E1F` |
| 10 | 32 líneas de 64 B, 2 vías, memoria de 1 MB: hit rate de `0xC34A6`, `0xC38AB`, `0xC3480` | Examen 02/2018 P4 | miss, miss, hit → **1/3** |
| 11 | 16 MB, 32 líneas de 128 B, 4 vías, vacía: `LOAD 0xA64CDE`, `LOAD 0xA64CFE`, `MUL`, `LOAD 0xA646FE`, `MUL` | Examen 02/2022 P1 | miss, hit, miss → **1/3** (las MUL no acceden a memoria) |
| 12 | Caché totalmente asociativa de 16 líneas de 8 B; `short B[8][8]` por columnas y por filas | Examen 07/2017 P4 | **75 %** en los dos casos (la matriz entera entra en la caché) |
| 13 | `short mem[1024]` recorrido en orden; caché 1 totalmente asociativa de 2048 líneas de 8 B; caché 2 directa de 32 líneas de 128 B | Examen 12/2023 P3b | 75 % frente a 63/64 ≈ 98,4 %: gana la **2** (línea más larga) |
| 14 | Caché de 1 KB, 16 líneas, N vías, FIFO, direcciones de 16 bits; arreglo de shorts desde 0: campos y primer índice que reemplaza | Examen 12/2024 P4 | BYTE 6, CONJ 4 − log2 N, TAG 6 + log2 N; primer reemplazo en **i = 512** (cualquier N) |
| 15 | Matriz de 1024 × 100 shorts, caché de 1 KB: ¿qué recorrido aprovecha mejor la localidad espacial? | Segundo parcial 2021 P2 | por **filas** (el orden en que está guardada) |
| 16 | Proceso completo de una lectura en una caché de 2 vías con write-back | Segundo parcial 2024 P3 | §[Lectura completa](#lectura-completa) |
| 17 | Teoría: localidad, términos, tres correspondencias, sustitución, escritura, coherencia | Práctico 11, preguntas (a)–(d); Taller 11 Ej. 1 | capítulos 2 a 10 |

: Lista para practicar. Las filas 1 a 7 y 9 a 14 son de exámenes con solución oficial y el resultado coincide con ella (en la 7 y la 14 la solución oficial tiene erratas menores, señaladas en el Banco de preguntas).

# Fuentes {#fuentes}

## Fuentes citadas

| Clave | Fuente | Dónde está |
|---|---|---|
| N19 | Notas de Teórico, *Jerarquía de Memoria*, versión 4.5 (2026), 18 págs. Se cita la página del PDF | `Material_Curso/Temario/13_Jerarquia_de_Memoria/Notas_19_Jerarquia_de_Memoria_2026_v4.5.pdf` |
| C22 | Teórico 2022, clase 20, *Rendimiento y optimización II (Jerarquía de memoria)*, OpenFING; transcripción automática. Se cita la marca de tiempo | `Material_Curso/OpenFING/Teorico_2022/2022_clase_20_jerarquia_de_memoria.md` |
| C14 | Teórico 2014, clase 24, *Jerarquía de memoria*, OpenFING; transcripción automática de baja calidad (se usó solo donde se entiende) | `Material_Curso/OpenFING/Teorico_2014/2014_clase_24_jerarquia_de_memoria.md` |
| OF-P11 2020 | Práctico 2020, Práctico 11 Ej. 5, OpenFING | `Material_Curso/OpenFING/Practico_2020/2020_practico_11_ej05.md` |
| PP11 | Presentación del Práctico 11 (diapositivas) | `Material_Curso/Temario/13_Jerarquia_de_Memoria/presentacion-practico11.pdf` |
| — | Práctico 11 (edición 2026) y Taller 11 (curso 2026) | misma carpeta: `Practico11_2026.pdf`, `taller11.pdf` |
| Stallings | W. Stallings, *Computer Organization and Architecture*, 8.ª ed., 2010, cap. 4 *Cache Memory* (§4.1 y §4.3) y §17.3. Páginas impresas | `Material_Curso/Bibliografia/` |
| Mano | M. Morris Mano, *Computer System Architecture*, 3.ª ed., cap. 12 *Memory Organization* (§12-4 a §12-6). Páginas impresas | `Material_Curso/Bibliografia/` |
| CSAPP | R. Bryant y D. O'Hallaron, *Computer Systems: A Programmer's Perspective*, 3.ª ed., 2016, cap. 6 (§6.2 a §6.4). Páginas impresas | `Material_Curso/Bibliografia/` |
| Exámenes y parciales | letras y soluciones oficiales 2012–2026 | `Material_Curso/Pruebas_anteriores/`; preguntas reunidas en el *Banco de preguntas teóricas* (`Material_Estudio_Preguntas/`) |

: Hennessy y Patterson no se usó: es apoyo complementario fuera de la bibliografía básica del programa.

## Discrepancias registradas

| Tema | Una fuente dice | Otra dice | Se adopta |
|---|---|---|---|
| Invalidar una línea por snooping | C22 02:06: "pone en 1 el dirty bit" | N19 p. 18: "invalidando la entrada"; C14: "inhabilita la línea" | **invalidar** (bit de válido en 0) |
| Tiempo de acceso de los registros | C22 00:10: "del orden de los 10 ns" | N19 p. 2: ≈ 1 ns | N19 |
| Ubicación de la L3 | C22 00:20: "fuera, en la motherboard" | N19 p. 10: compartida entre núcleos; Stallings p. 140: la mayoría la tienen en el chip | N19 |
| Bit de LRU en 2 vías | N19 p. 17: un bit **por línea** | solución oficial Ex. 07/2015: un bit **por conjunto** | equivalentes: con 2 vías, un bit por conjunto alcanza para saber cuál se usó último; los bits por línea de la Nota (y el USE bit de Stallings) se actualizan de a pares |
| Tamaño del entero en el Práctico 11 Ej. 5 | OF-P11 2020: 4 bytes → 7/8 | letra 2026: 16 bits → 15/16 | la letra 2026 |
| Bit de válido | N19 no lo nombra | Mano §12-5; solución oficial Ex. 02/2026 P4a | se incluye: el hit exige línea válida |

## Cómo se verificó

- Todas las particiones de dirección, trazas de hit/miss, hit rates de recorridos, primer reemplazo y tiempos promedio de estas notas se comprobaron con un simulador de caché propio (directa, N vías y totalmente asociativa; LRU y FIFO; las escrituras traen el bloque si fallan): `Material_Estudio_Guias/Jerarquia_de_Memoria/verificacion/verificar.py`, 66 comprobaciones sin fallos.
- Las respuestas de teoría siguen la Nota 19 y las soluciones oficiales; lo que agregan las clases y los libros está marcado en recuadros con su fuente.
- "Resolución propia" marca los ejercicios sin solución oficial en el repositorio (Práctico 11, Taller 11, Segundo parcial 2026).
