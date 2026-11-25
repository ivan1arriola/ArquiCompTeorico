# Casos de Prueba — Lab 1 (MOAB)

Inventario de los **7 archivos de prueba** presentes en [`Laboratorio1/Lab1_ArquitecturaDeComputadoras2023/casos de prueba/`](../Lab1_ArquitecturaDeComputadoras2023/casos%20de%20prueba/), agregados en el commit `666ec40` (`2023-11-02 03:22:00 -0300`).

---

## Resumen de la suite de pruebas

| Archivo | Comandos ejercitados | Qué verifica |
|---|---|---|
| `test_altura.txt` | `1` (cambio modo), `2` (agregar), `3` (altura), `255` | Alturas `0` (árboles vacíos), `1` (1 nodo), `5` (estático desbalanceado) y `6` (dinámico). |
| `test_errores.txt` | `1`, `5`, `6`, `244`, `-5`, `255` | Códigos de bitácora `2` (parámetro inválido) y `1` (comando inválido); `Puerto 21` vacío. |
| `test_imprimir.txt` | `1`, `2`, `5` (orden `0` y `1`), `255` | Impresión in-order ascendente (`0`) y descendente (`1`), árboles vacíos, 1 nodo y múltiples nodos en ambos modos. *(Es el `.ports` activo en la versión final de `obligatorio.asm`)*. |
| `test_memoria.txt` | `1`, `2` (positivos y negativos), `6` (`N=0,1,10`), `255` | Volcado de memoria crudo en modo estático (2 B/nodo) y dinámico (6 B/nodo), verificando `-32768` (`0x8000` = `VACIO`). |
| `test_modo_dinámico_agregar_nodo .txt` | `1` (modo 1), `2`, `6` (`N=10`), `255` | Enlaces `[valor, ref_izq, ref_der]` en modo dinámico (incluyendo negativos `-5, -4`). *(Nota: el nombre original del archivo tiene un espacio antes de `.txt`)*. |
| `test_modo_estático_agregar_nodo.txt` | `1` (modo 0), `2` (con duplicado `5` y cadena creciente `7..18`), `255` | Código `8` (`CODIGO_NODO_YA_EXISTE` en el segundo `5`) y código `4` (`CODIGO_ESCRIBIR_FUERA_DE_AREA` al llegar a `17` y `18` porque `2^11` excede `AREA_MEMORIA = 4096` bytes). |
| `test_suma.txt` | `1`, `2`, `4` (suma), `255` | Suma total en estático (`100+200+50+30+150 = 530`) y en dinámico (`102+202+52+32+152 = 540`). |

---

## Verificación destacada: `test_modo_estático_agregar_nodo.txt` y cálculo de profundidad

En `test_modo_estático_agregar_nodo.txt`:
- Se inserta raíz `5` (offset `0`), `-1` (izq `2`), duplicado `5` → `Puerto 22` registra `64,2,5,8` (`CODIGO_NODO_YA_EXISTE`).
- Luego se insertan valores estrictamente crecientes `7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18` que van siempre por el hijo derecho (`2*si + 4`):
  - `7` → `4`, `8` → `12`, `9` → `28`, `10` → `60`, `11` → `124`, `12` → `252`, `13` → `508`, `14` → `1020`, `15` → `2044`, `16` → `4092` (último slot válido `< 4096`).
  - `17` → `2*4092 + 4 = 8188 >= 4096` → error `4` (`CODIGO_ESCRIBIR_FUERA_DE_AREA`).
  - `18` → también error `4`.
- Esto demuestra en la práctica por qué la altura máxima de un ABB estático degenerado a lista en 2048 palabras es `11` niveles (`5` en nivel 1 hasta `16` en nivel 11).

## Verificación destacada: `test_memoria.txt` en modo dinámico

Secuencia insertada en modo dinámico (`1,1`): `5`, `-4`, `-10`, `-80`, `60`.
Salida esperada en `Puerto 21` (primeros 10 nodos = 30 palabras):
- Nodo `0`: `5, 1, 4` (`izq` = nodo 1, `der` = nodo 4)
- Nodo `1`: `-4, 2, -32768` (`izq` = nodo 2, `der` = `VACIO`)
- Nodo `2`: `-10, 3, -32768` (`izq` = nodo 3, `der` = `VACIO`)
- Nodo `3`: `-80, -32768, -32768` (hoja)
- Nodo `4`: `60, -32768, -32768` (hoja)
- Nodos `5..9`: todo `-32768` (`0x8000`).
