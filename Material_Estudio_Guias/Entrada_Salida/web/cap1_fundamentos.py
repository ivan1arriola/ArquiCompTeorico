# Portada + Parte I
raw('''<div class="cover">
<div class="kick">ARQUITECTURA DE COMPUTADORAS · FING · UDELAR · EXAMEN 15/12/2026</div>
<h1>Entrada/salida e interrupciones en C y 8086</h1>
<div class="sub">Libro de estudio interactivo, desde cero: del bit a la rutina de interrupción y los ejercicios de examen</div>
<p class="cv">Este libro reconstruye la <i>Guía corregida de E/S e interrupciones</i> para alguien que solo conoce IN y OUT. Cada concepto se explica antes de usarse. Los recuadros con borde azul son <b>visualizaciones interactivas</b>: un simulador del stack del 8086 que ejecuta instrucción por instrucción, calculadoras de frecuencia y tics, el armado de una entrada del vector, un tablero de máscaras y otros. Los recuadros punteados "De la guía de examen" conservan el contenido de la guía impresa (verificado contra las Notas 15 y 16, los prácticos y las soluciones oficiales).</p>
</div>''')
raw(table(['Si querés…', 'Andá a'], [
    ['Entender la pila y el IRET viéndolos funcionar', '<a href="#c8">cap. 8</a>, <a href="#c32">32</a>, <a href="#c38">38</a> a <a href="#c41">41</a>'],
    ['Pasar frecuencias a tics sin equivocarte', '<a href="#c12">caps. 12</a> a <a href="#c22">22</a>'],
    ['Entender qué es el 8259 (con un simulador)', '<a href="#c28b">cap. 28b</a>'],
    ['Instalar una rutina en el vector', '<a href="#c36">caps. 36</a> y <a href="#c37">37</a>'],
    ['Resolver un problema de examen', '<a href="#parte-vii">Parte VII</a> (9 ejercicios completos)'],
    ['Repasar teoría para las preguntas', '<a href="#c59">cap. 59</a> (las 8 del banco)'],
], 'small'))
raw(box('note', 'Convenciones', '<p>Los números terminados en <b>h</b> son hexadecimales (<code>24h</code> = 36). Los terminados en <b>b</b> son binarios. Sin sufijo, decimales. Las direcciones de los simuladores son ilustrativas (los tamaños reales de instrucción del 8086 varían), pero cada cambio de registros, banderas y pila es el que hace el 8086.</p>'))

parte('I', 'Fundamentos desde cero', 'Qué es una computadora, cómo se representan los datos, qué registros tiene el 8086, qué hace cada instrucción, cómo funciona la memoria segmentada y la pila, y el C que se usa en el curso.')

# ---------- 2 ----------
cap(2, 'Qué es una computadora y cómo ejecuta un programa')
raw(svg_bus())
raw(table(['Componente', 'Qué es', 'Ejemplo'], [
    ['<b>CPU</b> (unidad central de proceso)', 'Circuito que lee instrucciones de la memoria y las ejecuta una por una. Tiene registros: casilleros internos muy rápidos.', 'Intel 8086'],
    ['<b>Memoria</b>', 'Gran arreglo de bytes numerados (direcciones). Guarda el programa y los datos.', '1 MB en el 8086 (direcciones 00000h a FFFFFh)'],
    ['<b>Periférico</b>', 'Aparato que conecta la computadora con el mundo.', 'teclado, motor, sensor, display'],
    ['<b>Controlador de E/S</b>', 'Electrónica que maneja el periférico y le ofrece a la CPU unos pocos registros para leer y escribir.', 'controlador del teclado'],
    ['<b>Bus</b>', 'Conjunto de cables que une todo: direcciones, datos y control.', '—'],
    ['<b>Instrucción</b>', 'Orden elemental codificada en bytes.', '<code>MOV AX, 5</code>'],
    ['<b>Programa</b>', 'Secuencia de instrucciones guardada en memoria.', '—'],
]))
h3('El ciclo de instrucción')
raw(table(['Etapa (Nota 16 la llama así)', 'Qué hace la CPU'], [
    ['fetch', 'Lee de memoria la instrucción que está en la dirección CS:IP.'],
    ['decode', 'Decide qué instrucción es y qué operandos usa.'],
    ['execute / write', 'La ejecuta y guarda el resultado. IP avanza a la instrucción siguiente.'],
    ['(chequeo de interrupción)', 'Antes del próximo fetch mira si hay un pedido de interrupción pendiente (parte IV).'],
]))
p('<b>Ejecución secuencial:</b> si nada lo cambia, después de la instrucción en la dirección x viene la que está a continuación en memoria. El registro IP (<i>instruction pointer</i>) siempre apunta a la <b>próxima</b> instrucción.')
p('<b>Cambios de flujo:</b> algunas instrucciones cargan otro valor en IP: los saltos (<code>JMP</code>, <code>JE</code>…), las llamadas (<code>CALL</code>) y los retornos (<code>RET</code>, <code>IRET</code>). Y hay un cambio de flujo que no decide el programa: la <b>interrupción</b>, que el hardware provoca entre dos instrucciones cualesquiera. Todo este libro trata de ese último caso.')
raw(code('''
; Un programa mínimo: suma 1 a AX hasta que valga 3
        MOV AX, 0        ; IP apunta acá al empezar
otra:   INC AX           ; AX = AX + 1
        CMP AX, 3        ; compara AX con 3 (actualiza banderas)
        JNE otra         ; si no son iguales, IP = dirección de "otra" (cambio de flujo)
        MOV BX, AX       ; se llega acá cuando AX = 3
''', 'asm'))
traza(['Paso', 'Instrucción', 'AX', '¿Salta?'], [['1', 'MOV AX,0', '0', '—'], ['2', 'INC AX', '1', '—'], ['3', 'CMP / JNE', '1', 'sí (1 ≠ 3)'], ['4', 'INC AX', '2', '—'], ['5', 'CMP / JNE', '2', 'sí'], ['6', 'INC AX', '3', '—'], ['7', 'CMP / JNE', '3', 'no: sigue en MOV BX, AX']])

# ---------- 3 ----------
cap(3, 'Bits, bytes y representación de la información')
raw('<table class="t bits"><thead><tr><th></th><th>b7</th><th>b6</th><th>b5</th><th>b4</th><th>b3</th><th>b2</th><th>b1</th><th>b0</th></tr></thead><tbody>'
    '<tr><td>peso</td><td>128</td><td>64</td><td>32</td><td>16</td><td>8</td><td>4</td><td>2</td><td>1</td></tr>'
    '<tr><td>3Ch = 60</td><td>0</td><td>0</td><td><b>1</b></td><td><b>1</b></td><td><b>1</b></td><td><b>1</b></td><td>0</td><td>0</td></tr>'
    '<tr><td>nibbles</td><td colspan="4">0011 = 3h (nibble alto)</td><td colspan="4">1100 = Ch (nibble bajo)</td></tr></tbody></table>')
raw(table(['Unidad', 'Bits', 'Valores distintos', 'En el 8086'], [
    ['bit', '1', '2 (0 o 1)', 'una bandera, un bit de un puerto'],
    ['nibble', '4', '16', 'un dígito hexadecimal'],
    ['byte', '8', '256', 'AL, AH, un puerto de 8 bits, <code>char</code>'],
    ['palabra (word)', '16', '65536', 'AX, SP, IP, CS, un puerto de 16 bits, <code>short</code>'],
    ['doble palabra', '32', '4294967296', '<code>long</code> (el 8086 la maneja en dos registros)'],
]))
p('<b>Bit menos significativo (LSB)</b> = bit 0, el de la derecha, peso 1. <b>Más significativo (MSB)</b> = el de la izquierda (bit 7 en un byte, bit 15 en una palabra). En las letras de examen "el bit 0" siempre es el LSB.')
h3('Binario, decimal y hexadecimal')
raw(table(['Conversión', 'Método', 'Ejemplo'], [
    ['binario → decimal', 'Sumar los pesos de los bits en 1', '0011 1100b = 32+16+8+4 = 60'],
    ['decimal → binario', 'Dividir entre 2 y leer los restos de abajo hacia arriba', '60 → 30 r0 → 15 r0 → 7 r1 → 3 r1 → 1 r1 → 0 r1: 111100b'],
    ['binario ↔ hex', 'Agrupar de a 4 bits desde la derecha', '0011 1100b = 3Ch; A5h = 1010 0101b'],
    ['hex → decimal', 'Pesos 16⁰, 16¹, 16²…', '3Ch = 3×16 + 12 = 60; 0024h = 2×16 + 4 = 36'],
    ['decimal → hex', 'Dividir entre 16', '160 = 10×16 + 0 = A0h'],
]))
h3('Con y sin signo: complemento a 2')
p('Los mismos 8 bits se pueden leer de dos maneras. <b>Sin signo</b>: 0 a 255. <b>Con signo en complemento a 2</b>: el MSB pesa −128 en lugar de +128, así que el rango es −128 a 127. Para obtener −x: invertir todos los bits de x y sumar 1.')
raw(table(['Bits', 'Sin signo', 'Con signo'], [
    ['0000 0101', '5', '5'], ['1111 1011', '251', '−5 (invertir 0000 0101 → 1111 1010, +1 → 1111 1011)'], ['1000 0000', '128', '−128'], ['0111 1111', '127', '127'], ['1111 1111', '255', '−1'],
], 'small'))
widget('num')
raw(box('warn', 'Por qué importa en E/S', '<p>Un puerto de radar devuelve 1000 0110b. Leído en un <code>char</code> con signo es −122 y <code>r &gt;&gt; 1</code> da un número negativo; en <code>unsigned char</code> es 134 y <code>r &gt;&gt; 1</code> = 67 metros. Por eso los bytes de puertos van en <code>unsigned char</code> (error de la solución oficial del 15/12/2025).</p>'))
practica([('Pasá 0026h a decimal.', '2×16 + 6 = 38.'), ('Pasá 300 a hexadecimal y decí si entra en un byte.', '300 = 1×256 + 2×16 + 12 = 12Ch. No entra en un byte (máx. 255): necesita 16 bits.'), ('¿Qué valor con signo tiene F6h en 8 bits?', 'F6h = 1111 0110; invertir = 0000 1001, +1 = 0000 1010 = 10 → −10.')])

# ---------- 4 ----------
cap(4, 'Los registros del 8086')
raw('''<svg viewBox="0 0 640 150" class="fig"><rect x="20" y="20" width="300" height="40" fill="#3b6ea5"/><line x1="170" y1="20" x2="170" y2="60" stroke="#fff" stroke-width="2"/>
<text x="95" y="45" class="in" text-anchor="middle">AH (bits 15..8)</text><text x="245" y="45" class="in" text-anchor="middle">AL (bits 7..0)</text>
<text x="170" y="80" class="lb" text-anchor="middle">AX = 16 bits = AH × 256 + AL</text>
<text x="20" y="110" class="ax">Ejemplo: AX = 1234h → AH = 12h, AL = 34h. Si se hace MOV AL, 0FFh → AX = 12FFh (AH no cambia).</text>
<text x="20" y="130" class="ax">Lo mismo con BX = BH:BL, CX = CH:CL, DX = DH:DL. SI, DI, BP, SP y los de segmento no tienen mitades.</text></svg>''')
raw(table(['Registro', 'Bits', 'Uso típico', 'En este tema'], [
    ['AX (AH, AL)', '16 (8+8)', 'Acumulador: operaciones aritméticas', '<b>Dato de IN/OUT</b>: solo AL (byte) o AX (palabra)'],
    ['BX (BH, BL)', '16', 'Base: único de uso general que sirve de índice en <code>[BX]</code>', 'Índice de arreglos (<code>CS:[mensaje+BX]</code>)'],
    ['CX (CH, CL)', '16', 'Contador de loops; CL = cantidad de desplazamientos', 'Loops'],
    ['DX (DH, DL)', '16', 'Datos; parte alta en multiplicaciones', '<b>Dirección del puerto</b> en IN/OUT'],
    ['SI, DI', '16', 'Índices fuente y destino', 'Índices de arreglos'],
    ['BP', '16', 'Base de la pila: acceder a parámetros y locales <code>[BP+4]</code>', 'Funciones con parámetros'],
    ['SP', '16', '<b>Tope de la pila</b> (stack pointer)', 'Lo mueven PUSH, POP, CALL, RET, IRET y la interrupción'],
    ['CS', '16', 'Segmento de código', 'Parte de la dirección de la rutina (vector)'],
    ['DS', '16', 'Segmento de datos por defecto', 'Peligroso en rutinas: es del programa interrumpido'],
    ['ES', '16', 'Segmento extra', 'ES = 0 para escribir el vector'],
    ['SS', '16', 'Segmento de la pila', 'Con SP da la dirección física del tope'],
    ['IP', '16', 'Dirección (desplazamiento) de la próxima instrucción', 'Lo guarda la interrupción y lo restaura IRET'],
    ['FLAGS', '16', 'Banderas de estado y de control', 'IF habilita interrupciones (cap. 6)'],
], 'small'))
practica([('AX = ABCDh. ¿Cuánto valen AH y AL? ¿Y AX después de MOV AH, 0?', 'AH = ABh, AL = CDh. Después: AX = 00CDh.'), ('¿Con qué registros se hace un IN de un puerto de 16 bits cuya dirección es 300h?', '<code>MOV DX, 300h</code> / <code>IN AX, DX</code>: dirección en DX (300h no entra en 8 bits), dato en AX.')])

# ---------- 5 ----------
cap(5, 'Las instrucciones de ensamblador que vamos a usar')
p('Formato general: <code>OPERACIÓN destino, fuente</code>. El resultado queda en el destino. Los operandos pueden ser un registro (<code>AX</code>), un inmediato (<code>5</code>, <code>24h</code>) o memoria (<code>[BX]</code>, <code>ES:[0024h]</code>). <b>Nunca</b> se permiten dos operandos de memoria en la misma instrucción, ni un inmediato como destino.')
raw(table(['Instrucción', 'Qué hace', 'Operandos admitidos', 'Banderas', 'Ejemplo: antes → después'], [
    ['<code>MOV d, f</code>', 'd = f (copia)', 'reg/mem ← reg/mem/inm (no mem←mem). A un registro de segmento solo desde reg o mem; no <code>MOV ES, 0</code>', 'ninguna', 'AX=?, <code>MOV AX, 5</code> → AX=0005h'],
    ['<code>XOR d, f</code>', 'd = d XOR f bit a bit', 'reg/mem, reg/mem/inm', 'ZF, SF, PF; CF=0, OF=0', 'AX=1234h, <code>XOR AX, AX</code> → AX=0, ZF=1'],
    ['<code>AND d, f</code>', 'd = d AND f', 'ídem', 'ídem', 'AL=36h, <code>AND AL, 0Fh</code> → AL=06h'],
    ['<code>OR d, f</code>', 'd = d OR f', 'ídem', 'ídem', 'AL=04h, <code>OR AL, 10h</code> → AL=14h'],
    ['<code>NOT d</code>', 'invierte todos los bits', 'reg/mem', 'ninguna', 'AL=0Fh → F0h'],
    ['<code>ADD d, f</code>', 'd = d + f', 'reg/mem, reg/mem/inm', 'CF, ZF, SF, OF, PF, AF', 'AL=FFh, <code>ADD AL, 1</code> → AL=00h, CF=1, ZF=1'],
    ['<code>SUB d, f</code>', 'd = d − f', 'ídem', 'ídem (CF = "pidió prestado")', 'AL=3, <code>SUB AL, 5</code> → AL=FEh, CF=1, SF=1'],
    ['<code>INC d</code> / <code>DEC d</code>', 'd = d ± 1', 'reg/mem', 'como ADD/SUB pero <b>no tocan CF</b>', 'CX=0, <code>DEC CX</code> → FFFFh'],
    ['<code>CMP a, b</code>', 'calcula a − b y <b>descarta</b> el resultado', 'como SUB', 'como SUB', 'AX=5, <code>CMP AX, 5</code> → ZF=1, AX sigue en 5'],
    ['<code>TEST a, b</code>', 'calcula a AND b y lo descarta', 'como AND', 'como AND', 'AL=14h, <code>TEST AL, 01h</code> → ZF=1 (bit 0 en 0)'],
    ['<code>JMP etiq</code>', 'IP = etiq (salto incondicional)', 'etiqueta', 'ninguna', '—'],
    ['<code>CALL etiq</code>', 'apila IP de retorno; IP = etiq', 'etiqueta (cercano)', 'ninguna', 'SP baja 2'],
    ['<code>RET</code>', 'IP = POP', '—', 'ninguna', 'SP sube 2'],
    ['<code>PUSH r</code>', 'SP = SP − 2; [SS:SP] = r', 'registro o memoria de 16 bits (no AL)', 'ninguna', 'cap. 8'],
    ['<code>POP r</code>', 'r = [SS:SP]; SP = SP + 2', 'ídem (no CS)', 'ninguna', 'cap. 8'],
    ['<code>PUSHF</code> / <code>POPF</code>', 'apila / desapila FLAGS', '—', 'POPF las cambia todas', 'cap. 32'],
    ['<code>CLI</code> / <code>STI</code>', 'IF = 0 / IF = 1', '—', 'solo IF', 'cap. 31'],
    ['<code>IN AL, DX</code>', 'AL = byte del puerto DX', 'AL o AX; puerto en DX o inmediato ≤ FFh', 'ninguna', 'cap. 23'],
    ['<code>OUT DX, AL</code>', 'puerto DX = AL', 'ídem', 'ninguna', 'cap. 23'],
    ['<code>IRET</code>', 'IP = POP, CS = POP, FLAGS = POP', '—', 'todas (las restaura)', 'cap. 40'],
], 'small'))
h3('Saltos condicionales: con y sin signo')
raw(table(['Salto', 'Salta si…', 'Bandera que mira', 'Uso'], [
    ['<code>JE</code> = <code>JZ</code>', 'igual / resultado cero', 'ZF = 1', 'después de CMP: iguales; después de TEST: bit en 0'],
    ['<code>JNE</code> = <code>JNZ</code>', 'distinto / no cero', 'ZF = 0', ''],
    ['<code>JA</code> (above)', 'mayor, <b>sin signo</b>', 'CF = 0 y ZF = 0', 'contadores, puertos, tics'],
    ['<code>JAE</code>', 'mayor o igual, sin signo', 'CF = 0', ''],
    ['<code>JB</code> (below)', 'menor, sin signo', 'CF = 1', ''],
    ['<code>JBE</code>', 'menor o igual, sin signo', 'CF = 1 o ZF = 1', ''],
    ['<code>JG</code> (greater)', 'mayor, <b>con signo</b>', 'ZF = 0 y SF = OF', 'números que pueden ser negativos'],
    ['<code>JL</code> (less)', 'menor, con signo', 'SF ≠ OF', ''],
], 'small'))
ej('Con AL = 0F0h (240 sin signo, −16 con signo), <code>CMP AL, 10h</code>. ¿Salta <code>JA</code>? ¿Y <code>JG</code>?',
   '240 − 16 = 224 sin préstamo: CF = 0, ZF = 0 → <b>JA salta</b> (240 &gt; 16). Con signo es −16 − 16 = −32: SF = 1, OF = 0 → SF ≠ OF → <b>JG no salta</b> (−16 no es mayor que 16). Los mismos bits, dos respuestas: elegí el salto según el tipo de la variable en C.')
widget('stack', esc='callret')

# ---------- 6 ----------
cap(6, 'FLAGS: las banderas')
raw('<table class="t bits"><thead><tr><th>bit</th><th>15–12</th><th>11</th><th>10</th><th>9</th><th>8</th><th>7</th><th>6</th><th>5</th><th>4</th><th>3</th><th>2</th><th>1</th><th>0</th></tr></thead><tbody>'
    '<tr><td>nombre</td><td>—</td><td>OF</td><td>DF</td><td><b>IF</b></td><td><b>TF</b></td><td>SF</td><td>ZF</td><td>—</td><td>AF</td><td>—</td><td>PF</td><td>1</td><td>CF</td></tr>'
    '<tr><td>0202h</td><td>0</td><td>0</td><td>0</td><td><b>1</b></td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td><td>0</td></tr></tbody></table>')
raw(table(['Bandera', 'Nombre', 'Se pone en 1 cuando…', 'La usan'], [
    ['ZF', 'Zero', 'el resultado es 0', 'JE/JZ, JNE/JNZ'],
    ['CF', 'Carry', 'una suma sin signo se pasa del rango o una resta pide prestado (a &lt; b sin signo)', 'JB, JAE, JA, JBE'],
    ['SF', 'Sign', 'el bit más significativo del resultado es 1', 'JL, JG'],
    ['OF', 'Overflow', 'una operación con signo se pasa del rango (ej. 127 + 1 en 8 bits)', 'JL, JG'],
    ['<b>IF</b>', 'Interrupt', '<b>no lo pone una cuenta</b>: lo ponen STI (1), CLI (0), la entrada a una interrupción (0), IRET y POPF (valor guardado)', 'la CPU para decidir si acepta INTR'],
    ['TF', 'Trap', 'modo paso a paso (depuración); la interrupción lo pone en 0', 'depuradores'],
], 'small'))
p('<b>JE y JZ son la misma instrucción</b> (mismo código de máquina, miran ZF). Se escriben distinto para que se lea la intención: después de <code>CMP a, b</code>, ZF = 1 significa "a − b = 0", o sea a = b → <code>JE</code> ("jump if equal"); después de <code>TEST AL, 01h</code>, ZF = 1 significa "el AND dio cero", o sea el bit estaba en 0 → <code>JZ</code>.')
p('FLAGS con valor 0202h es el típico de un programa normal: bit 1 (siempre 1) e IF = 1. Es el que usan los simuladores.')
widget('bits')

# ---------- 7 ----------
cap(7, 'Memoria segmentada: segmento, desplazamiento y dirección física')
raw('''<svg viewBox="0 0 640 140" class="fig"><rect x="20" y="30" width="600" height="34" fill="#eef1f6" stroke="#99a"/>
<text x="24" y="22" class="ax">memoria física: 00000h … FFFFFh (1 MB, direcciones de 20 bits)</text>
<rect x="200" y="30" width="250" height="34" fill="#3b6ea5" opacity=".85"/><text x="325" y="52" class="in" text-anchor="middle">segmento de 64 KB</text>
<line x1="200" y1="70" x2="200" y2="96" stroke="#b33" stroke-width="2"/><text x="200" y="112" class="ax" text-anchor="middle" fill="#b33">inicio = segmento × 16</text>
<line x1="320" y1="70" x2="320" y2="96" stroke="#2a7a3a" stroke-width="2"/><text x="330" y="112" class="ax" fill="#2a7a3a">física = segmento × 16 + desplazamiento</text>
<text x="200" y="132" class="ax">el desplazamiento (16 bits, 0…FFFFh) dice cuánto avanzar desde el inicio</text></svg>''')
p('Los registros del 8086 son de 16 bits (máximo FFFFh = 64 KB) pero la memoria tiene 1 MB (20 bits). La solución: una dirección se da con dos números, <b>segmento:desplazamiento</b> (dirección lógica), y la CPU calcula la <b>dirección física</b>:')
raw('<div class="formula">física = segmento × 16 + desplazamiento = segmento × 10h + desplazamiento</div>')
raw(table(['Par', 'Quién lo usa', 'Ejemplo'], [
    ['CS:IP', 'la CPU, para buscar la próxima instrucción', '3340h:000Ah = 33400h + 000Ah = 3340Ah'],
    ['SS:SP', 'PUSH/POP/CALL/RET/IRET e interrupciones', '3000h:0FFEh = 30FFEh'],
    ['DS:x', 'accesos a datos por defecto (<code>[x]</code>)', '—'],
    ['ES:x', 'cuando se escribe <code>ES:[x]</code>', '0000h:0024h = 00024h (vector)'],
    ['CS:x', 'cuando se escribe <code>CS:[x]</code>', 'variables de una rutina'],
]))
widget('seg')
practica([('¿Qué física da 1000h:0200h?', '10000h + 0200h = 10200h.'), ('Dos pares distintos para 3340Ah.', '3340h:000Ah y 3300h:040Ah (y muchos más).'), ('¿Por qué ES = 0 hace que ES:[0024h] sea la física 00024h?', '0 × 16 + 24h = 24h.')])

# ---------- 8 ----------
cap(8, 'La pila (stack)')
raw(svg_stack())
p('Una <b>pila</b> es una zona de memoria que se usa como una pila de platos: lo último que se pone es lo primero que se saca (<b>LIFO</b>, <i>last in, first out</i>). En el 8086 está en el segmento SS y el registro <b>SP</b> apunta al <b>tope</b> (la última palabra guardada). La pila <b>crece hacia direcciones menores</b>: cada PUSH resta 2 a SP.')
raw(table(['Operación', 'Pasos exactos', 'SP'], [
    ['<code>PUSH AX</code>', '1) SP = SP − 2; 2) memoria[SS:SP] = AX (byte bajo en SP, byte alto en SP+1)', 'baja 2'],
    ['<code>POP AX</code>', '1) AX = memoria[SS:SP]; 2) SP = SP + 2. <b>La celda no se borra</b>.', 'sube 2'],
    ['<code>CALL f</code>', 'PUSH de la dirección de retorno; IP = f', 'baja 2'],
    ['<code>RET</code>', 'IP = POP', 'sube 2'],
]))
widget('stack', esc='pushpop')
h3('BP, parámetros y variables locales')
raw(code('''
; C:  r = suma(a, b);      el llamador apila b y a, y llama
        PUSH b               ; SP-2
        PUSH a               ; SP-2
        CALL suma            ; SP-2 (dirección de retorno)
        ADD  SP, 4           ; el llamador descarta los parámetros
suma:   PUSH BP              ; salvar el BP del llamador
        MOV  BP, SP          ; BP = tope actual: referencia fija
        SUB  SP, 2           ; reservar una variable local en [BP-2]
        MOV  AX, [BP+4]      ; a  ([BP] = BP viejo, [BP+2] = retorno)
        ADD  AX, [BP+6]      ; + b
        MOV  [BP-2], AX      ; local = a + b
        MOV  SP, BP          ; liberar locales
        POP  BP
        RET                  ; resultado en AX
''', 'asm'))
raw(table(['Dirección relativa a BP', 'Contenido'], [['[BP+6]', 'b (segundo parámetro)'], ['[BP+4]', 'a (primer parámetro)'], ['[BP+2]', 'dirección de retorno'], ['[BP]', 'BP del llamador'], ['[BP−2]', 'variable local']], 'small'))
p('Esto se trabaja en el tema "Programación en 8086" (recursión). Para las interrupciones alcanza con PUSH, POP y saber qué hay en la pila; pero el mecanismo es el mismo: <b>todo lo que se apila se tiene que desapilar en orden inverso</b> antes de volver.')
widget('stack', esc='poporden')

# ---------- 9 ----------
cap(9, 'El C que se usa en el curso')
raw(table(['Concepto', 'C', 'Qué significa'], [
    ['Variable y tipo', '<code>unsigned char x = 0;</code>', 'Un casillero de 1 byte, sin signo (0…255), que empieza en 0'],
    ['Tipos', '<code>unsigned short</code> (2 bytes, 0…65535), <code>unsigned long</code> (4 bytes)', 'En el 8086 <code>int</code> = <code>short</code> = 16 bits'],
    ['Global', 'declarada fuera de toda función', 'Existe todo el tiempo; la ven el main y las rutinas: <b>así se comunican</b>'],
    ['Local', 'declarada dentro de una función', 'Vive mientras corre la función (en la pila); se pierde al salir'],
    ['Función', '<code>unsigned char f(unsigned char a) { return a + 1; }</code>', 'Recibe parámetros, devuelve un valor'],
    ['Arreglo', '<code>unsigned char m[16];</code> … <code>m[i] = b;</code>', '16 bytes seguidos; índice de 0 a 15'],
    ['if / else', '<code>if (x == 3) {…} else {…}</code>', '<code>==</code> compara; <code>=</code> asigna (error clásico)'],
    ['switch', '<code>switch (estado) { case 1: …; break; }</code>', 'Máquinas de estado'],
    ['while / do…while / for', '<code>for (i = 0; i &lt; 16; i++)</code>', 'do…while ejecuta al menos una vez'],
    ['Lógicos', '<code>&amp;&amp;  ||  !</code>', 'Verdadero / falso de expresiones enteras'],
    ['Bit a bit', '<code>&amp;  |  ^  ~  &lt;&lt;  &gt;&gt;</code>', 'Operan bit por bit (cap. 25)'],
    ['Puntero', '<code>unsigned char *p = &amp;x; *p = 5;</code>', 'Variable que guarda una dirección; <code>*p</code> es lo apuntado'],
], 'small'))
h3('Extensiones del curso (no son C estándar)')
raw(table(['Construcción', 'Significado', 'Equivale en 8086'], [
    ['<code>x = in(P)</code>', 'leer el puerto de E/S P', '<code>IN AL, DX</code>'],
    ['<code>out(P, v)</code>', 'escribir v en el puerto P', '<code>OUT DX, AL</code>'],
    ['<code>void interrupt f()</code>', 'f es una rutina de interrupción (cap. 34)', '<code>f PROC FAR … IRET</code>'],
    ['<code>disable()</code> / <code>enable()</code>', 'deshabilitar / habilitar interrupciones', '<code>CLI</code> / <code>STI</code>'],
]))
p('El Práctico 10 lo dice así: "para manejar E/S en alto nivel deben utilizar las pseudo-instrucciones del tipo dato=in(DIR_E/S) y out(DIR_E/S, dato)" y "enable() y disable()". No hay que incluir bibliotecas ni preocuparse por cómo se implementan.')
