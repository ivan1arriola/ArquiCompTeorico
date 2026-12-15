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
p('Una computadora es un grupo de piezas conectadas por cables compartidos, los <b>buses</b>. Cada vez que la CPU quiere leer o escribir algo, usa <b>los tres buses a la vez</b>: dirección (a quién), datos (qué) y control (qué operación). Probalo con los tres casos de abajo.')
widget('bus')
h3('Qué viaja por cada bus')
raw(table(['Bus', 'Qué lleva', 'Quién lo maneja', 'Ejemplo'], [
    ['<b>Direcciones</b>', 'El número del casillero de memoria o del puerto de E/S con el que se quiere hablar.', 'La CPU (una sola dirección)', '<code>00100h</code>, o el puerto <code>60h</code>'],
    ['<b>Datos</b>', 'El valor que se lee o se escribe.', 'Quien tiene el dato: la memoria o el controlador al leer, la CPU al escribir', 'el byte <code>B8h</code> de una instrucción'],
    ['<b>Control</b>', 'Señales sueltas que aclaran qué se hace: leer o escribir, memoria o E/S, además del reloj y los pedidos de interrupción.', 'La CPU manda las órdenes; el controlador manda el pedido de interrupción', '<code>MEMR</code> (leer memoria), <code>IOW</code> (escribir E/S)'],
], 'small'))
h3('Las piezas')
raw(table(['Pieza', 'Para qué sirve', 'Cómo imaginarla', 'Ejemplo'], [
    ['<b>CPU</b>', 'Lee instrucciones de la memoria y las ejecuta una por una. Tiene registros: casilleros internos muy rápidos.', 'El empleado que hace el trabajo', 'Intel 8086'],
    ['<b>Memoria</b>', 'Guarda el programa y los datos. Cada byte tiene un número, su dirección.', 'Un archivero con casilleros numerados', '1 MB en el 8086: de 00000h a FFFFFh'],
    ['<b>Controlador de E/S</b>', 'Maneja el periférico y le muestra a la CPU unos pocos registros para leer y escribir.', 'La ventanilla: la CPU habla con ella y no con el aparato', 'controlador del teclado'],
    ['<b>Periférico</b>', 'El aparato que conecta la computadora con el mundo.', 'El mundo de afuera', 'teclado, motor, sensor, display'],
    ['<b>Instrucción</b>', 'Una orden elemental codificada en bytes.', 'Un paso de una receta', '<code>MOV AX, 5</code>'],
    ['<b>Programa</b>', 'Una secuencia de instrucciones guardada en memoria.', 'La receta completa', '—'],
], 'small'))
raw(box('note', 'Importante', '<p>El periférico no está conectado a los buses: cuelga de su controlador. La CPU nunca le habla directo; escribe y lee los registros del controlador.</p>'))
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
p('Una instrucción tiene la forma <code>NOMBRE destino, fuente</code>. El resultado queda en el <b>destino</b> y la <b>fuente</b> no cambia. Un <b>operando</b> puede ser: un <b>registro</b> (<code>AX</code>, <code>AL</code>), un <b>inmediato</b>, o sea un número escrito en la instrucción (<code>5</code>, <code>24h</code>), o una posición de <b>memoria</b> entre corchetes (<code>[BX]</code>, <code>ES:[0024h]</code>). Las tablas siguientes tienen siempre las mismas columnas: nombre, operadores permitidos, qué hace, un ejemplo válido con valores antes y después, y banderas afectadas (las banderas se explican en el cap. 6).')
raw(box('key', 'Tres reglas que valen para casi todas', '<ul><li><b>Los dos operandos deben tener el mismo tamaño</b>: AL con AL o con un byte, AX con AX o con una palabra.</li><li><b>No se puede operar memoria con memoria</b> en una sola instrucción: <code>MOV [BX], [SI]</code> es inválido. Se pasa por un registro.</li><li>El destino no puede ser un inmediato (<code>MOV 5, AX</code> es inválido).</li></ul>'))
H = ['Nombre', 'Operadores permitidos', 'Qué hace', 'Ejemplo válido (antes → después)', 'Banderas afectadas']
h3('A. Mover datos')
raw(table(H, [
    ['<code>MOV</code>', '<code>MOV destino, fuente</code><br>reg ← reg, inm, mem<br>mem ← reg, inm (indicar <code>BYTE PTR</code> o <code>WORD PTR</code> si no hay registro)<br>segmento ← reg o mem (<b>no inmediato</b>; <b>CS</b> no se puede cargar)', 'Copia la fuente en el destino. La fuente queda igual.', '<code>MOV AX, 5</code><br>AX = ? → <b>0005h</b><br><code>MOV WORD PTR ES:[0024h], 000Ah</code><br>escribe 0Ah en 00024h y 00h en 00025h', 'Ninguna'],
], 'small ins'))
h3('B. Lógicas (operan bit a bit)')
raw(table(H, [
    ['<code>AND</code>', '<code>AND d, f</code><br>reg ← reg, inm, mem<br>mem ← reg, inm', 'Cada bit del resultado es 1 solo si ese bit es 1 en d <b>y</b> en f. Sirve para <b>poner bits en 0</b> y dejar solo algunos.', '<code>AND AL, 0Fh</code><br>AL = 36h (0011 0110) → <b>06h</b> (0000 0110)', 'CF = 0, OF = 0<br>ZF, SF, PF según el resultado<br>AF indefinida'],
    ['<code>OR</code>', 'igual que AND', 'Bit en 1 si lo está en d <b>o</b> en f. Sirve para <b>poner bits en 1</b>.', '<code>OR AL, 10h</code><br>AL = 04h → <b>14h</b>', 'igual que AND'],
    ['<code>XOR</code>', 'igual que AND', 'Bit en 1 si d y f son <b>distintos</b>. Sirve para invertir bits; <code>XOR AX, AX</code> pone AX en 0.', '<code>XOR AX, AX</code><br>AX = 1234h → <b>0000h</b>, ZF = 1', 'igual que AND'],
    ['<code>NOT</code>', '<code>NOT d</code><br>reg o mem', 'Invierte todos los bits (1 ↔ 0).', '<code>NOT AL</code><br>AL = 0Fh → <b>F0h</b>', '<b>Ninguna</b>'],
    ['<code>TEST</code>', '<code>TEST a, b</code><br>reg, mem ← reg, inm', 'Hace <code>a AND b</code> pero <b>descarta el resultado</b>: solo deja las banderas. Sirve para preguntar "¿está este bit en 1?".', '<code>TEST AL, 01h</code><br>AL = 14h → AL sigue en 14h, <b>ZF = 1</b> (el bit 0 es 0)', 'igual que AND (CF = 0, OF = 0, ZF, SF, PF)'],
    ['<code>SHL</code> / <code>SHR</code>', '<code>SHL d, 1</code> o <code>SHL d, CL</code><br>d = reg o mem<br>Con un desplazamiento mayor que 1 el número va <b>en CL</b> (no se puede escribir <code>SHL AX, 7</code> en el 8086)', 'Corre los bits a la izquierda (SHL, multiplica por 2) o a la derecha (SHR, divide por 2 sin signo). Entra un 0; el bit que sale va a CF.', '<code>SHR AL, 1</code><br>AL = B5h (1011 0101) → <b>5Ah</b> (0101 1010), CF = 1<br><code>MOV CL, 7</code> / <code>SHL AX, CL</code><br>AX = 0001h → <b>0080h</b>', 'CF = el último bit que salió<br>ZF, SF, PF según el resultado<br>OF definida solo si el corrimiento es 1'],
], 'small ins'))
h3('C. Aritméticas y comparación')
raw(table(H, [
    ['<code>ADD</code>', '<code>ADD d, f</code><br>reg ← reg, inm, mem<br>mem ← reg, inm', 'd = d + f.', '<code>ADD AL, 1</code><br>AL = FFh → <b>00h</b><br>CF = 1, ZF = 1, SF = 0', 'CF, OF, ZF, SF, PF, AF<br>(las seis)'],
    ['<code>ADC</code>', 'igual que ADD', 'd = d + f + CF (suma el acarreo anterior). Sirve para números de 32 bits en dos mitades.', '<code>ADD AX, 1</code> / <code>ADC DX, 0</code><br>DX:AX = 0001FFFFh + 1: AX = FFFFh → 0000h, CF = 1; DX = 0001h → <b>0002h</b>', 'las seis'],
    ['<code>SUB</code>', 'igual que ADD', 'd = d − f. CF = 1 si hubo "préstamo" (f mayor que d sin signo).', '<code>SUB AL, 5</code><br>AL = 03h → <b>FEh</b><br>CF = 1, SF = 1, ZF = 0', 'las seis'],
    ['<code>INC</code> / <code>DEC</code>', '<code>INC d</code>, <code>DEC d</code><br>d = reg o mem', 'Suma o resta 1.', '<code>DEC CX</code><br>CX = 0000h → <b>FFFFh</b>, SF = 1<br><code>INC AL</code><br>AL = FFh → 00h, ZF = 1, <b>CF queda como estaba</b>', 'OF, ZF, SF, PF, AF<br><b>CF no se toca</b>'],
    ['<code>CMP</code>', '<code>CMP a, b</code><br>reg, mem ← reg, inm, mem (no mem con mem)', 'Calcula <code>a − b</code> y <b>descarta</b> el resultado: solo deja las banderas, para que un salto decida.', '<code>CMP AX, 5</code><br>AX = 5 → AX sigue en 5, <b>ZF = 1</b><br>AX = 3: CF = 1', 'las seis (como SUB)'],
], 'small ins'))
h3('D. Saltos: cambian IP')
raw(table(H, [
    ['<code>JMP</code>', '<code>JMP etiqueta</code>', 'IP = dirección de la etiqueta, siempre.', '<code>JMP fin</code><br>IP = 0105h → <b>dirección de "fin"</b>', 'Ninguna'],
    ['<code>JE</code> = <code>JZ</code>', '<code>JE etiqueta</code>', 'Salta si ZF = 1: después de CMP, "iguales"; después de TEST o AND, "resultado cero".', '<code>CMP AX, 5</code> / <code>JE igual</code><br>con AX = 5 salta', 'Ninguna (mira ZF)'],
    ['<code>JNE</code> = <code>JNZ</code>', 'ídem', 'Salta si ZF = 0.', '<code>TEST AL, 01h</code> / <code>JNZ prendido</code><br>AL = 05h salta (bit 0 en 1)', 'Ninguna (mira ZF)'],
    ['<code>JA</code> / <code>JAE</code>', 'ídem', '<b>Sin signo</b>: mayor / mayor o igual. JA salta si CF = 0 y ZF = 0. JAE si CF = 0.', 'AL = F0h, <code>CMP AL, 10h</code> / <code>JA mayor</code><br>240 &gt; 16: <b>salta</b>', 'Ninguna (mira CF, ZF)'],
    ['<code>JB</code> / <code>JBE</code>', 'ídem', '<b>Sin signo</b>: menor / menor o igual. JB salta si CF = 1. JBE si CF = 1 o ZF = 1.', 'AL = 03h, <code>CMP AL, 05h</code> / <code>JB menor</code><br>3 &lt; 5: <b>salta</b>', 'Ninguna (mira CF, ZF)'],
    ['<code>JG</code> / <code>JGE</code>', 'ídem', '<b>Con signo</b>: mayor / mayor o igual. JG salta si ZF = 0 y SF = OF.', 'AL = F0h (−16), <code>CMP AL, 10h</code> / <code>JG mayor</code><br>−16 &gt; 16 es falso: <b>no salta</b>', 'Ninguna (mira ZF, SF, OF)'],
    ['<code>JL</code> / <code>JLE</code>', 'ídem', '<b>Con signo</b>: menor / menor o igual. JL salta si SF ≠ OF.', 'AL = F0h, <code>CMP AL, 10h</code> / <code>JL menor</code><br>−16 &lt; 16: <b>salta</b>', 'Ninguna (mira SF, OF)'],
], 'small ins'))
ej('Con AL = 0F0h, <code>CMP AL, 10h</code>. ¿Salta <code>JA</code>? ¿Y <code>JG</code>?',
   'Los mismos bits significan 240 sin signo y −16 con signo. Sin signo: 240 − 16 = 224, sin préstamo, CF = 0 y ZF = 0 → <b>JA salta</b> (240 &gt; 16). Con signo: −16 − 16 = −32, SF = 1 y OF = 0, o sea SF ≠ OF → <b>JG no salta</b> (−16 no es mayor que 16). La instrucción es la misma; lo que cambia es qué salto elegís según si el dato es con o sin signo. Para contadores, tics y puertos se usa sin signo (JA, JB).')
h3('E. Subrutinas y pila')
raw(table(H, [
    ['<code>CALL</code>', '<code>CALL etiqueta</code><br>(cercano: solo IP)', 'Apila el IP de la instrucción siguiente y salta a la etiqueta.', '<code>CALL doble</code><br>SP = 1000h → <b>0FFEh</b>; [0FFEh] = IP de retorno', 'Ninguna'],
    ['<code>RET</code>', '<code>RET</code>', 'IP = POP. Vuelve de un procedimiento <b>cercano</b>.', '<code>RET</code><br>SP = 0FFEh → <b>1000h</b>', 'Ninguna'],
    ['<code>RETF</code>', '<code>RETF</code>', 'IP = POP y después CS = POP. Vuelve de un procedimiento <b>lejano</b>.', 'SP sube 4', 'Ninguna'],
    ['<code>PUSH</code>', '<code>PUSH r16</code> o memoria de 16 bits<br>No existe <code>PUSH AL</code> (8 bits) ni <code>PUSH 5</code> (inmediato) en el 8086', 'SP = SP − 2 y guarda el valor en [SS:SP].', '<code>PUSH AX</code><br>SP = 1000h → <b>0FFEh</b>, [0FFEh] = AX', 'Ninguna'],
    ['<code>POP</code>', '<code>POP r16</code> o memoria<br>No se puede <code>POP CS</code>', 'Lee [SS:SP] en el destino y SP = SP + 2.', '<code>POP BX</code><br>SP = 0FFEh → <b>1000h</b>, BX = lo que había', 'Ninguna'],
    ['<code>PUSHF</code> / <code>POPF</code>', 'sin operandos', 'PUSHF apila FLAGS. POPF desapila y las restaura.', '<code>PUSHF</code><br>SP baja 2; <code>POPF</code> sube 2', 'PUSHF ninguna.<br>POPF <b>todas</b> (las restaura)'],
], 'small ins'))
widget('stack', esc='callret')
h3('F. Entrada/salida e interrupciones')
raw(table(H, [
    ['<code>IN</code>', '<code>IN AL, DX</code> o <code>IN AX, DX</code><br><code>IN AL, 60h</code> (puerto inmediato, hasta FFh)<br>El destino solo puede ser AL o AX', 'Lee del puerto indicado y lo deja en AL (byte) o AX (palabra).', '<code>MOV DX, 60h</code> / <code>IN AL, DX</code><br>AL = ? → <b>41h</b> (lo que entrega el puerto)', 'Ninguna'],
    ['<code>OUT</code>', '<code>OUT DX, AL</code> o <code>OUT DX, AX</code><br><code>OUT 80h, AL</code><br>El dato solo puede ser AL o AX', 'Escribe AL o AX en el puerto indicado.', '<code>MOV DX, 80h</code> / <code>MOV AL, 5</code> / <code>OUT DX, AL</code><br>puerto 80h = ? → <b>05h</b>', 'Ninguna'],
    ['<code>CLI</code> / <code>STI</code>', 'sin operandos', 'CLI: IF = 0 (la CPU ignora INTR). STI: IF = 1.', '<code>CLI</code><br>FLAGS = 0202h → <b>0002h</b>', 'Solo <b>IF</b>'],
    ['<code>IRET</code>', 'sin operandos', 'IP = POP, CS = POP, FLAGS = POP. Vuelve de una rutina de interrupción.', '<code>IRET</code><br>SP sube 6; IF vuelve a 1', '<b>Todas</b> (las restaura)'],
], 'small ins'))
h3('Errores de sintaxis típicos')
raw(table(['Escrito', 'Por qué está mal', 'Cómo se escribe'], [
    ['<code>MOV ES, 0</code>', 'a un registro de segmento no se le carga un inmediato', '<code>XOR AX, AX</code> / <code>MOV ES, AX</code>'],
    ['<code>MOV AL, AX</code>', 'tamaños distintos (8 y 16 bits)', '<code>MOV AL, AH</code> o <code>MOV AX, AX</code>'],
    ['<code>MOV [BX], [SI]</code>', 'memoria con memoria', '<code>MOV AX, [SI]</code> / <code>MOV [BX], AX</code>'],
    ['<code>MOV [BX], 5</code>', 'no se sabe si escribir 1 o 2 bytes', '<code>MOV BYTE PTR [BX], 5</code> o <code>MOV WORD PTR [BX], 5</code>'],
    ['<code>PUSH AL</code>', 'la pila trabaja con 16 bits', '<code>PUSH AX</code>'],
    ['<code>SHL AX, 7</code>', 'en el 8086 un corrimiento mayor que 1 va en CL', '<code>MOV CL, 7</code> / <code>SHL AX, CL</code>'],
    ['<code>OUT 300h, AL</code>', 'el puerto inmediato llega solo hasta FFh', '<code>MOV DX, 300h</code> / <code>OUT DX, AL</code>'],
], 'small'))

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
