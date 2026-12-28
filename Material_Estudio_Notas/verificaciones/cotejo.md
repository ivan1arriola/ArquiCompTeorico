# Cotejo palabra por palabra contra los PDF originales

Se alinea el texto del PDF (sin encabezado ni pie, y sin lo que quedó dentro de un recorte de figura) con el del Markdown, comparando solo letras y dígitos. *Faltan*: caracteres del PDF que no están en el Markdown. *Sobran*: caracteres del Markdown que no están en el PDF. Los tramos que solo cambiaron de lugar no se cuentan.

| Nota | Caracteres en el PDF | Faltan | Sobran |
|---|---:|---:|---:|
| 01 | 6101 | 3 | 3 |
| 02 | 17874 | 1 | 1 |
| 03 | 25064 | 68 | 68 |
| 04 | 12673 | 0 | 0 |
| 05 | 20888 | 0 | 0 |
| 06 | 12704 | 0 | 0 |
| 07 | 10866 | 0 | 0 |
| 08 | 6117 | 0 | 0 |
| 09 | 18046 | 0 | 0 |
| 10 | 5591 | 0 | 0 |
| 11 | 11872 | 0 | 0 |
| 12 | 6151 | 0 | 0 |
| 13 | 12681 | 0 | 0 |
| 14 | 22195 | 0 | 0 |
| X86-0 | 16578 | 3 | 3 |
| X86-1 | 9432 | 0 | 0 |
| X86-2 | 8530 | 0 | 0 |
| X86-3 | 5397 | 0 | 0 |
| 15 | 26054 | 0 | 0 |
| 16 | 34762 | 0 | 0 |
| 19 | 23346 | 0 | 0 |
| 18 | 19777 | 0 | 0 |
| SUP | 3787 | 0 | 0 |

## Nota 01

- falta: …31010001101b **[a2f]** 653101035los…
- sobra: …161151602607 **[af2]** casobconvers…

## Nota 02

- falta: …corregirese2 **[d]** porejemplopa…
- sobra: …ancorregires **[d]** e2porejemplo…

## Nota 03

- falta: …acióndecimal **[12345000100100011010001011100123451234500010010001101000101110012345]** 362represent…
- sobra: …codificación **[12345000100100011010001011100123450001001000110100010111001234512345]** elnibblemása…

## Nota X86-0

- falta: …altonosejnbe **[op1]** jumpnotbelow…
- sobra: …selsaltonose **[op1]** jnbejumpnotb…
