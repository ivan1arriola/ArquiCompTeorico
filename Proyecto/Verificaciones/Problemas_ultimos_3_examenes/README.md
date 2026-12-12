# Verificación de los problemas resueltos de los exámenes 15/12/2025, 11/02/2026 y 23/07/2026

Pruebas del documento [Material_Estudio_Problemas/](../../../Material_Estudio_Problemas/).
Requisitos: gcc, `nasm` (apt) y `unicorn` (pip). Los `.py` se corren desde esta carpeta.

| Problema | Archivos | Cómo correr | Resultado |
|---|---|---|---|
| 12/2025 P1 ROM Hamming | `rom_hamming.c`, `prueba_rom.c` | `gcc -O2 prueba_rom.c && ./a.out` | `errores=0` |
| 12/2025 P2 velocidad crucero | `crucero.c`, `sim_crucero.c` | `gcc sim_crucero.c && ./a.out` | todas las pruebas OK |
| 02/2026 P1 receptor (8086) | `receptor.asm`, `prueba_receptor.py` | `python3 prueba_receptor.py receptor.asm` | 100 escenarios OK |
| 02/2026 P2 cumpleDef | `cumple.asm`, `cumple_oficial.asm`, `prueba_cumple.py` | `python3 prueba_cumple.py cumple.asm` | 300 árboles OK; consumo 4(N+1) |
| 07/2026 P1 expendedora | `expendedora.c.md` (código del doc. V6 01) | `../V6_01_ES_Interrupciones/verif_01.c` | OK |
| 07/2026 P2 imágenes | `img.asm`, `img_oficial.asm`, `img_of2.asm`, `prueba_img.py` | `python3 prueba_img.py img.asm` | 200/200 OK (oficial: 200/200 fallan; con JNE→JE: 189/200 fallan) |

`asm8086.py` traduce la sintaxis MASM del curso a NASM (`bits 16`) y ensambla; los `.py` ejecutan el binario en Unicorn en modo real, emulando `INT`/`IRET` con la tabla de vectores e `IN`/`OUT` con ganchos.
