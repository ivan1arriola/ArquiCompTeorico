# Parte II: unidades, frecuencias, períodos y tics (caps. 10 a 22)
parte('II', 'Unidades, frecuencias, períodos y tics', 'Casi todos los problemas de E/S tienen un temporizador ("interrupción a 10 Hz", "a 20 kHz"). Para usarlo hay que pasar de segundos a tics y de tics a segundos sin errores. Esta parte arma ese cálculo desde la definición de unidad.')

# ---------- 10 ----------
cap(10, 'Magnitud, unidad y prefijos')
raw(table(['Palabra', 'Qué es', 'Ejemplo'], [
    ['<b>Magnitud</b>', 'Algo que se puede medir.', 'tiempo, distancia, velocidad, frecuencia, cantidad de información'],
    ['<b>Unidad</b>', 'La medida de referencia con la que se compara.', 'segundo (s), metro (m), hertz (Hz), byte (B)'],
    ['<b>Valor</b>', 'Número × unidad. Sin la unidad, el número no dice nada.', '"30" no es un plazo; "30 s" sí'],
    ['<b>Prefijo</b>', 'Multiplica la unidad por una potencia de 10.', 'k = 1000, así que 20 kHz = 20 000 Hz'],
]))
raw(table(['Prefijo', 'Símbolo', 'Factor', 'Ejemplo de tiempo', 'Ejemplo de frecuencia'], [
    ['mega', 'M', '10<sup>6</sup> = 1 000 000', '—', '1 MHz = 1 000 000 Hz'],
    ['kilo', 'k', '10<sup>3</sup> = 1 000', '1 ks = 1000 s (no se usa)', '1 kHz = 1000 Hz'],
    ['(ninguno)', '', '1', '1 s', '1 Hz'],
    ['mili', 'm', '10<sup>−3</sup> = 0,001', '1 ms = 0,001 s', '—'],
    ['micro', 'µ', '10<sup>−6</sup> = 0,000 001', '1 µs = 0,000 001 s', '—'],
    ['nano', 'n', '10<sup>−9</sup>', '1 ns', '—'],
], 'small'))
p('<b>Regla para convertir:</b> reemplazá el prefijo por su factor. <code>250 ms = 250 × 0,001 s = 0,25 s</code>. <code>400 kHz = 400 × 1000 Hz = 400 000 Hz</code>. Al revés, dividí: <code>0,02 s = 0,02 / 0,001 ms = 20 ms</code>.')
raw(box('warn', 'Mayúsculas y minúsculas importan', '<p><b>m</b> (mili, 0,001) no es <b>M</b> (mega, 1 000 000). <b>k</b> de kilo va en minúscula. <b>B</b> es byte y <b>b</b> es bit.</p>'))
practica([('¿Cuántos segundos son 50 µs?', '50 × 0,000 001 = 0,000 05 s.'), ('¿Cuántos Hz son 20 kHz?', '20 × 1000 = 20 000 Hz.'), ('¿Cuántos ms son 2,5 µs?', '2,5 µs = 0,000 002 5 s = 0,0025 ms.')])

# ---------- 11 ----------
cap(11, 'Frecuencia: cuántas veces por segundo')
p('<b>Frecuencia</b> (f) es cuántas veces ocurre un evento que se repite, por cada segundo. Su unidad es el <b>hertz</b>: <code>1 Hz = 1 vez por segundo</code>. Un temporizador "a 10 Hz" genera 10 interrupciones por segundo; cada una se llama <b>tic</b>.')
widget('freq')
raw(table(['Frase del problema', 'Significa'], [
    ['"la rutina tiempo() se invoca con una frecuencia de 10 Hz"', '10 tics por segundo: tiempo() corre 10 veces por segundo'],
    ['"interrupción a 1 kHz"', '1000 tics por segundo'],
    ['"reloj de 20 kHz"', '20 000 tics por segundo'],
    ['"se invoca una vez por segundo"', '1 Hz'],
], 'small'))

# ---------- 12 ----------
cap(12, 'Período: cuánto dura un ciclo')
p('El <b>período</b> (T) es el tiempo entre dos tics seguidos. Si hay f tics por segundo, cada uno dura la f-ésima parte de un segundo:')
raw('<div class="formula">T = 1 / f &nbsp;&nbsp;&nbsp;&nbsp; f = 1 / T</div>')
raw(table(['f', 'Cálculo', 'T'], [
    ['10 Hz', '1 / 10 s', '0,1 s = 100 ms'],
    ['1 kHz', '1 / 1000 s', '0,001 s = 1 ms'],
    ['20 kHz', '1 / 20 000 s', '0,000 05 s = 50 µs'],
    ['400 kHz', '1 / 400 000 s', '0,000 002 5 s = 2,5 µs'],
], 'small'))
p('Al revés: si un problema dice "cada 20 ms ocurre algo", la frecuencia es <code>1 / 0,02 s = 50 Hz</code>.')

# ---------- 13 ----------
cap(13, 'Tabla de frecuencias que aparecen en los problemas')
raw(table(['f', 'T (1 tic)', 'Tics en 1 s', 'Dónde aparece'], [
    ['1 Hz', '1 s', '1', 'SnackArk (plazo de 5 min = 300 tics)'],
    ['10 Hz', '100 ms', '10', 'escape de gas (30 s = 300 tics), Fit-Flop usa 1 Hz'],
    ['50 Hz', '20 ms', '50', 'ejemplo típico de red eléctrica'],
    ['1 kHz', '1 ms', '1000', 'receptor de mensajes 11/02/2026 (20 ms = 20 tics)'],
    ['20 kHz', '50 µs', '20 000', 'velocidad crucero 15/12/2025'],
    ['400 kHz', '2,5 µs', '400 000', 'carteLED 13/02/2025 (250 ms = 100 000 tics)'],
], 'small'))

# ---------- 14 ----------
cap(14, 'De tiempo a tics: N = f × t')
p('Si en un segundo hay f tics, en t segundos hay f × t tics. Antes de multiplicar, <b>f va en Hz y t en segundos</b>.')
raw('<div class="formula">N = f × t</div>')
raw(table(['Plazo', 'f', 'Pasar a unidades base', 'N', 'Tipo de la variable'], [
    ['30 s', '10 Hz', '10 Hz × 30 s', '<b>300</b>', 'no entra en 8 bits (máx. 255): <code>unsigned short</code>'],
    ['20 ms', '1 kHz', '1000 Hz × 0,02 s', '<b>20</b>', '<code>unsigned char</code> alcanza'],
    ['250 ms', '400 kHz', '400 000 Hz × 0,25 s', '<b>100 000</b>', 'no entra en 16 bits (máx. 65 535): <code>unsigned long</code>'],
    ['5 min', '1 Hz', '1 Hz × 300 s', '<b>300</b>', '<code>unsigned short</code>'],
], 'small'))
widget('tics')
raw(box('note', 'Por qué importa el tipo', '<p>Un contador que pasa su máximo vuelve a 0 (desborde) sin aviso: un <code>unsigned char</code> que cuenta hasta 300 nunca llega, porque después de 255 viene 0. Elegí el tipo con el N máximo que pueda alcanzar la variable.</p>'))

# ---------- 15 ----------
cap(15, 'De tics a tiempo: t = N / f')
raw('<div class="formula">t = N / f = N × T</div>')
raw(table(['N', 'f', 'Cálculo', 't'], [
    ['5', '10 Hz', '5 / 10', '0,5 s'],
    ['20', '1 kHz', '20 / 1000', '0,02 s = 20 ms'],
    ['300', '10 Hz', '300 / 10', '30 s'],
    ['100 000', '400 kHz', '100 000 / 400 000', '0,25 s = 250 ms'],
], 'small'))
p('Esto se usa para <b>medir</b>: el crucero cuenta tics de 50 µs entre dos vueltas de la rueda; si contó N tics, la vuelta duró N / 20 000 s.')

# ---------- 16 ----------
cap(16, 'Temporizador y contador')
raw(table(['', 'Temporizador (timer)', 'Contador de eventos'], [
    ['Qué cuenta', 'tics regulares de un reloj', 'eventos externos (pulsos de un sensor, monedas, vueltas)'],
    ['En el problema', '"tiempo() se invoca a 10 Hz"', '"cinta() se invoca cada 10 cm", "vuelta() en cada vuelta"'],
    ['En C', 'una variable que tiempo() incrementa', 'una variable que la rutina del sensor incrementa'],
    ['Combinados', 'medir una velocidad = contar eventos en un tiempo fijo, o contar tics entre dos eventos', ''],
]))
raw(code('''
unsigned short tics = 0;              // tics desde el último evento de referencia
void interrupt tiempo(void) {         // se invoca a f Hz
    if (tics < 65535) tics++;         // saturar: no dar la vuelta a 0
}
void interrupt evento(void) {         // el sensor avisa
    unsigned short n = tics;          // n tics desde el evento anterior: duró n / f segundos
    tics = 0;                         // el próximo intervalo empieza ahora
}
'''))

# ---------- 17 ----------
cap(17, 'Frecuencia del reloj, frecuencia de interrupción y divisores')
p('El hardware tiene un oscilador rápido (por ejemplo 1 MHz). Un <b>divisor</b> cuenta k ciclos del oscilador y genera un pedido de interrupción cada k ciclos. Así la frecuencia de interrupción es <code>f<sub>int</sub> = f<sub>reloj</sub> / k</code>.')
raw(table(['f reloj', 'Divisor k', 'f interrupción', 'T'], [
    ['1 MHz', '1000', '1 kHz', '1 ms'],
    ['1 MHz', '100 000', '10 Hz', '100 ms'],
    ['8 MHz', '20', '400 kHz', '2,5 µs'],
], 'small'))
p('En los problemas del curso <b>solo importa la frecuencia de interrupción</b>, que la letra da. No confundir con la frecuencia del CPU: el 8086 ejecuta muchas instrucciones entre dos tics; si los tics fueran demasiado seguidos, la rutina no llegaría a terminar antes del siguiente.')

# ---------- 18 ----------
cap(18, 'Glosario de magnitudes')
raw(table(['Magnitud', 'Unidad base', 'Otras unidades', 'Conversión'], [
    ['Tiempo', 's', 'min, h, ms, µs', '1 min = 60 s; 1 h = 3600 s'],
    ['Distancia', 'm', 'cm, km', '1 km = 1000 m; 1 m = 100 cm'],
    ['Velocidad', 'm/s', 'km/h, cm/s', '1 m/s = 3,6 km/h; 1 km/h = 100 000 cm / 3600 s ≈ 27,8 cm/s'],
    ['Frecuencia', 'Hz = 1/s', 'kHz, MHz', '1 kHz = 1000 Hz'],
    ['Información', 'bit, byte (B)', 'KB / KiB, MB / MiB', 'KB = 1000 B (SI); KiB = 1024 B (binario). En memorias el curso usa 1 K = 1024'],
    ['Eventos', '(adimensional)', 'pulsos, vueltas, monedas', 'se cuentan, no tienen unidad física'],
], 'small'))

# ---------- 19 ----------
cap(19, 'Velocidad y distancia con contadores')
raw('<div class="formula">velocidad = distancia / tiempo</div>')
h3('Fit-Flop (taller 9): contar eventos en un tiempo fijo')
raw(table(['Dato', 'Valor'], [['Un pulso de cinta()', '10 cm recorridos'], ['tiempo()', '1 Hz: un tic por segundo'], ['Pulsos contados en el último segundo', 'p'], ['Aproximación que da la letra', '1 km/h ≈ 30 cm/s']], 'small'))
raw('<pre class="code">v = p × 10 cm / 1 s = 10p cm/s\nv [km/h] = 10p / 30 = p / 3\nv [décimas de km/h] = 10 × p / 3 = 10p / 3      (multiplicar antes de dividir, en enteros)\nEjemplo: p = 33 pulsos  →  10 × 33 / 3 = 110 décimas = 11 km/h</pre>')
p('Con el valor exacto (27,8 cm/s) daría 10p / 2,78 ≈ 3,6p décimas. Usá la aproximación que da la letra: es la que espera la corrección.')
h3('Velocidad crucero (examen 15/12/2025): contar tics entre dos eventos')
raw('<pre class="code">Una vuelta = 2 m.  tiempo() a 20 kHz.  Entre dos vuelta() se contaron N tics.\nt = N / 20 000 s\nv = 2 m / (N / 20 000 s) = 40 000 / N  m/s\nv [km/h] = 40 000 / N × 3,6 = 144 000 / N\nEjemplo: N = 1440  →  100 km/h.   Para 1 km/h hacen falta N = 144 000 tics: unsigned long.</pre>')

# ---------- 20 ----------
cap(20, 'Ventanas de tiempo y criterio de corte')
chunk(19)

# ---------- 21 ----------
cap(21, 'Método de 9 pasos para cualquier cálculo de unidades')
ol(['Escribir cada dato con su unidad (f = 400 kHz, t = 250 ms).',
    'Pasar todo a unidades base: Hz, s, m.',
    'Escribir la fórmula en letras (N = f × t).',
    'Reemplazar con unidades y verificar que se cancelan (Hz × s = 1/s × s = sin unidad: tics).',
    'Calcular.',
    'Comprobar el orden de magnitud (¿100 000 tics en un cuarto de segundo a 400 kHz? sí, 400 000 por segundo).',
    'Elegir el tipo de C según el máximo posible (≤ 255 char, ≤ 65 535 short, si no long).',
    'En código entero, multiplicar antes de dividir para no perder decimales, cuidando que el producto no desborde.',
    'Decidir el criterio de comparación (&gt;=, &gt;) y dejarlo escrito.'])

# ---------- 22 ----------
cap(22, 'Errores comunes con unidades')
raw(table(['Error', 'Consecuencia', 'Corrección'], [
    ['Multiplicar los números sin convertir: 1 kHz × 30 s escrito como 1 × 30', 'da 30 tics en lugar de 30 000 (error de 1000)', 'Convertir siempre a Hz y s antes. (kHz × ms sí se compensa: 10<sup>3</sup> × 10<sup>−3</sup> = 1, pero es una casualidad, no un método)'],
    ['Usar <code>unsigned char</code> para 300 tics', 'nunca llega a 300: desborda a 0', '<code>unsigned short</code>'],
    ['Usar 16 bits para 100 000 o 144 000', 'desborda; el plazo no se cumple nunca', '<code>unsigned long</code> (en 8086, dos registros)'],
    ['Dividir antes de multiplicar (<code>v * (d / 30)</code>)', 'd / 30 es 0 para d &lt; 30: el resultado es 0', '<code>v * d / 30</code>'],
    ['Confundir m (mili) con M (mega)', 'error de 10<sup>9</sup>', 'leer el símbolo con cuidado'],
    ['No reiniciar el contador en el evento de referencia', 'mide desde un momento equivocado', 'poner <code>tics = 0</code> en el evento'],
], 'small'))
