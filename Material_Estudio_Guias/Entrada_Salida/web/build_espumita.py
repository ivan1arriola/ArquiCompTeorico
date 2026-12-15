# Página del problema "Espumita" (segundo parcial 25/11/2026, problema 2) -> sitio/paginas/espumita/index.html
import base64, html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
GUIA = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(GUIA))
OUT = os.path.join(REPO, 'sitio', 'paginas', 'espumita')

src = open(os.path.join(GUIA, 'gen.py')).read().split('# ---------------- contenido')[0]
src = src.replace("exec(open(os.path.join(HERE, 'css_part.py')).read())", "exec(open(os.path.join(GUIA, 'css_part.py')).read())")
exec(src)

S, TOC = [], []
def parte(t):
    TOC.append((0, 'p' + str(len(TOC)), t))
def cap(n, t):
    TOC.append((1, 'e%s' % n, '%s. %s' % (n, t)))
    S.append('<h2 id="e%s"><span class="num">%s</span>%s</h2>' % (n, n, t))
def raw(t): S.append(t)
def p(t): S.append('<p>%s</p>' % t)
def h3(t): S.append('<h3>%s</h3>' % t)
def widget(name, **kw):
    attrs = ' '.join('data-%s="%s"' % (k, html.escape(str(v))) for k, v in kw.items())
    S.append('<div class="widget" data-w="%s" %s></div>' % (name, attrs))
def ej(enun, sol, titulo='Pregunta'):
    S.append('<details class="ej"><summary><b>%s.</b> %s</summary><div class="sol">%s</div></details>' % (titulo, enun, sol))

# ------------------------------------------------------------------ portada
raw('''<div class="cover"><div class="kick">ARQUITECTURA DE COMPUTADORAS · FING · SEGUNDO PARCIAL 25/11/2026 · PROBLEMA 2 [22 PUNTOS]</div>
<h1>El lavarropas Espumita</h1>
<div class="sub">Un problema de entrada/salida e interrupciones en C, entendido de principio a fin con animaciones</div>
<p class="cv">Esta página tiene la letra original del problema (copiada del PDF del parcial), una explicación paso a paso de cada pieza y un lavarropas que podés manejar evento por evento: apretás el botón, dejás pasar pulsos del reloj y ves cómo cambian el estado, la variable <code>tics</code>, el puerto CONTROL, las válvulas, el tambor y qué líneas del código oficial se ejecutan. La solución oficial es la del propio parcial (páginas 7 a 9 del documento de soluciones).</p></div>''')

# ------------------------------------------------------------------ 1 letra
parte('Leer el problema')
cap(1, 'La letra original')
raw('''<div class="letra"><div class="lh">Problema 2 [22 puntos] · texto original del parcial</div>
<p>La empresa Espumita está desarrollando un controlador dedicado para su nueva línea de lavarropa "inteligente". El control de la lavarropa se realiza en dos pasos: primero se apronta la ropa, jabón y/o suavizante y se selecciona el programa, y luego se ejecuta el programa de lavado seleccionado. Durante la primer etapa, la lavarropa debe verificar que el programa esté seleccionado, que la ropa esté en el tambor y que no supere el peso máximo, y que la puerta esté correctamente cerrada.</p>
<p>La información del tambor y la puerta pueden leerse en el puerto E/S de solo lectura de 16 bits TAMBOR. El bit más significativo indica con 1 que la puerta está cerrada, mientras que los 15 bits menos significativos indican en décimas de kg el peso de la ropa.</p>
<p>El programa seleccionado se lee en el puerto de E/S de solo lectura de 8 bits PROGRAMA_CABEZAL, donde el bit más significativo indica con 1 si hay un programa seleccionado y los 7 bits menos significativos indican el peso máximo de ropa soportado por el programa, en kg.</p>
<p>El botón de inicio dispara la interrupción boton_inicio(). Si se cumplen las condiciones de inicio, el programa comienza a funcionar, de lo contrario se debe prender una luz de alarma durante 5 segundos. Inmediatamente después de presionar el botón de inicio se puede comenzar a leer el programa de lavado (queda disponible la primer instrucción).</p>
<p>El programa de lavado se lee en el puerto de E/S de solo lectura de 32 bits PROGRAMA_INSTRUCCION. Cada instrucción indica una cierta acción a realizar durante determinado tiempo (ejemplo: liberar jabón y agua durante 10 segundos, girar a 400 rpm durante 2 minutos, girar a 1000 rpm durante 30 segundos, etc). El formato de las instrucciones es como se indica a continuación:</p>
<ul><li>bit 31 – Indica con 1 si es la última instrucción a ejecutar.</li><li>bits 30 a 15 – Indica el tiempo a ejecutar la instrucción, en segundos.</li><li>bits 14 a 3 – Indica la velocidad a girar el tambor, en RPM.</li><li>bits 2 a 0 – Indica si se debe liberar jabón, suavizante o agua respectivamente (un 1 en cada uno de esos bits indica que se debe agregar el componente).</li></ul>
<p>Cada vez que se lee el puerto PROGRAMA_INSTRUCCION se obtiene la instrucción siguiente del programa. Una vez leída la última instrucción, el puerto devuelve basura en las siguientes lecturas.</p>
<p>Para el control del hardware, se dispone del puerto de entrada salida de solo escritura de 16 bits, CONTROL, donde el bit menos significativo enciende la alarma, los siguientes 3 bits abren las válvulas para el ingreso de jabón, suavizante y agua respectivamente, y los 12 bits más significativos indican la velocidad de giro del tambor, en RPM.</p>
<p>Se dispone de un timer que interrumpe a una frecuencia de 10hz, invocando a la rutina tiempo().</p>
<p><b>Se pide:</b> implementar en el lenguaje C todas las rutinas necesarias para el correcto funcionamiento de la lavarropa, sabiendo que el procesador está dedicado a la tarea.</p>
<div class="src">Fuente: Segundo Parcial de Arquitectura de Computadoras, 25 de noviembre de 2026, página 3 (<code>Material_Curso/Pruebas_anteriores/…/2026/Segundo Parcial 2026 - Arquitectura de Computadoras.pdf</code>).</div></div>''')
h3('La letra, frase por frase')
raw(table(['Frase de la letra', 'Qué significa para el programa'], [
    ['"controlador <b>dedicado</b>"', 'El procesador hace solo esto. El <code>main</code> puede quedar en un <code>while (true)</code> y la lógica se puede repartir entre el main y las rutinas.'],
    ['"verificar que el programa esté seleccionado, que la ropa esté en el tambor y que no supere el peso máximo, y que la puerta esté correctamente cerrada"', '<b>Cuatro condiciones</b> al apretar inicio: (1) programa seleccionado, (2) puerta cerrada, (3) hay ropa (peso &gt; 0), (4) peso ≤ máximo del programa.'],
    ['"de lo contrario se debe prender una luz de alarma durante 5 segundos"', 'Si falla alguna: CONTROL = 1 y contar 5 s = <b>50 pulsos</b> del reloj de 10 Hz.'],
    ['"<b>Inmediatamente después</b> de presionar el botón de inicio se puede comenzar a leer el programa"', 'La primera instrucción ya está disponible apenas se aprieta el botón. No hay que esperar nada más.'],
    ['"Cada vez que se lee el puerto PROGRAMA_INSTRUCCION se obtiene la instrucción <b>siguiente</b>"', 'El puerto no es una variable: cada lectura <b>consume</b> una instrucción. Hay que leer <b>una sola vez</b> por orden y guardar el valor.'],
    ['"Una vez leída la última instrucción, el puerto devuelve basura"', 'No se puede leer de más. Hay que saber cuál es la última (bit 31) antes de pedir otra.'],
    ['CONTROL "solo escritura"', 'No se puede leer CONTROL para saber qué se escribió: hay que armar el valor completo cada vez.'],
    ['"timer que interrumpe a 10 Hz, invocando tiempo()"', '1 tic = 0,1 s. 5 s = 50 tics. Una orden de <i>s</i> segundos = <i>s</i> × 10 tics.'],
], 'small'))

# ------------------------------------------------------------------ 2 mapa
parte('Entender las piezas')
cap(2, 'Quién habla con quién: puertos y eventos')
raw(table(['Puerto', 'Ancho', 'Acceso', 'Qué contiene', 'Cuidado'], [
    ['<code>PROGRAMA_CABEZAL</code>', '8 bits', 'solo lectura', 'bit 7 = hay programa; bits 6..0 = peso máximo en <b>kg</b>', 'se puede leer cuando se quiera'],
    ['<code>TAMBOR</code>', '16 bits', 'solo lectura', 'bit 15 = puerta cerrada; bits 14..0 = peso real en <b>décimas</b> de kg', 'kg contra décimas: hay que convertir (× 10)'],
    ['<code>PROGRAMA_INSTRUCCION</code>', '32 bits', 'solo lectura', 'la próxima orden del programa de lavado', '<b>cada lectura avanza</b>; después de la última, basura'],
    ['<code>CONTROL</code>', '16 bits', '<b>solo escritura</b>', 'bit 0 alarma; bits 3..1 válvulas; bits 15..4 velocidad (rpm)', 'no se puede leer: armar el valor completo'],
], 'small'))
raw(table(['Rutina', 'Quién la dispara', 'Cuándo', 'Qué le toca hacer'], [
    ['<code>boton_inicio()</code>', 'interrupción del botón', 'cuando el usuario aprieta inicio', 'validar las 4 condiciones; encender la alarma o dejar el programa listo para leer'],
    ['<code>tiempo()</code>', 'interrupción del timer', '10 veces por segundo', 'contar el tiempo: apagar la alarma a los 5 s o terminar cada orden'],
    ['<code>main()</code>', 'arranque', 'una vez; después queda en un bucle', 'inicializar, habilitar interrupciones y leer cada instrucción cuando corresponde'],
], 'small'))
raw('''<svg viewBox="0 0 640 230" class="fig"><defs><marker id="m1" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#334"/></marker></defs>
<rect x="215" y="20" width="210" height="190" rx="12" fill="#e9eff9" stroke="#8aa0c0" stroke-width="2"/><text x="320" y="44" text-anchor="middle" class="lb">CPU (dedicada)</text>
<rect x="235" y="60" width="170" height="34" rx="6" fill="#3b6ea5"/><text x="320" y="82" text-anchor="middle" class="in">main(): while (true)</text>
<rect x="235" y="108" width="170" height="34" rx="6" fill="#c8682a"/><text x="320" y="130" text-anchor="middle" class="in">boton_inicio()</text>
<rect x="235" y="156" width="170" height="34" rx="6" fill="#2a8a7f"/><text x="320" y="178" text-anchor="middle" class="in">tiempo()</text>
<rect x="8" y="20" width="150" height="40" rx="6" fill="#9aa6ba"/><text x="83" y="45" text-anchor="middle" class="in">botón inicio</text>
<rect x="8" y="170" width="150" height="40" rx="6" fill="#9aa6ba"/><text x="83" y="195" text-anchor="middle" class="in">timer 10 Hz</text>
<line x1="158" y1="40" x2="233" y2="118" stroke="#334" stroke-width="2" marker-end="url(#m1)"/><line x1="158" y1="190" x2="233" y2="176" stroke="#334" stroke-width="2" marker-end="url(#m1)"/>
<rect x="480" y="14" width="152" height="30" rx="5" fill="#7a5aa8"/><text x="556" y="34" text-anchor="middle" class="in sm">PROGRAMA_CABEZAL</text>
<rect x="480" y="54" width="152" height="30" rx="5" fill="#7a5aa8"/><text x="556" y="74" text-anchor="middle" class="in sm">TAMBOR</text>
<rect x="480" y="94" width="152" height="30" rx="5" fill="#7a5aa8"/><text x="556" y="114" text-anchor="middle" class="in sm">PROGRAMA_INSTRUCCION</text>
<rect x="480" y="170" width="152" height="40" rx="5" fill="#2a7a3a"/><text x="556" y="195" text-anchor="middle" class="in sm">CONTROL (escritura)</text>
<line x1="478" y1="29" x2="427" y2="125" stroke="#334" stroke-width="1.5" marker-end="url(#m1)"/><line x1="478" y1="69" x2="427" y2="130" stroke="#334" stroke-width="1.5" marker-end="url(#m1)"/><line x1="478" y1="109" x2="407" y2="92" stroke="#334" stroke-width="1.5" marker-end="url(#m1)"/><line x1="407" y1="176" x2="478" y2="190" stroke="#334" stroke-width="2" marker-end="url(#m1)"/>
<text x="446" y="154" class="ax" text-anchor="middle">IN</text><text x="440" y="186" class="ax" text-anchor="middle">OUT</text></svg>''')
raw(box('key', 'Por qué un puerto no es una variable', '<p>Leer una variable no la cambia. Leer <code>PROGRAMA_INSTRUCCION</code> sí: cada <code>IN</code> hace avanzar el programa de lavado a la orden siguiente. Si en una misma rutina leés el puerto una vez para sacar el tiempo y otra vez para sacar la velocidad, mezclás dos órdenes distintas. Por eso el código oficial guarda el resultado en <code>instruccionActual</code> y saca todos los campos de ahí.</p>'))

cap(3, 'Una instrucción de 32 bits: cuatro campos en un número')
p('Un <b>campo</b> es un grupo de bits que significa algo. Para sacar el campo que va del bit <i>alto</i> al bit <i>bajo</i>: se desplaza a la derecha tantas posiciones como el bit bajo (<code>&gt;&gt; bajo</code>) y se aplica una máscara con tantos unos como bits tiene el campo (<code>&amp; máscara</code>), donde la cantidad de bits es <i>alto − bajo + 1</i>. Probalo con la instrucción que quieras (también podés cambiar los bits escribiendo otro valor):')
widget('esp_fields')
raw(table(['Campo', 'Bits', 'Cantidad de bits', 'Desplazamiento', 'Máscara', 'Expresión'], [
    ['última', '31', '1', '31', '0x1', '<code>(i &gt;&gt; 31) &amp; 1</code>'],
    ['segundos', '30 a 15', '30 − 15 + 1 = 16', '15', '0xFFFF', '<code>(i &gt;&gt; 15) &amp; 0xFFFF</code>'],
    ['velocidad', '14 a 3', '12', '3', '0xFFF', '<code>(i &gt;&gt; 3) &amp; 0xFFF</code>'],
    ['válvulas', '2 a 0', '3', '0', '0x7', '<code>i &amp; 7</code>'],
], 'small'))
h3('Por qué CONTROL = instrucción &lt;&lt; 1')
p('En la instrucción la velocidad ocupa los bits 14 a 3 y en CONTROL los 15 a 4: una posición más a la izquierda. Lo mismo pasa con las válvulas (bits 2 a 0 en la orden, 3 a 1 en CONTROL), y el bit 0 de CONTROL queda en 0: la alarma apagada. Desplazar toda la instrucción un bit a la izquierda hace todo de una vez.')
raw('<pre class="code">instrucción:  bit 31 | bits 30..15 | bits 14..3 | bits 2..0\n                fin  |  segundos  | velocidad  | jabón suav. agua\n\n  &lt;&lt; 1  (todo un lugar a la izquierda)\n\nCONTROL:     (cae)  |   (caen)    | bits 15..4 | bits 3..1 | bit 0\n                                    velocidad    jabón suav. agua  alarma = 0</pre>')
raw(box('warn', 'Una duda de la letra: ¿qué válvula va en qué bit?', '<p>La letra dice que los bits 2 a 0 de la instrucción son "jabón, suavizante o agua respectivamente" (jabón = bit 2, agua = bit 0) y que en CONTROL "los siguientes 3 bits abren las válvulas ... jabón, suavizante y agua respectivamente". La solución oficial hace <code>instruccionActual &lt;&lt; 1</code>, que conserva el orden relativo: jabón queda en el bit 3 y agua en el bit 1. Si leyeras la lista de CONTROL en orden creciente, jabón iría al bit 1 y agua al bit 3. Este material sigue la solución oficial. Solo con agua, la salida oficial es <code>0x0002</code>; con la otra lectura sería <code>0x0008</code>. En el parcial conviene anotar qué correspondencia elegiste.</p>'))
raw(box('note', 'Los bits que sobran', '<p>Al desplazar, los bits 31 a 15 de la instrucción (la marca de última y el tiempo) pasan a los bits 32 a 16, que no existen en un puerto de 16 bits. La solución oficial confía en que el puerto se quede con los 16 bits bajos. Si querés no depender de eso, escribí <code>OUT(CONTROL, (instruccionActual &amp; 0x7FFF) &lt;&lt; 1)</code>: da el mismo valor.</p>'))

cap(4, '¿Se puede iniciar el lavado? Máscaras y unidades')
p('Al apretar inicio hay que comprobar cuatro cosas con dos lecturas de puerto. Para cada una se usa una <b>máscara</b>: un número con 1 en los bits que interesan. El operador <code>&amp;</code> conserva los bits donde la máscara tiene 1 y borra el resto.')
widget('bits')
raw(table(['Condición', 'Dato', 'Máscara', 'Comparación'], [
    ['Hay programa seleccionado', 'CABEZAL, bit 7', '<code>0x80</code>', '<code>(programa &amp; 0x80) != 0</code>'],
    ['Peso máximo del programa', 'CABEZAL, bits 6..0', '<code>0x7F</code>', '<code>pesoPrograma = programa &amp; 0x7F</code> (kg)'],
    ['Puerta cerrada', 'TAMBOR, bit 15', '<code>0x8000</code>', '<code>(estadoTambor &amp; 0x8000) != 0</code>'],
    ['Peso de la ropa', 'TAMBOR, bits 14..0', '<code>0x7FFF</code>', '<code>pesoTambor = estadoTambor &amp; 0x7FFF</code> (décimas de kg)'],
    ['Hay ropa', '', '', '<code>pesoTambor &gt; 0</code>'],
    ['No supera el máximo', '', '', '<code>pesoPrograma * 10 &gt;= pesoTambor</code>'],
], 'small'))
raw(box('key', 'Misma unidad antes de comparar', '<p>El máximo está en <b>kg</b> y el peso real en <b>décimas</b> de kg. Comparar 65 con 7 rechazaría una carga válida de 6,5 kg. Se convierte el máximo a décimas multiplicando por 10: 65 ≤ 70. No conviene dividir el peso real por 10: con enteros, 71 / 10 = 7 y se aceptaría 7,1 kg por error.</p>'))
widget('esp_valida')
raw(box('warn', 'Observación sobre la solución oficial: faltan paréntesis', '<p>La solución escribe <code>programa &amp; 0x80 != 0 &amp;&amp; estadoTambor &amp; 0x8000 != 0 &amp;&amp; ...</code>. En C el operador <code>!=</code> tiene más precedencia que <code>&amp;</code>, así que eso se evalúa como <code>programa &amp; (0x80 != 0)</code>, o sea <code>programa &amp; 1</code>. La intención es clara y por eso el código de esta página usa los paréntesis, pero conviene escribirlos siempre en el parcial. Probá con CABEZAL 86 y TAMBOR 8040 en la calculadora de arriba: con el error, un programa válido de 6 kg se rechaza.</p>'))

cap(5, 'El tiempo: pulsos de 10 Hz')
raw(table(['Quiero contar', 'Cálculo', 'Pulsos (tics)'], [
    ['la alarma: 5 s', '10 Hz × 5 s', '<b>50</b>'],
    ['una orden de 10 s', '10 × 10', '100'],
    ['una orden de 2 min', '10 × 120 s', '1200'],
    ['una orden de <i>s</i> segundos (campo de 16 bits)', '10 × <i>s</i>', 'hasta 10 × 65535 = <b>655 350</b>'],
], 'small'))
p('Un pulso cada 0,1 s. En la solución oficial <code>tics</code> se pone en 0 al empezar la cuenta (al encender la alarma o al leer una orden) y <code>tiempo()</code> lo incrementa en cada pulso; la cuenta termina cuando <code>tics &gt;= 10 × segundos</code> (o <code>&gt;= 50</code> para la alarma).')
raw(box('note', 'Tamaño de los contadores', '<p>El tiempo es un campo de 16 bits (hasta 65 535 s) y 655 350 pulsos no entran en 16 bits (máximo 65 535). Para órdenes cortas como las del enunciado (10 s, 2 min, 30 s) no hay problema, pero para cubrir todo el rango del campo hace falta un contador de 32 bits (<code>unsigned long</code>). Si <code>int</code> es de 16 bits en el 8086 del curso, <code>unsigned int</code> alcanza hasta 6 553 s por orden (1 h 49 min): la solución oficial no lo discute porque el enunciado solo da duraciones de segundos y minutos.</p>'))
widget('tics')

# ------------------------------------------------------------------ 3 modelo
parte('Modelar y simular')
cap(6, 'Los cuatro estados')
p('Una <b>máquina de estados</b> sirve para recordar entre un evento y el siguiente en qué parte del proceso estamos. Acá el mismo evento necesita respuestas distintas según el momento: apretar el botón en reposo valida las condiciones, pero apretarlo en pleno lavado no debe hacer nada.')
raw(table(['Estado (nombre oficial)', 'Qué está pasando', 'Qué evento importa', 'Qué hace'], [
    ['<code>ESTADO_ESPERO_INICIO</code>', 'reposo', 'botón inicio', 'valida; va a ALARMA o a LEO_INSTRUCCION'],
    ['<code>ESTADO_ALARMA</code>', 'la alarma está encendida', 'pulso del reloj', 'cuenta hasta 50 y apaga'],
    ['<code>ESTADO_LEO_INSTRUCCION</code>', 'hay que leer la próxima orden', 'el turno de main', 'lee <b>una vez</b>, escribe CONTROL, pasa a EJECUTO'],
    ['<code>ESTADO_EJECUTO_INSTRUCCION</code>', 'una orden se está ejecutando', 'pulso del reloj', 'cuenta; al vencer decide: otra orden o fin'],
], 'small'))
raw(box('key', 'Por qué existen LEO y EJECUTO por separado', '<p>La lectura del puerto debe hacerse <b>una sola vez</b> por orden. Si no hubiera un estado propio para leer, cada pulso podría volver a leer el puerto y consumir órdenes. LEO_INSTRUCCION dura solo hasta que <code>main</code> toma la orden; EJECUTO dura muchos pulsos sin leer nada. Además <code>tiempo()</code> no lee el puerto: solo cambia el estado y <code>main</code> hace la lectura, así cada interrupción termina rápido.</p>'))
h3('Estado × evento')
raw(table(['', 'botón inicio', 'pulso del reloj', 'turno de main'], [
    ['<b>ESPERO_INICIO</b>', 'validar → ALARMA (CONTROL=1, tics=0) o → LEO', 'solo tics++', 'nada'],
    ['<b>ALARMA</b>', 'se ignora', 'tics++; si tics ≥ 50: CONTROL=0 → ESPERO_INICIO', 'nada'],
    ['<b>LEO_INSTRUCCION</b>', 'se ignora', 'solo tics++', 'lee la orden; tics=0; CONTROL=orden&lt;&lt;1 → EJECUTO'],
    ['<b>EJECUTO_INSTRUCCION</b>', 'se ignora', 'tics++; si tics ≥ seg×10: última → CONTROL=0, ESPERO_INICIO; si no → LEO', 'nada'],
], 'small'))

cap(7, 'El lavarropa funcionando: simulador paso a paso')
p('Esto ejecuta <b>la lógica de la solución oficial</b> (con los paréntesis corregidos). Elegí un escenario, apretá <b>Botón inicio</b> y dejá pasar pulsos con <b>Pulso</b> o <b>10 pulsos</b>, o apretá <b>reproducir escenario</b> para verlo de principio a fin. Podés cambiar los valores de los puertos y la lista de instrucciones. Mirá cuatro cosas: el estado y su diagrama, <code>tics</code> y la barra de progreso, el valor de CONTROL (con cada campo de un color) y las líneas del código que se ejecutaron.')
widget('esp_sim')

cap(8, 'Dos recorridos completos, evento por evento')
p('Las tablas se generan con el mismo motor del simulador, así que coinciden con lo que ves arriba. La columna "Lecturas" cuenta cuántas veces se leyó <code>PROGRAMA_INSTRUCCION</code>.')
h3('Caso A: 8 kg en un programa de 7 kg (alarma)')
p('CABEZAL = 0x87 (programa de 7 kg), TAMBOR = 0x8050 (puerta cerrada, 0x50 = 80 décimas). 80 &gt; 70: falla la condición 4.')
widget('esp_trace', sc='A')
h3('Caso B: 6,5 kg y dos órdenes')
p('TAMBOR = 0x8041 (65 décimas). Primera orden <code>0x00008001</code>: bit 31 = 0, segundos = 1, sin giro, agua. Segunda orden <code>0x80010C85</code>: bit 31 = 1, segundos = 2, 400 rpm, jabón y agua, CONTROL = <code>0x190A</code>.')
widget('esp_trace', sc='B')
raw(box('key', 'Las dos decisiones que hay que poder defender', '<p><b>Al terminar la primera orden</b> (pulso 10): el bit 31 era 0, hay más órdenes, entonces <code>tiempo()</code> pasa a LEO_INSTRUCCION y <b>main</b> lee la siguiente. CONTROL se mantiene hasta que main escribe el nuevo valor.</p><p><b>Al terminar la segunda</b> (pulso 20 de esa orden): el bit 31 era 1, <b>pero esa orden se ejecutó entera</b>. La marca se consulta recién al vencer el tiempo; si se terminara apenas se lee el bit 31, se perdería la última acción. Al vencer, <code>CONTROL = 0</code> apaga todo y vuelve a ESPERO_INICIO. Si en cambio se volviera a leer, se consumiría una instrucción que no existe (basura).</p>'))

# ------------------------------------------------------------------ 4 código
parte('El código oficial')
cap(9, 'La solución oficial, bloque por bloque')
p('Es la solución del documento oficial de soluciones (páginas 7 a 9), con dos arreglos de escritura que se explican en la sección 11: paréntesis que faltaban y un paréntesis de cierre. Las líneas resaltadas en el simulador de arriba son exactamente estas.')
raw(code('''
#define ESTADO_ESPERO_INICIO 1
#define ESTADO_ALARMA 2
#define ESTADO_LEO_INSTRUCCION 3
#define ESTADO_EJECUTO_INSTRUCCION 4
#define CINCO_SEGUNDOS 50           // 5 s × 10 Hz

unsigned int tics = 0;              // pulsos desde que empezó la cuenta actual (global: sobrevive entre llamadas)
unsigned int instruccionActual;     // la orden que se está ejecutando (se lee UNA vez)
char estado;                        // en cuál de los 4 estados estamos
'''))
p('Las tres variables son <b>globales</b> porque tienen que vivir entre una interrupción y la siguiente: una variable local de <code>tiempo()</code> se perdería al retornar y volvería a empezar en cada pulso.')
raw(code('''
void main () {
    // instalar interrupciones (la letra no da los números de interrupción)
    estado = ESTADO_ESPERO_INICIO;      // arranca en reposo
    OUT (CONTROL, 0);                   // todo apagado: sin alarma, válvulas cerradas, tambor quieto
    enable();                           // recién ahora se aceptan interrupciones

    while (true) {                      // dedicada: el main se queda acá para siempre
        switch (estado) {
            case ESTADO_LEO_INSTRUCCION:
                instruccionActual = IN(PROGRAMA_INSTRUCCION);   // UNA lectura: avanza el programa
                estado = ESTADO_EJECUTO_INSTRUCCION;
                tics = 0;                                       // la cuenta de esta orden empieza ahora
                OUT (CONTROL, instruccionActual << 1);          // velocidad + válvulas, alarma apagada
                break;
        }
    }
}
'''))
p('<b>main</b> hace dos trabajos. Antes del bucle inicializa y habilita las interrupciones (<code>enable()</code> equivale a <code>STI</code>). Dentro del bucle <b>solo actúa cuando el estado es LEO_INSTRUCCION</b>: lee la orden, empieza a contar y escribe CONTROL. En cualquier otro estado el bucle gira sin hacer nada.')
raw(code('''
void interrupt boton_inicio() {
    if (estado == ESTADO_ESPERO_INICIO) {                  // solo se atiende en reposo; si no, se ignora
        char programa = IN(PROGRAMA_CABEZAL);              // una lectura de cada puerto
        short estadoTambor = IN(TAMBOR);
        unsigned char pesoPrograma = programa & 0x7F;      // kg
        unsigned int pesoTambor = (estadoTambor & 0x7FFF); // décimas de kg

        if (((programa & 0x80) != 0) && ((estadoTambor & 0x8000) != 0) &&   // programa elegido y puerta cerrada
            pesoTambor > 0 && (pesoPrograma * 10) >= pesoTambor) {          // hay ropa y no pasa el máximo
            estado = ESTADO_LEO_INSTRUCCION;               // main hará la lectura
        } else {
            estado = ESTADO_ALARMA;
            tics = 0;                                      // los 5 s empiezan ahora
            OUT(CONTROL, 1);                               // alarma encendida (solo el bit 0)
        }
    }
}
'''))
p('<b>boton_inicio()</b> solo valida. Si todo está bien deja el estado en LEO_INSTRUCCION: <b>no lee el puerto de instrucciones</b>, eso lo hace main. Si algo falla, enciende la alarma y arranca la cuenta de 50 pulsos. Fijate que escribir CONTROL con <code>1</code> enciende la alarma y deja todo lo demás apagado (se pisa el valor anterior, que era 0 en reposo).')
raw(code('''
void interrupt tiempo() {
    tics++;                                                    // un pulso más (cada 0,1 s)
    if (estado == ESTADO_EJECUTO_INSTRUCCION) {
        int segundosInstruccion = (instruccionActual >> 15) & 0xFFFF;
        if (tics >= segundosInstruccion * 10) {                // venció la orden
            if ((instruccionActual >> 31) & 1) {               // era la última
                OUT (CONTROL, 0);                              // apagar todo
                estado = ESTADO_ESPERO_INICIO;
            } else {
                estado = ESTADO_LEO_INSTRUCCION;               // main leerá la siguiente; CONTROL queda como estaba
            }
        }
    } else if (estado == ESTADO_ALARMA) {
        if (tics >= CINCO_SEGUNDOS) {
            estado = ESTADO_ESPERO_INICIO;
            OUT(CONTROL, 0);                                   // alarma apagada
        }
    }
}
'''))
p('<b>tiempo()</b> solo cuenta y decide. Incrementa <code>tics</code> siempre; en EJECUTO compara con la duración de la orden en pulsos y, al vencer, mira el bit 31 para elegir entre terminar o pedir otra orden. En ALARMA compara con 50. En los otros dos estados el pulso no hace nada más.')

cap(10, 'Casos límite y preguntas para practicar')
raw(table(['Situación', 'Qué pasa en el código'], [
    ['Inicio apretado durante ALARMA, LEO o EJECUTO', '<code>boton_inicio()</code> ve estado ≠ ESPERO_INICIO y retorna: no reinicia nada (Caso C del simulador).'],
    ['Peso exactamente igual al máximo (70 décimas con 7 kg)', '<code>&gt;=</code> en <code>pesoPrograma * 10 &gt;= pesoTambor</code>: inicia (Caso E, 60 ≤ 60). Con <code>&gt;</code> se rechazaría el límite.'],
    ['Tambor vacío (0 décimas) con la puerta cerrada', '<code>pesoTambor &gt; 0</code> falla: alarma.'],
    ['Orden con tiempo 0', 'EJECUTO compara <code>tics &gt;= 0</code>: venció en el pulso siguiente. La letra no dice qué hacer con duración cero.'],
    ['Llega el pulso 50 de la alarma y se aprieta inicio en el mismo instante', 'Si se atiende el pulso primero, el estado pasa a ESPERO_INICIO y el botón valida; si se atiende el botón primero, se ignora. El modelo no anida interrupciones.'],
    ['Leer el puerto de instrucciones de más', 'Después de la última devuelve basura: por eso la marca del bit 31 decide si se vuelve a LEO.'],
], 'small'))
ej('La orden vale 0x80008004. ¿Cuántos pulsos dura, qué válvula abre, qué se escribe en CONTROL y qué pasa al vencer?',
   '<p>Campos: bit 31 = 1 (última); segundos = (0x80008004 &gt;&gt; 15) &amp; 0xFFFF = <b>1</b> → <b>10 pulsos</b>; velocidad = (i &gt;&gt; 3) &amp; 0xFFF = 0 (tambor quieto); válvulas = 0x80008004 &amp; 7 = 100b → <b>jabón</b>. CONTROL = (i &lt;&lt; 1) = <code>0x0008</code> (jabón en el bit 3, alarma en 0). Al décimo pulso <code>tics &gt;= 10</code> y el bit 31 vale 1: CONTROL = 0 y vuelve a ESPERO_INICIO. Podés verlo con el escenario E del simulador.</p>', 'Pregunta 1')
ej('CABEZAL = 0x86 y TAMBOR = 0x803C. ¿Qué cuatro comparaciones se hacen y qué pasa si se escribe <code>&gt;</code> en vez de <code>&gt;=</code>?',
   '<p>Programa seleccionado (bit 7 de 0x86 = 1), puerta cerrada (bit 15 de 0x803C = 1), peso = 0x3C = 60 décimas &gt; 0, y 6 × 10 = 60 ≥ 60. Se inicia. Con <code>&gt;</code> se rechazaría justo el peso máximo permitido. Además, esta combinación (0x86) es la que expone el error de precedencia de la solución escrita sin paréntesis.</p>', 'Pregunta 2')
ej('Se aprieta inicio cuando la primera orden lleva 9 pulsos. ¿Qué rutina entra, qué cambia y qué hace el décimo pulso?',
   '<p>Entra <code>boton_inicio()</code> y retorna enseguida porque el estado es EJECUTO_INSTRUCCION, no ESPERO_INICIO: no cambia nada. En el décimo pulso <code>tiempo()</code> ve <code>tics = 10 &gt;= 10</code> y, según el bit 31 de la orden, termina o pasa a LEO_INSTRUCCION. Se ve en el Caso C del simulador.</p>', 'Pregunta 3')
ej('¿Qué falla si main lee PROGRAMA_INSTRUCCION en cada vuelta del bucle, o si se decide terminar apenas se ve el bit 31?',
   '<p>Cada lectura extra consume una orden del programa y las órdenes se saltean. Si se termina apenas se ve el bit 31, se pierde la última acción: esa orden todavía tiene que ejecutarse durante todo su tiempo y recién al vencer se consulta la marca.</p>', 'Pregunta 4')

cap(11, 'Observaciones sobre la solución oficial')
p('No se corrige nada en silencio: esto es lo que se cambió o se agregó respecto del texto de la solución, y por qué.')
raw(table(['#', 'En la solución oficial', 'Qué se hizo aquí', 'Por qué'], [
    ['1', '<code>programa &amp; 0x80 != 0 &amp;&amp; estadoTambor &amp; 0x8000 != 0 ...</code>', 'Se agregaron paréntesis: <code>((programa &amp; 0x80) != 0) &amp;&amp; ...</code>', '<code>!=</code> tiene más precedencia que <code>&amp;</code>: sin paréntesis se evalúa <code>programa &amp; 1</code>. La intención es evidente. El simulador permite activar la versión sin paréntesis.'],
    ['2', '<code>instruccionActual = IN(PROGRAMA_INSTRUCCION;</code>', 'Se completó el paréntesis de cierre', 'Error de tipeo.'],
    ['3', '<code>int segundosInstruccion = (instruccionActual &gt;&gt; 15) &amp; 0xFFFF)</code>', 'Se completó el paréntesis de apertura y el <code>;</code>', 'Error de tipeo.'],
    ['4', '<code>OUT(CONTROL, instruccionActual &lt;&lt; 1)</code>', 'Se dejó igual', 'Funciona porque el puerto es de 16 bits y toma los bits bajos. Equivale a <code>(i &amp; 0x7FFF) &lt;&lt; 1</code>.'],
    ['5', '<code>enable()</code> en el main sin <code>disable()</code> antes', 'Se dejó igual', 'Al arrancar la CPU las interrupciones están enmascaradas, así que alcanza con habilitar. Una versión prolija agrega <code>disable()</code> antes de instalar las rutinas.'],
    ['6', '<code>tics++</code> corre también en ESPERO_INICIO y LEO', 'Se dejó igual', 'No afecta: <code>tics</code> se pone en 0 al empezar cada cuenta. Es solo un incremento sin efecto.'],
    ['7', 'Tamaño de <code>tics</code> y de <code>segundosInstruccion</code>: <code>unsigned int</code> / <code>int</code>', 'Se señaló en la sección 5', 'Con <code>int</code> de 16 bits no cubre la duración máxima del campo de 16 bits; no afecta a los ejemplos del enunciado.'],
], 'small'))
cap(12, 'Fuentes')
raw(table(['Qué', 'Dónde'], [
    ['Letra del problema 2', 'Segundo Parcial de Arquitectura de Computadoras, 25/11/2026, página 3 (<code>Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/2026/Segundo Parcial 2026 - Arquitectura de Computadoras.pdf</code>).'],
    ['Solución oficial del problema 2', 'Solución del Segundo Parcial 2026, páginas 7 a 9 (<code>solucionSegundoParcial2026.pdf</code>, carpeta Nuevo_Material de la Drive de estudio).'],
    ['Teoría usada', 'Nota 15 (E/S: registros de solo lectura y solo escritura) y Nota 16 (interrupciones, máquina dedicada). Ver el libro <a href="../es-interrupciones/">E/S e interrupciones en C y 8086</a>.'],
    ['Elaboración propia', 'Las explicaciones, los diagramas, el simulador y las tablas de seguimiento son material de estudio; el simulador reproduce la lógica de la solución oficial.'],
], 'small'))

# ------------------------------------------------------------------ armado
body = '\n'.join(S)
toc = ['<nav id="toc"><div class="tt">Espumita · Problema 2</div><input id="buscar" placeholder="Buscar en el índice…">']
toc.append('<a class="l0" href="../es-interrupciones/">← Libro de E/S e interrupciones</a>')
for lvl, i, t in TOC:
    toc.append('<a class="l%d" href="#%s">%s</a>' % (lvl, i, t) if lvl else '<a class="l0" href="#e%s">%s</a>' % (TOC[TOC.index((lvl, i, t)) + 1][1][1:], t))
toc.append('</nav>')

def ff(fam, w, st, f):
    d = base64.b64encode(open(os.path.join(HERE, 'fonts', f), 'rb').read()).decode()
    return '@font-face{font-family:"%s";font-weight:%s;font-style:%s;font-display:swap;src:url(data:font/woff2;base64,%s) format("woff2");}' % (fam, w, st, d)
FONTS = ''.join([ff('Inter', 400, 'normal', 'inter-400.woff2'), ff('Inter', 600, 'normal', 'inter-600.woff2'), ff('Inter', 700, 'normal', 'inter-700.woff2'), ff('Inter', 400, 'italic', 'inter-400i.woff2'), ff('JBMono', 400, 'normal', 'mono-400.woff2'), ff('JBMono', 700, 'normal', 'mono-700.woff2')])
css = FONTS + CSS + open(os.path.join(HERE, 'web.css')).read() + open(os.path.join(HERE, 'web2.css')).read() + open(os.path.join(HERE, 'esp.css')).read()
js = open(os.path.join(HERE, 'app.js')).read()
espjs = open(os.path.join(HERE, 'esp.js')).read()
doc = '''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>El lavarropas Espumita · problema 2 del parcial 25/11/2026</title><style>%s</style></head>
<body><a class="sitelink" href="../../">← Inicio del sitio</a><button id="menu" aria-label="Índice">☰ Índice</button>%s<main>%s</main><script>%s</script><script>%s</script></body></html>''' % (css, ''.join(toc), body, js, espjs)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w').write(doc)
print('ok', len(doc), 'secciones', sum(1 for l, _, _ in TOC if l == 1))
