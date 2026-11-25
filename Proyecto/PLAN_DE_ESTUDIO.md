# Plan de Estudio — Arquitectura de Computadoras

Este plan está dividido en dos horizontes:
1. **Horizonte A (Inmediato):** Preparación enfocada para el **Segundo Parcial (25/11/2026, 13:00–16:00 UY)**.
2. **Horizonte B (Profundo):** Estudio integral desde cero de toda la asignatura hacia el **Examen Final (15/12/2026)**, usando los 16 módulos de [`../Material_Estudio_Personalizado/`](../Material_Estudio_Personalizado/) y el Lab 1 (MOAB) como hilo conductor.

---

## Horizonte A — Repaso táctico para el 2.º Parcial (25/11/2026, 13:00–16:00)

### Reglas clave a tener presentes
- **Sin calculadora**, **con cartilla 8086** (`Material_Curso/Temario/11_Arquitectura_Intel_x86/cartillaIntel.pdf`).
- **No entra:** MAL (Clase 13 (2022)), algoritmo de Tomasulo (foro EVA).
- **Circuitos secuenciales:** entran **solo en modalidad práctica**.

### Orden de revisión recomendado sobre `Guia_Segundo_Parcial_2026/` y `Material_Estudio_Personalizado/`
1. **Revisión de las guías compiladas** ([`Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/`](../Material_Curso/Material_Complementario_No_Oficial/Guia_Segundo_Parcial_2026/)) y sus versiones completas en [`../Material_Estudio_Personalizado/`](../Material_Estudio_Personalizado/):
   - Prioridad 1 (mayor peso práctico de 2.º parcial):
     - `2026_guia_p2_08_microprocesador_8086.pdf` + [`11_Arquitectura_Intel_x86.md`](../Material_Estudio_Personalizado/11_Arquitectura_Intel_x86.md) (modos de direccionamiento, pila, recursión, `CALL`/`RET`, `BP`, strings/árboles, `DIV`/`CWD`).
     - `2026_guia_p2_04_entrada_salida_e_interrupciones.pdf` + [`12_Entrada_Salida_e_Interrupciones.md`](../Material_Estudio_Personalizado/12_Entrada_Salida_e_Interrupciones.md) (E/S programada vs interrupciones vs DMA, cálculo de tasas/máscaras, IVT en 8086, PropelLED).
     - `2026_guia_p2_01_circuitos_secuenciales.pdf` + [`06_Memorias.md`](../Material_Estudio_Personalizado/06_Memorias.md), [`07_Maquinas_De_Estado.md`](../Material_Estudio_Personalizado/07_Maquinas_De_Estado.md), [`08_Circuitos_Secuenciales.md`](../Material_Estudio_Personalizado/08_Circuitos_Secuenciales.md) (solo práctico: tablas de transición, Mealy vs Moore, flip-flops JK/D/T, contadores).
   - Prioridad 2 (rendimiento, caché y arquitectura):
     - `2026_guia_p2_07_jerarquia_de_memoria.pdf` + [`13_Jerarquia_de_Memoria.md`](../Material_Estudio_Personalizado/13_Jerarquia_de_Memoria.md) (mapeo directo / asociativo por conjuntos / totalmente asociativo, bits tag/set/offset, write-through vs write-back, bus snooping, AMAT, ejercicios Taller 11).
     - `2026_guia_p2_05_pipeline.pdf` + [`14_Pipeline.md`](../Material_Estudio_Personalizado/14_Pipeline.md) y `2026_guia_p2_06_superescalares.pdf` + [`15_Superescalares.md`](../Material_Estudio_Personalizado/15_Superescalares.md) (riesgos estructurales, de datos RAW/WAR/WAW, de control, forwarding/stalls, CPI/speedup, emisión múltiple y dependencias en Clase 21 (2022) `2022_clase_21_superescalares.md`).
   - Prioridad 3 (fundamentos teóricos de la segunda mitad):
     - `2026_guia_p2_02_maquina_logica_y_von_neumann.pdf` + [`09_Maquina_Logica_General.md`](../Material_Estudio_Personalizado/09_Maquina_Logica_General.md) y `2026_guia_p2_03_organizacion_de_la_cpu.pdf` + [`10_CPU.md`](../Material_Estudio_Personalizado/10_CPU.md) (ciclo fetch-decode-execute, registros internos, formatos de instrucción; omitir MAL).
2. **Práctica directa con soluciones oficiales recientes** ([`Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/`](../Material_Curso/Pruebas_anteriores/Letras%20y%20soluciones%20-%20Parciales%20Anteriores-20261125/)):
   - `2025/solSegundoParcialAC2025.pdf`, `2024/solSegundoParcialAC2024.pdf`, `solSegundoParcial2022.pdf`, `2024/Taller_Preparación_Segundo_Parcial.pdf`.

---

## Horizonte B — Plan de estudio profundo (desde cero hacia el Examen del 15/12/2026)

| Módulo (`Material_Estudio_Personalizado/`, 1 a 1 con `Temario/`) | Clases y material principal | Conexión práctica con `Laboratorio1/` |
|---|---|---|
| [`00_Introduccion_al_curso.md`](../Material_Estudio_Personalizado/00_Introduccion_al_curso.md) – [`03_Representacion_interna_de_datos.md`](../Material_Estudio_Personalizado/03_Representacion_interna_de_datos.md) | Clases 01–04 (`2022`), Prácticos 0–2, Talleres 0–2 | Complemento a 2 en 16 bits (`0x8000`), endianness |
| [`04_Algebra_de_Boole.md`](../Material_Estudio_Personalizado/04_Algebra_de_Boole.md) – [`08_Circuitos_Secuenciales.md`](../Material_Estudio_Personalizado/08_Circuitos_Secuenciales.md) | Clases 05–11 (`2022`), Prácticos 3–5, Talleres 3–5 | Fundamentos de registros, contadores y control |
| [`09_Maquina_Logica_General.md`](../Material_Estudio_Personalizado/09_Maquina_Logica_General.md) – [`10_CPU.md`](../Material_Estudio_Personalizado/10_CPU.md) | Clases 12–13 (`2022`), Práctico 6, Taller 6 | Ejecución instrucción a instrucción |
| [`11_Arquitectura_Intel_x86.md`](../Material_Estudio_Personalizado/11_Arquitectura_Intel_x86.md) | Clases 14–15 (`2022`), `Notas_8086_Microprocesador_General_2011_v2.2.pdf`, `cartillaIntel.pdf`, Prácticos 7–8 | Análisis completo de `obligatorio.asm` (`ES`, pila, recursión, `FLAGS`) |
| [`12_Entrada_Salida_e_Interrupciones.md`](../Material_Estudio_Personalizado/12_Entrada_Salida_e_Interrupciones.md) | Clases 16–18 (`2022`), `notas-T15`/`T16`, `Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf`, Prácticos 9–10, PropelLED | Puertos `20`, `21`, `22` en MOAB + estudio de `.interrupts` |
| [`13_Jerarquia_de_Memoria.md`](../Material_Estudio_Personalizado/13_Jerarquia_de_Memoria.md) – [`15_Superescalares.md`](../Material_Estudio_Personalizado/15_Superescalares.md) | Clases 19–21 (`2022`), `notas-T19`, `Notas-T18`, `Notas_Superescalares_2025.pdf`, Prácticos 11–12 | Localidad espacial en arreglos estático vs dinámico de MOAB |
| **Integración tipo Examen** | Exámenes `2024`–`2026` en `Material_Curso/Pruebas_anteriores/` | Resolución cronometrada sin calculadora |
