
#set page(paper: "a4", margin: (x: 20mm, top: 22mm, bottom: 22mm),
  footer: context [#set text(size: 8.5pt, fill: rgb("#5d6879"));Sistemas de numeración · Aprender #h(1fr) #counter(page).display()])
#set text(font: ("Source Serif 4", "DejaVu Serif"), size: 11pt, lang: "es", fill: rgb("#1b2333"))
#set par(justify: false, leading: 0.72em, spacing: 1.05em)
#set footnote.entry(separator: line(length: 25%, stroke: 0.4pt + luma(160)), gap: 0.5em)
#show footnote.entry: set text(size: 8.5pt)
#let cod(t) = text(font: ("JetBrains Mono", "DejaVu Sans Mono"), size: 0.88em, fill: rgb("#163f73"))[#t]
#let h1(c) = { pagebreak(weak: true); block(width: 100%, inset: (bottom: 6pt), stroke: (bottom: 2pt + rgb("#1f5fa8")), text(size: 22pt, weight: "bold", fill: rgb("#163f73"))[#c]); v(0.6em) }
#let h2(c) = { v(1.1em, weak: true); block(breakable: false, sticky: true, text(size: 14pt, weight: "bold", fill: rgb("#163f73"))[#c]); v(0.2em) }
#let h3(c) = { v(0.8em, weak: true); block(sticky: true, text(size: 12pt, weight: "bold")[#c]) }
#let caja(borde, fondo, icono, rotulo, cuerpo) = block(width: 100%, breakable: false, above: 1em, below: 1em,
  fill: rgb(fondo), stroke: (left: 3pt + rgb(borde)), inset: (x: 10pt, y: 8pt), radius: (right: 3pt))[
  #text(weight: "bold", fill: rgb(borde), size: 9.5pt)[#icono #upper(rotulo)] \
  #cuerpo]
#let pie-figura(c) = align(center, text(size: 9.5pt, style: "italic", fill: rgb("#5d6879"))[Figura. #c])
#let bloque-cuenta(t) = block(width: 100%, breakable: false, fill: rgb("#f6f7f9"), inset: 9pt, radius: 3pt, above: 1em, below: 1em,
  text(font: ("JetBrains Mono", "DejaVu Sans Mono"), size: 9.4pt, fill: rgb("#1b2333"), raw(t, block: true)))
#let figure-tabla(al, cab, ..filas) = block(breakable: false, above: 1em, below: 1em, table(columns: al.len(),
  align: (c, y) => al.at(c), stroke: (x, y) => (bottom: 0.4pt + rgb("#c9d3e0")), fill: (x, y) => if y == 0 { rgb("#e8f0fa") },
  inset: (x: 7pt, y: 6pt), ..cab, ..filas.pos()))
#let nodo(t, c) = rect(fill: rgb(c), stroke: 1pt + rgb("#1f5fa8"), radius: 4pt, inset: 7pt, width: 100%)[#align(center, text(size: 9.5pt)[#t])]
#let diagrama-ruido() = block(breakable: false, above: 1em, below: 0.6em, grid(columns: (1.2fr, 14pt, 1fr, 14pt, 1.3fr), row-gutter: 8pt, align: horizon + center,
  grid.cell(rowspan: 2, nodo("Dígito = magnitud física", "#e8f0fa")), grid.cell(rowspan: 2)[→], nodo("Decimal: 10 niveles", "#fcf3e3"), [→], nodo("El ruido confunde niveles cercanos", "#fcecea"),
  nodo("Binario: 2 niveles", "#e9f5ee"), [→], nodo("Dos estados fáciles de distinguir", "#e9f5ee")))
#let cap(c) = c

#h1[Capítulo 1 · Qué es una base]
#h2[Valor, numeral y patrón de bits]
Antes de convertir nada conviene separar tres ideas que se confunden fácil. El #strong[valor] es la cantidad: cuántas manzanas hay. El #strong[numeral] es la tira de dígitos con que escribís ese valor en una base. El #strong[patrón de bits] es una tira de ceros y unos de largo fijo, guardada en una máquina.

Un ejemplo de la clase: 14 manzanas son lo mismo que #cod("1110₂") manzanas o #cod("E₁₆") manzanas. Es un solo valor con tres numerales distintos.#footnote[Clase 02 (2014) p005 #cod("00:20:24").]

#caja("#2e7d4f", "#e9f5ee", "❝", "El docente")["la expresión de un número no cambia su cualidad, no cambia su cantidad" — Clase 02 (2014)#footnote[Clase 02 (2014) p005 #cod("00:20:24").]]
#figure-tabla((left, left, left), ([#strong[Término]], [#strong[Qué es]], [#strong[Ejemplo]],),
  [Valor], [La cantidad], [14 manzanas],
  [Numeral], [La escritura del valor en una base], [#cod("14"), #cod("1110₂") y #cod("E₁₆"): el mismo valor],
  [Patrón de bits], [Tira de bits de largo fijo en la máquina], [#cod("0x8000"): 16 bits con el bit 15 en 1 y los otros en 0])
Hay una diferencia que vas a necesitar más adelante. En un numeral, los ceros a la izquierda no cambian el valor: #cod("00001110₂") y #cod("1110₂") valen 14. En un patrón de largo fijo no se pueden quitar, porque el largo es parte del dato.#footnote[Clase 02 (2014) p006 #cod("00:25:26") y p008 #cod("00:35:28"); #cod("ASM"), línea 10 (#cod("0x8000")).]

#caja("#b3261e", "#fcecea", "!", "Ojo")[creer que los ceros a la izquierda "cuentan" en un numeral. En numeración no son significativos; en representación de datos sí (módulo 03).#footnote[Clase 02 (2014) p006 #cod("00:25:26"): "los sistemas de numeración, los ceros a la izquierda, son no significativos"; p008 #cod("00:35:28"): "No vale para los códigos binarios".]]
Todos los ejercicios de conversión de este módulo son sobre numerales.

#h2[Cada posición tiene un peso]
Empecemos por algo que ya sabés leer: el número #cod("123"). Cada dígito pesa según el lugar que ocupa, y #cod("123") vale #cod("1·10² + 2·10¹ + 3·10⁰ = 100 + 20 + 3"). Lo único especial del 10 es que es la base elegida.

#caja("#2e7d4f", "#e9f5ee", "❝", "El docente")["en función de la posición que ocupa cada uno de los dígitos va a tener un cierto peso en la conformación del número que expresa" — Clase 02 (2022)#footnote[Clase 02 (2022) p001 #cod("00:00:01"). La suma #cod("100 + 20 + 3 = 123") se cierra en p002 #cod("00:05:02").]]
Si cambiás la base 10 por la 2, el mecanismo es el mismo. Los pesos son potencias de la base, crecen hacia la izquierda y, pasada la coma, siguen con exponentes negativos: #cod("2⁻¹ = 1/2"), #cod("2⁻² = 1/4").

Veámoslo con #cod("1011,11₂"), el ejemplo de las Notas. La coma separa la posición 0 de la posición −1.

#image("ilu1.svg", width: 100%)
#v(-0.4em)
#pie-figura[pesos posicionales de #cod("1011,11₂"), posición por posición]
La suma de los aportes es #cod("8 + 2 + 1 + 1/2 + 1/4 = 47/4 = 11,75").#footnote[#cod("NOTAS") pág. 3 (#cod("1011,11₂ = 11,75")); Clase 02 (2022) p001–p002 (#cod("123")).]

Esta propiedad distingue a los sistemas #emph[con base] de otros sistemas posicionales. El sistema romano usa símbolos con valor propio y reglas de suma y de resta (#cod("XIV") es 10 más (5 − 1) \= 14), pero no es un sistema de base. En un sistema de base, #cod("14") y #cod("41") usan los mismos dos símbolos y significan cosas distintas solo porque el orden importa, y el valor de cada símbolo lo fija la potencia de la base de su posición.#footnote[#cod("NOTAS") págs. 2–3; Clase 02 (2014) p003 #cod("00:10:21"), donde el docente dice que el romano "como base no funciona".]

#caja("#1f5fa8", "#e8f0fa", "★", "Idea clave")[en un sistema con base, cada dígito es el coeficiente de una potencia de la base. Convertir de una base a otra es reescribir el mismo polinomio con otra base.]
#h2[El polinomio característico]
Un número escrito en base #cod("b") es un polinomio: los coeficientes son los dígitos y la variable es la base. El dígito de más a la derecha de la parte entera multiplica a #cod("b⁰ = 1"), el siguiente a #cod("b¹"), y así hacia la izquierda. A la derecha de la coma los exponentes son negativos.

#bloque-cuenta("N = aₙ·bⁿ + … + a₁·b¹ + a₀·b⁰ + a₋₁·b⁻¹ + a₋₂·b⁻² + …

  aᵢ = símbolo del sistema, llamado dígito       0 ≤ aᵢ < b
  b  = base = cantidad de símbolos del sistema

Forma habitual (se omiten las potencias y se separa con coma o punto):
N = aₙ aₙ₋₁ … a₀ , a₋₁ a₋₂ … a₋ₚ")
Escribir #cod("1101") en vez de #cod("1·2³ + 1·2² + 0·2¹ + 1·2⁰") es una abreviatura: lo que realmente se escribe es la lista de coeficientes, y por eso la posición lo es todo.#footnote[#cod("NOTAS") pág. 2 (secciones 1.2 y 1.3). La fuente escribe la condición como "b \> aᵢ ≥ 0".]

La condición #cod("0 ≤ aᵢ < b") sale de que el sistema tiene exactamente #cod("b") símbolos y cada uno representa un entero menor que la base. Dicho con las palabras del Práctico 0 de 2020, los #cod("aᵢ") "son los dígitos del sistema y se cumple que los dígitos siempre son menores que la base y siempre son mayor o igual que cero".#footnote[Práctico 0, Ej. 4, OpenFING (2020), #cod("OF20") p001 #cod("00:00:01").]

#caja("#1d7f99", "#e6f4f8", "+", "Para profundizar")[si un coeficiente pudiera valer #cod("b") o más, ese exceso se podría reescribir como una unidad de la potencia siguiente, y la representación dejaría de ser única.#footnote[Interpretación del módulo a partir del polinomio de #cod("NOTAS") pág. 2; no es una frase de las fuentes.]]
#h2[La base se escribe 10]
En cualquier sistema, la base misma se escribe #cod("10"). La razón es el polinomio: #cod("10") es "1 por la base elevado a la 1 más 0 por la base elevado a 0". En hexadecimal, #cod("16 = 1·16¹ + 0·16⁰ = 10₁₆").

#caja("#2e7d4f", "#e9f5ee", "❝", "El docente")["la expresión de la base en cualquier sistema de numeración es 10" — Práctico 0, Ej. 4, OpenFING (2020)#footnote[#cod("OF20") p008 #cod("00:35:14").]]
Esto tiene una consecuencia práctica que se usa en el capítulo 8. Multiplicar por la base agrega un cero a la derecha, igual que multiplicar por #cod("10") agrega un cero en decimal. Con una coma, la corre un lugar a la derecha.#footnote[#cod("OF20") p008 #cod("00:35:14"); #cod("NOTAS") pág. 3.]

#h2[Los cuatro sistemas del curso]
El curso trabaja con cuatro bases. La decimal es la de la vida cotidiana. La binaria es la que usa la máquina. La octal y la hexadecimal existen para escribir números binarios de forma compacta (capítulo 7).

Como un texto como #cod("101") puede ser un número en cualquiera de las cuatro, la base se indica con un subíndice. Para las bases 2, 8 y 16 hay además sufijos y prefijos habituales. Si no se aclara nada, se asume base 10.#footnote[#cod("NOTAS") pág. 3; #cod("PRES25") págs. 3–7; Clase 02 (2022) p003 #cod("00:10:05") ("asumimos siempre que es la base 10").]

#figure-tabla((left, left, left, left), ([#strong[Sistema]], [#strong[Base]], [#strong[Símbolos]], [#strong[Notación]],),
  [Decimal], [10], [0 a 9], [Sin indicación se asume base 10],
  [Binario], [2], [0 y 1 (#strong[bit])], [Subíndice, o sufijo #cod("b") (#cod("1101b"))],
  [Octal], [8], [0 a 7], [Subíndice, o sufijo #cod("o") o #cod("q")],
  [Hexadecimal], [16], [0 a 9 y A, B, C, D, E, F], [Subíndice, sufijo #cod("h") (#cod("A2Fh")) o prefijo #cod("0x") (#cod("0xA2F"))])
Para ver cómo se llenan los símbolos de una base, nada mejor que contar. Al agotar los dígitos se agrega una posición: por eso después del #cod("7") en octal viene el #cod("10"), después del #cod("1") en binario viene el #cod("10"), y después del #cod("2") en base 3 también.#footnote[#cod("PRES25") págs. 4–7, una fila por diapositiva.]

#figure-tabla((left, left, left, left, left, left, left, left, left, left, left, left), ([#strong[Base 10]], [#strong[0]], [#strong[1]], [#strong[2]], [#strong[3]], [#strong[4]], [#strong[5]], [#strong[6]], [#strong[7]], [#strong[8]], [#strong[9]], [#strong[10]],),
  [Base 8], [0], [1], [2], [3], [4], [5], [6], [7], [10], [11], [12],
  [Base 3], [0], [1], [2], [10], [11], [12], [20], [21], [22], [100], [101],
  [Base 2], [0], [1], [10], [11], [100], [101], [110], [111], [1000], [1001], [1010])
En hexadecimal, #cod("A") vale 10 y #cod("F") vale 15. Antes de evaluar un polinomio con letras, hay que pasar cada letra a su valor.

#h2[Por qué las computadoras son binarias]
La razón no es matemática sino física. Para construir una máquina hay que asociar cada símbolo con una magnitud física, una corriente o un voltaje. Con dígitos decimales habría que distinguir diez niveles de esa magnitud; con dígitos binarios, solo dos.

Como el mundo físico "no es perfecto", hay ruido, inducciones y atenuaciones que deforman la señal. Confundir dos de diez niveles cercanos es mucho más fácil que confundir "prendido" con "apagado". Las máquinas decimales, como la ENIAC, eran más difíciles de construir de forma confiable. Las binarias que las sucedieron resultaron más robustas y más fáciles de diseñar.#footnote[Clase 02 (2014) p001–p003 (#cod("00:00:19–00:15:20")) y p002 #cod("00:05:20"); Clase 02 (2022) p002 #cod("00:05:02"). Stallings 8e, sec. 19.4 (PDF 767) dice lo mismo en una línea.]

#diagrama-ruido()
La contracara es que la máquina no usa el sistema al que estamos acostumbrados. De ahí la necesidad de moverse entre bases, que es el tema de los próximos capítulos.

#caja("#6c45a0", "#f1ebf8", "✓", "Control")[¿podés explicar con tus palabras la diferencia entre valor, numeral y patrón de bits, y decir por qué #cod("10") es la base en cualquier sistema?]
