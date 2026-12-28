# Partes VIII a X: hardware, preguntas del banco, catálogo, errores, método y verificación (caps. 57 a 70)
parte('VIII', 'Para el examen: hardware, preguntas y errores', 'El problema de diseñar el controlador de interrupciones, la carga del vector desde E/S, las 8 preguntas del banco con respuesta modelo, el catálogo de problemas anteriores y los errores frecuentes.')

# ---------- 57 ----------
cap(57, 'Diseñar el controlador de interrupciones (19/12/2019 y 20/02/2020)')
p('Tres fuentes F0, F1, F2 con pedidos IR0…IR2, máscara IM0…IM2 (IMi = 0 enmascara), prioridad F0 &gt; F1 &gt; F2. Salidas: INTR hacia la CPU e IA0…IA2 (cuál se atiende) cuando la CPU responde con INTA.')
h3('Paso 1: el pedido efectivo de cada fuente')
raw('<div class="formula">Pi = IMi · IRi &nbsp;&nbsp; (hay pedido y no está enmascarado)</div>')
h3('Paso 2: tabla de verdad reducida (con INTA = 1)')
raw(table(['P0', 'P1', 'P2', 'IA0', 'IA1', 'IA2', 'Por qué'], [
    ['1', 'x', 'x', '1', '0', '0', 'F0 tiene la mayor prioridad: gana siempre que pida'],
    ['0', '1', 'x', '0', '1', '0', 'F1 gana si F0 no pide'],
    ['0', '0', '1', '0', '0', '1', 'F2 solo si ninguna de las otras pide'],
    ['0', '0', '0', '0', '0', '0', 'nadie (INTR = 0, no debería llegar INTA)'],
], 'small'))
p('La "x" significa "no importa": con P0 = 1, el valor de P1 y P2 no cambia la salida. Cada fila de la tabla reducida resume varias filas de la tabla completa de 8 combinaciones.')
h3('Paso 3: leer las expresiones de la tabla')
raw('<pre class="code">INTR = P0 + P1 + P2                      = IM0·IR0 + IM1·IR1 + IM2·IR2\nIA0  = INTA · P0\nIA1  = INTA · P1 · NOT(P0)\nIA2  = INTA · P2 · NOT(P0) · NOT(P1)</pre>')
p('Con Karnaugh de P0, P1, P2 para IA1: los 1 están en P0 = 0, P1 = 1 (dos celdas, P2 indiferente), que se agrupan en P0\'·P1. Para IA2 hay una sola celda: P0\'·P1\'·P2. La restricción de la letra (una sola OR de 3 entradas) se cumple porque NOT(P0) se escribe como un NAND de IM0 e IR0, sin otra OR.')
chunk(31)

# ---------- 58 ----------
cap(58, 'Cargar el vector desde E/S (examen 21/02/2022, pregunta 4)')
p('Un dispositivo entrega, palabra por palabra, el contenido de las 256 entradas del vector (IP y CS de cada una, en orden creciente). Hay que copiarlas a 0000:0000…0000:03FFh por sondeo.')
raw(table(['Iteración', 'BX', 'Palabra leída de DATA', 'Se escribe en', 'Qué es'], [
    ['1', '0000h', '1.ª', '00000h–00001h', 'IP del tipo 0'],
    ['2', '0002h', '2.ª', '00002h–00003h', 'CS del tipo 0'],
    ['3', '0004h', '3.ª', '00004h–00005h', 'IP del tipo 1'],
    ['…', '…', '…', '…', '…'],
    ['37', '0048h', '37.ª', '00048h', 'IP del tipo 18'],
    ['512', '03FEh', '512.ª', '003FEh–003FFh', 'CS del tipo 255'],
    ['fin', '0400h = 1024', '—', '—', 'CMP BX, 1024 / JAE fin: STI'],
], 'small'))
p('Por qué CLI al principio: mientras se carga, una interrupción usaría una entrada a medio escribir. Por qué sondeo del bit 3 de CTRL antes de cada lectura: DATA solo es válido cuando el dispositivo lo indica, y leer DATA baja el bit. El código completo está en el capítulo siguiente.')

# ---------- 59 ----------
cap(59, 'Las 8 preguntas del banco con respuesta modelo')
chunk(32)
h3('Respuestas modelo, desarrolladas')
ej('20/02/2024 P4: varios dispositivos en OR a una entrada por flanco. ¿Qué problema hay y cómo se resuelve?',
   '<p><b>Concepto.</b> Con detección por flanco la CPU solo ve la subida 0 → 1 de INT. Si dos controladores comparten la línea en OR, el segundo pedido llega con la línea ya en 1 y no produce flanco.</p>'
   '<p><b>Problema.</b> Si la rutina atiende al primero y sale con el segundo pendiente, INT queda en 1 y no habrá más flancos: el sistema de interrupciones se bloquea. Atender a todos una vez tampoco alcanza, porque mientras se atiende a uno el otro puede volver a pedir (simulador del cap. 42).</p>'
   '<p><b>Solución (Nota 16).</b> Repetir el recorrido de todos los controladores hasta hacer una pasada completa sin pedidos: así INT estuvo en 0 en algún momento y el próximo pedido genera un flanco.</p>'
   '<p><b>Versión corta.</b> El 2.º pedido no genera flanco; la rutina debe recorrer los controladores hasta una pasada sin pedidos.</p>', 'Pregunta 1')
ej('19/12/2023 P2 (y 21/12/2017 P1, 19/03/2015 P1, 23/12/2011 P2): secuencia de atención de una interrupción en el 8086 con controlador',
   '<ol><li>El controlador de E/S pide (IRQ) al 8259, que activa INTR.</li><li>La CPU termina la instrucción en curso y, si IF = 1, acepta.</li><li>Ciclos INTA: el 8259 pone el tipo n en el bus de datos.</li><li>La CPU apila FLAGS, pone IF = 0 y TF = 0, apila CS e IP.</li><li>Lee IP de 4n y CS de 4n + 2 (salto lejano).</li><li>Ejecuta la rutina, que salva registros, atiende y termina con IRET (saca IP, CS, FLAGS).</li></ol>'
   '<p><b>Error típico.</b> Olvidar el enmascaramiento (IF = 0) o decir que se salvan todos los registros (solo FLAGS, CS e IP). <b>Orden:</b> las soluciones oficiales aceptan apilar antes o después de INTA.</p>', 'Preguntas 2, 5, 6 y 8')
ej('21/02/2022 P4: cargar todo el vector desde un dispositivo de E/S',
   '<p>Ver el cap. 58 (traza) y el código del recuadro de arriba: CLI; ES = 0; BX de 0 a 1024 de 2 en 2; esperar el bit 3 de CTRL; IN AX desde DATA; MOV ES:[BX], AX; STI.</p>', 'Pregunta 3')
ej('19/07/2019 P3: comunicación CPU–controladores y arquitecturas de E/S',
   '<p>La CPU se comunica con un controlador leyendo y escribiendo sus registros (datos, estado, control). Dos arquitecturas: <b>E/S aislada</b> (espacio propio, instrucciones IN/OUT, Intel) y <b>E/S mapeada en memoria</b> (los registros ocupan direcciones de memoria, se accede con load/store; SPARC y la mayoría de los RISC). Se complementa con los 4 tipos de acceso de los registros (cap. 24).</p>', 'Pregunta 4')
ej('29/07/2013 P3: propósito del vector de interrupciones',
   '<p>Es la tabla que asocia cada identificador de interrupción con la dirección de su rutina. En el 8086: 256 entradas de 4 bytes desde la dirección 0 (00000h–003FFh); la entrada n está en 4n (IP) y 4n + 2 (CS). Permite que cada dispositivo tenga su rutina sin que la CPU tenga que buscar quién pidió.</p>', 'Pregunta 7')

# ---------- 60 ----------
cap(60, 'Catálogo histórico de problemas')
raw(table(['Período', 'Qué se pedía', 'Vigencia para 2026'], [
    ['2024 en adelante (curso actual)', 'C con rutinas y estados; a veces compilar una rutina a 8086; dedicada y no dedicada', '<b>Exigible.</b> Es el formato de los exámenes recientes (cap. 48 a 56).'],
    ['2014–2023', 'Mismo formato: C + timers + a veces 8086', 'Exigible: buena práctica.'],
    ['2019–2020, hardware', 'Diseñar el controlador de interrupciones', 'Combina con circuitos (combinatorios y secuenciales): exigible.'],
    ['2012–2013', 'Funciones en 8086 con parámetros en registros o pila; elegir la frecuencia del timer', 'Útil como práctica de 8086.'],
], 'small'))
chunk(33)

# ---------- 61 ----------
cap(61, 'Errores frecuentes: causa, consecuencia y corrección')
raw(table(['Error', 'Causa', 'Consecuencia', 'Mal', 'Bien'], [
    ['Leer dos veces un puerto que se borra', 'pensar el puerto como una variable', 'la segunda lectura da 0', '<code>if (in(B)&amp;1) … else if (in(B)&amp;2)</code>', '<code>b = in(B); if (b&amp;1) … else if (b&amp;2)</code>'],
    ['RET en vez de IRET', 'tratar la rutina como función', 'quedan CS y FLAGS en la pila; IF = 0 para siempre', '<code>RET</code>', '<code>IRET</code> (cap. 40)'],
    ['POP en el mismo orden que PUSH', 'olvidar que la pila es LIFO', 'registros intercambiados', '<code>PUSH AX / PUSH DX … POP AX / POP DX</code>', '<code>… POP DX / POP AX</code>'],
    ['DS: en la rutina', 'creer que DS es el de la rutina', 'lee datos de otro programa', '<code>INC [t]</code>', '<code>INC WORD PTR CS:[t]</code>'],
    ['16 bits para 100 000', 'no calcular el máximo', 'desborda; el plazo nunca llega', '<code>unsigned short</code>', '<code>unsigned long</code>'],
    ['while(1) en no dedicada', 'copiar el main de una dedicada', 'la CPU queda capturada', '<code>while (1);</code>', 'el main retorna'],
    ['Precedencia de &amp;', 'no saber que == va antes', 'condición siempre falsa o verdadera', '<code>x &amp; 1 == 1</code>', '<code>(x &amp; 1) == 1</code>'],
], 'small'))
chunk(34)

# =====================================================================
parte('IX', 'Cómo está hecho este libro', 'Criterios didácticos y de rigor.')

cap(62, 'Oficial y complementario')
raw(table(['Marca en el libro', 'Significa'], [
    ['"Nota 15", "Nota 16"', 'Contenido oficial del curso: es lo que se evalúa.'],
    ['"solución oficial", "examen dd/mm/aaaa"', 'Letras y soluciones publicadas por el curso. Si tienen erratas, se muestran corregidas y la errata se lista aparte.'],
    ['Recuadro "De la guía de examen"', 'La guía corregida y verificada (versión PDF, 15/12/2026).'],
    ['Simuladores', 'Complemento didáctico: reproducen el comportamiento del 8086, con direcciones ilustrativas.'],
    ['"Intel 8086 User\'s Manual"', 'Complemento: precisa detalles (orden INTA → apilar, TF) que la Nota no fija.'],
], 'small'))
cap(63, 'Progresión: nada se usa antes de explicarse')
p('El orden es: datos y registros (I), unidades (II), E/S (III), interrupciones (IV), rutinas (V), temas finos y traducción (VI), ejercicios (VII), examen (VIII). Cada ejercicio de la parte VII usa solo lo de las partes anteriores, y cada paso del método remite al capítulo donde se explica.')
cap(64, 'Cada bloque de código se explica')
p('Todo código tiene un comentario por línea o por bloque, y los cálculos van en recuadros aparte. Criterio: si un bloque no se puede explicar entero, no está listo para el examen.')
cap(65, 'Diagramas rotulados')
p('Los diagramas (bus, controlador, pila, vector, ciclo, OR cableado, FF, tramas, cartel) tienen rótulos en todos sus elementos y vienen antes del texto que los explica.')
cap(66, 'Fuentes')
chunk(35)
cap(67, 'Correcciones a soluciones oficiales')
p('Ninguna solución oficial se corrige en silencio: cada ejercicio lista sus erratas en un recuadro "Erratas de la solución oficial" (crucero, receptor, SnackArk, balanza, carteLED, DMA y la etiqueta de 21/02/2022).')

# =====================================================================
parte('X', 'Entrega, verificación y prueba final', '')
cap(68, 'Cómo usar este libro')
ul(['En línea: GitHub Pages del repositorio (carpeta <code>docs/</code>).',
    'Sin conexión: el archivo <code>docs/es-interrupciones/index.html</code> es autocontenido (no descarga nada); se abre con doble clic.',
    'Para imprimir: la versión PDF de la guía corregida está en <code>Material_Estudio_Guias/Entrada_Salida/</code>.',
    'El índice de la izquierda se filtra escribiendo en "Buscar en el índice".'])
cap(69, 'Verificación técnica')
raw(table(['Qué', 'Cómo se verificó'], [
    ['Código C de los ejercicios', 'Compilado con gcc y funciones in/out simuladas; la balanza además se probó con una trama real.'],
    ['Simulador de pila', 'Cada escenario se recorre completo; SP, FLAGS, CS:IP y la memoria coinciden con el comportamiento documentado del 8086 (PUSH SP−2, IRET saca IP, CS, FLAGS).'],
    ['Cálculos de tics, 4n y CS:IP', 'Recalculados (calculadoras de los caps. 14 y 37).'],
    ['Contenido', 'Contrastado con Notas 15 y 16, prácticos 9 y 10, talleres y soluciones oficiales.'],
], 'small'))
cap(70, 'Prueba final: 21 cosas que tenés que poder hacer')
raw(table(['#', 'Habilidad', 'Dónde'], [
    ['1', 'Convertir entre decimal, hexadecimal y binario, con y sin signo', 'cap. 3'],
    ['2', 'Decir qué hace cada instrucción y qué banderas cambia', 'caps. 5 y 6'],
    ['3', 'Calcular una dirección física desde segmento y desplazamiento', 'cap. 7'],
    ['4', 'Dibujar la pila después de PUSH, POP, CALL y RET', 'cap. 8'],
    ['5', 'Pasar un plazo a tics y elegir el tipo', 'caps. 14 y 15'],
    ['6', 'Calcular una velocidad con contadores', 'cap. 19'],
    ['7', 'Leer y escribir puertos con IN/OUT', 'cap. 23'],
    ['8', 'Manejar los 4 tipos de acceso a registros', 'cap. 24'],
    ['9', 'Probar, poner y borrar bits con máscaras', 'cap. 25'],
    ['10', 'Comparar sondeo, interrupciones y DMA', 'cap. 26'],
    ['11', 'Explicar IRQ, INTR, INTA, IF, MASK_INT y NMI', 'caps. 28 y 29'],
    ['12', 'Usar CLI/STI y PUSHF/CLI/POPF', 'caps. 30 y 31'],
    ['13', 'Describir el ciclo de atención del 8086', 'caps. 32 y 41'],
    ['14', 'Instalar una rutina en el vector', 'caps. 36 y 37'],
    ['15', 'Dibujar la pila durante una interrupción', 'cap. 38'],
    ['16', 'Explicar IRET y los errores de RET y RETF', 'cap. 40'],
    ['17', 'Resolver el OR cableado por flanco', 'cap. 42'],
    ['18', 'Elegir dedicada o no dedicada y escribir el main', 'cap. 46'],
    ['19', 'Traducir una rutina de C a 8086', 'cap. 45'],
    ['20', 'Resolver un problema completo con el método de 15 pasos', 'Parte VII'],
    ['21', 'Contestar las 8 preguntas del banco', 'cap. 59'],
], 'small'))
