# Parte VII: ejercicios completos con el método de 15 pasos (caps. 47 a 56)
PASOS = ['1. Interpretar', '2. Entradas y salidas', '3. Puertos (tipo de acceso)', '4. Eventos', '5. Interrupciones (tipo n)',
         '6. Estados', '7. Variables y tipos', '8. Cálculos de tiempo', '9. Rutinas', '10. Código C', '11. Explicar los bloques',
         '12. 8086', '13. Simulación normal', '14. Casos límite', '15. Comparar con la oficial']

def analisis(filas, nota=None):
    """filas: lista de 15 textos, uno por paso (el 10 y el 12 suelen remitir al código de abajo)."""
    raw(table(['Paso', 'En este ejercicio'], [[a, b] for a, b in zip(PASOS, filas)], 'small pasos'))
    if nota:
        raw(box('note', 'Cómo leer lo que sigue', '<p>%s</p>' % nota))

VER = 'en el recuadro "De la guía de examen" de abajo'

parte('VII', 'Ejercicios completos', 'Nueve problemas reales (prácticos, talleres, parciales y exámenes 2025–2026), cada uno analizado con el mismo método de 15 pasos antes de mostrar el código.')

# ---------- 47 ----------
cap(47, 'El método de 15 pasos')
raw(table(['Paso', 'Qué se hace', 'Producto en la hoja'], [
    ['1. Interpretar', 'Leer la letra dos veces; subrayar números, unidades y palabras como "solo", "se borra", "dedicada".', 'resumen de 3 líneas'],
    ['2. Entradas y salidas', 'Qué mide y qué controla el sistema.', 'lista'],
    ['3. Puertos', 'Nombre, ancho, tipo de acceso (cap. 24), bits.', 'tabla de puertos'],
    ['4. Eventos', 'Qué cosas pasan en el mundo (moneda, vuelta, byte, tic).', 'lista'],
    ['5. Interrupciones', 'Qué rutina dispara cada evento; tipo n si hay que instalar.', 'tabla evento → rutina → tipo → 4n'],
    ['6. Estados', 'Modos de funcionamiento y transiciones.', 'diagrama o tabla estado × evento'],
    ['7. Variables y tipos', 'Qué hay que recordar entre eventos y su máximo.', 'declaraciones'],
    ['8. Tiempo', 'Plazos a tics (parte II).', 'N = f × t con tipo'],
    ['9. Rutinas', 'Qué hace cada una, en una frase.', 'lista'],
    ['10. Código C', 'Escribir las rutinas y el main.', 'código'],
    ['11. Explicar', 'Un comentario por bloque.', 'comentarios'],
    ['12. 8086', 'Si lo piden: traducir con PROC FAR, PUSH/POP, CS:, IRET.', 'código asm'],
    ['13. Simular', 'Recorrer un caso normal a mano.', 'traza'],
    ['14. Casos límite', 'Justo en el plazo, evento en un estado inesperado, desborde.', 'lista'],
    ['15. Comparar', 'Con la solución oficial; anotar diferencias y erratas sin corregir en silencio.', 'nota'],
], 'small'))
chunk(18)

# ---------- 48 ----------
cap(48, 'Bomba de agua (Práctico 9, ej. 2): sondeo')
analisis([
    'Encender y apagar una bomba esperando la confirmación del sensor, con un LED que muestra el estado.',
    'Entrada: sensor (bit 0). Salidas: orden (bit 2) y LED (bit 4).',
    'BOMBA, 8 bits, <b>lectura/escritura normal</b>: hay que leer, enmascarar y escribir para no pisar otros bits.',
    'El sensor cambia después de la orden.',
    '<b>Ninguna.</b> La letra no menciona interrupciones: es sondeo.',
    'Apagada → encendiendo (esperar sensor = 1) → encendida; y al revés.',
    'Ninguna global: todo se lee del puerto.',
    'No hay plazos.',
    'activarBomba(), desactivarBomba(): procedimientos comunes (RET).',
    VER, 'orden, espera activa (sondeo), LED.', 'activarBomba PROC … RET (Práctico 10, ej. 1A).',
    'BOMBA = 00h → OR 04h → 04h; el sensor tarda; cuando lee 05h sale del loop y escribe 15h.',
    'Precedencia en <code>in(BOMBA) &amp; 0x01 != 1</code>; sensor que nunca confirma (loop infinito: la letra no pide timeout).',
    'Coincide con la idea oficial; la guía de otra herramienta inventaba una interrupción.'])
chunk(22)

# ---------- 49 ----------
cap(49, 'Caminador Fit-Flop (Taller 9, ej. 2; examen 22/07/2022)')
analisis([
    'Cinta de caminar: 3 botones fijan la velocidad; medir la velocidad real; alarma de lubricación a los 30 s; display.',
    'Entradas: botones, pulsos de la cinta. Salidas: motor, display, alarma.',
    'BOTONES solo lectura y <b>se borra al leer</b>; MOTOR, DISPLAY_HI, DISPLAY_LO solo escritura.',
    'Botón, pulso cada 10 cm, tic de 1 s.',
    'hay_boton(), cinta(), tiempo() a 1 Hz. Dedicada, en C (no se pide 8086).',
    'Motor apagado / motor encendido con plazo corriendo / plazo cumplido.',
    'pulsos (por segundo), segundos (16 bits), objetivo, alarma, plazo.',
    '1 Hz: 30 s = 30 tics. v [décimas] = 10p / 3 con la aproximación de la letra (cap. 19).',
    'cinta: contar; tiempo: medir, display, plazo; hay_boton: velocidad u parada.',
    VER, 'una sola lectura de BOTONES; armado de campos con desplazamientos.', 'No se pide.',
    'Botón 11 km/h → MOTOR = (110 &lt;&lt; 1) | 1 = DDh; a los 30 s con p = 30 → 100 décimas: difiere 10 &gt; 5 → alarma.',
    'Diferencia exactamente 0,5 km/h (5 décimas): "más de" no enciende. Botón detener con alarma: la apaga.',
    'Igual criterio que la solución del taller.'])
chunk(23)

# ---------- 50 ----------
cap(50, 'Escape de gas (Práctico 10, ej. 3): C y 8086')
analisis([
    'Si hay gas, prender el extractor; si dura más de 30 s, cerrar la válvula (y no reabrirla).',
    'Entrada: sensor de gas. Salidas: extractor y válvula.',
    'SENSOR solo lectura; ACCESORIO lectura/escritura (preservar bits reservados).',
    'Tic de 10 Hz (el sensor se consulta por sondeo dentro del timer).',
    'tiempo(), <b>tipo 9</b>: vector en 24h/26h; rutina en 3340Ah (cap. 37).',
    'Sin gas / con gas contando / con gas y válvula cerrada.',
    'gas, cerrada (char); ticks (short: 300 &gt; 255).',
    '10 Hz × 30 s = 300 tics; "más de 30 s" → <code>&gt; 300</code>.',
    'tiempo(): todo.', VER, 'detección del comienzo del escape, conteo, cierre único.',
    'Completo en la guía de examen (PUSH, CS:, IRET).',
    'Gas en t = 0: ticks 1, 2, … 301 → cierra en el tic 301 (30,1 s).',
    'Gas que se va y vuelve: ticks se reinicia. Sin gas con válvula cerrada: sigue cerrada.',
    'Equivalente a la del práctico.'])
chunk(24)

# ---------- 51 ----------
cap(51, 'Velocidad crucero (examen 15/12/2025, P2): dedicada')
analisis([
    'Mantener una velocidad objetivo; frenar según la distancia al auto de adelante; alarma si está a menos de 3 m.',
    'Entradas: velocidad pedida, radar, vueltas de rueda. Salida: CRUCERO (acelerar/frenar, alarma).',
    'VEL_OBJ se pierde al leer; RADAR se lee cuando se quiera; CRUCERO solo escritura.',
    'seteoVel, vuelta (2 m), tic a 20 kHz.',
    'seteoVel(), vuelta(), tiempo(). Dedicada: el radar se sondea en el main (reacción instantánea).',
    'Inactivo / activo / alarma.',
    'tics <b>unsigned long</b> (144000 para 1 km/h); velObj, velocidad, activo, alarma.',
    'v = 144000 / N km/h (cap. 19).',
    'vuelta: calcular v y reiniciar tics; tiempo: contar (saturar); main: radar y decisión.',
    VER, 'cálculo de v, objetivo momentáneo multiplicando antes de dividir.', 'No se pide.',
    'N = 1440 → 100 km/h; radar 15 m con objetivo 100 → 100 × 15 / 30 = 50 km/h.',
    'Radar 3 m exactos (zona 3–30); lectura no válida = sin auto; seteoVel con alarma: leer e ignorar.',
    'Erratas de la oficial listadas en el recuadro.'])
chunk(25)

# ---------- 52 ----------
cap(52, 'Receptor de mensajes (examen 11/02/2026, P1): no dedicada, C y 8086')
analisis([
    'Juntar 16 bytes; si entre dos bytes pasan 20 ms o más, descartar lo recibido y el byte tardío.',
    'Entrada: bytes. Salida: el mensaje completo en 16 puertos.',
    'MENSAJE_ENTRADA solo lectura, se borra al leer; MENSAJE_SALIDA…+15 solo escritura.',
    'Llega un byte; tic de 1 ms.',
    'nuevoByte() <b>tipo 40</b> (A0h/A2h); tiempo() <b>tipo 8</b> (20h/22h). <b>No dedicada</b>: main instala y retorna.',
    'Esperando primer byte / recibiendo (recibidos = 1…15).',
    'mensaje[16], recibidos (char), tics (short, satura en 20).',
    '1 kHz × 20 ms = 20 tics; criterio oficial <code>tics &gt;= 20</code>.',
    'tiempo: contar; nuevoByte: leer una vez, validar, guardar, emitir.',
    VER, 'descarte, reinicio de tics en cada byte, emisión al 16.º.', 'Completo en la guía de examen.',
    'Bytes cada 5 ms: tics = 5 en cada uno; al 16.º se escriben los 16 puertos.',
    'Exactamente 20 tics: se descarta (criterio oficial). Byte tardío con recibidos = 0: es el primero, se acepta.',
    'Erratas de la oficial listadas (DUP).'])
chunk(26)

# ---------- 53 ----------
cap(53, 'Máquina expendedora SnackArk (examen 23/07/2026, P1)')
analisis([
    'Elegir producto, cobrar con monedas y entregar girando un cilindro 5 s. Cancelar devuelve las monedas; 5 min sin monedas termina la venta (la solución guarda lo cobrado en la caja).',
    'Entradas: producto, monedas, confirmar, cancelar. Salidas: cilindro, display, caja/devolución.',
    'VALOR_MONEDA, PRODUCTO (se borra) solo lectura; CTRL_CILINDRO, CTRL_MONEDA, DISPLAY solo escritura.',
    'confirmar, cancelar, moneda, tic de 1 Hz.',
    'confirmar(), cancelar(), moneda(), reloj(). La letra no dice si es dedicada: lógica en rutinas sirve para los dos casos.',
    'LIBRE → COBRANDO → ENTREGA → LIBRE (ver la tabla del cap. 47).',
    'estado, saldo, producto (char); ticks (short).',
    '1 Hz: 5 min = 300 tics; entrega 5 tics.',
    'cada rutina actúa solo en su estado.', VER, 'tabla estado × evento.', 'No se pide.',
    'confirmar(3) → COBRANDO; monedas hasta cubrir → ENTREGA; 5 tics → LIBRE.',
    'Moneda en LIBRE o ENTREGA: devolverla. Moneda que pasa el saldo: no hay vuelto en la letra.',
    'Erratas de la oficial listadas.'])
chunk(27)

# ---------- 54 ----------
cap(54, 'Balanza (examen 23/07/2025, P2): no dedicada')
analisis([
    'Recibir tramas STX, Estado, 5 dígitos de peso, 5 de tara, ETX; mostrar el peso neto en 5 displays de 7 segmentos.',
    'Entrada: bytes de la balanza. Salida: 5 displays.',
    'BALANZA solo lectura; PESO_NETO+0…+4 solo escritura (bit 7 enciende, n = 4 es el más significativo).',
    'Llega un byte.',
    'datoBalanza(). <b>No dedicada</b>: main apaga displays, instala y retorna.',
    'E_STX → E_ESTADO → E_PESO (5) → E_TARA (5) → E_ETX; error vuelve a E_STX.',
    'estado, est, n (char); peso[5], tara[5]; neto <b>unsigned long</b> (hasta 99999).',
    'No hay plazos.',
    'datoBalanza: máquina de estados + mostrar.', VER, 'validación de formato, armado del número, dígitos significativos.', 'No se pide.',
    '\'45300\' − \'12000\' (dígito menos significativo primero) = 354 − 21 = 333: los dos displays más significativos quedan apagados y los tres de menor peso muestran 3, 3, 3 (verificado compilando el C con funciones simuladas).',
    'Neto 0: un solo 0. Estado con bit 1, 2 o 3 en 1 (máscara 0Eh): no mostrar. Byte que no es dígito: error.',
    'Byte Estado solo en solExAC202507.pdf; erratas listadas.'])
chunk(28)

# ---------- 55 ----------
cap(55, 'Cartel de LEDs carteLED (examen 13/02/2025, P2): dedicada')
analisis([
    'Mostrar un texto de 32 caracteres que se desplaza en un cartel de 8 × 128 LEDs, refrescando una columna por tic.',
    'Entrada: teclado. Salidas: COLUMNA y LEDS.',
    'CARACTER solo lectura; COLUMNA (7 bits) y LEDS solo escritura.',
    'Tecla, tic de 400 kHz.',
    'teclado(), tiempo(). Dedicada.',
    'Sin estados explícitos: posición de inicio circular.',
    'texto[192], nuevo[32], inicio, col (char); tics <b>unsigned long</b>.',
    '400 kHz × 0,25 s = 100 000 tics; 32 × 6 = 192 columnas.',
    'tiempo: refrescar una columna y correr cada 100 000 tics; teclado: juntar 32 y reemplazar.',
    VER, 'índice circular (inicio + col) % 192.', 'No se pide.',
    'col recorre 0…127; tras 100 000 tics inicio pasa de 0 a 1.',
    'inicio = 191: (191 + 127) % 192 = 126. Teclas que llegan mientras se muestra: buffer aparte.',
    'Erratas de la oficial listadas.'])
chunk(29)

# ---------- 56 ----------
cap(56, 'DMA (segundo parcial 25/11/2025): no dedicada')
analisis([
    'Programar transferencias DMA y saber cuándo terminó.',
    'Entradas: bytes transferidos. Salidas: direcciones y control del DMA.',
    'Direcciones y control solo escritura (escribir CONTROL arranca); CANT_BYTES solo lectura.',
    'Interrupción cada 1 KB y al final.',
    'transferencia() <b>tipo 15</b> (3Ch/3Eh). No dedicada.',
    'Libre / transfiriendo.', 'faltan (short).', 'No hay plazos.',
    'programarDMA: rechaza si está ocupado; transferencia: descuenta.', VER,
    'cantidad en bits 14..0: máscara <b>7FFFh</b>.', 'No se pide.',
    'n = 3000: interrupciones con 1024, 1024, 952 → faltan 0.',
    'Llamar a programarDMA con una transferencia en curso: devuelve 0.',
    'La oficial usa la máscara 0xEFFF, que borra el bit 12 y no el 15: error documentado.'])
chunk(30)

# ---------- 56b ----------
cap('56b', 'Ejercicios chicos del Práctico 10, con diagramas y animación')
p('Son los ejercicios cortos que se repiten en los exámenes como parte de un problema grande: instalar una rutina en el vector, definir variables con <code>db</code>, <code>dw</code> y <code>dup</code>, y una máquina de estados de caracteres. Las letras son del Práctico 10 (<code>Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/Practico10.pdf</code>, oficial). Las soluciones de la carpeta de Drive «Practicos_Resueltos_Estudiantes» son de estudiantes, <b>no oficiales</b> y tienen errores que se marcan abajo. Todo el assembler de esta sección se ensambló con NASM y se ejecutó en un emulador 8086 para comprobar los resultados.')
h3('Instalar una rutina: el vector paso a paso')
raw(table(['Paso', 'Qué hacés', 'Ejemplo: tipo 4, rutina en 41024h'], [
    ['1', 'Posición en el vector = 4 × tipo. Ahí va el IP; dos bytes después, el CS.', '4 × 4 = 10h → IP en 00010h, CS en 00012h'],
    ['2', 'Partir la dirección física en CS:IP con CS × 16 + IP = dirección. Hay muchos pares válidos: elegí uno que dé IP entre 0000h y FFFFh.', '4000h × 16 + 1024h = 41024h'],
    ['3', 'CLI, apuntar ES a 0, escribir IP y CS con <code>mov word ptr es:[...]</code>, STI.', 'código de abajo'],
], 'small'))
widget('ivt')
raw(code('''cli
xor ax, ax                      ; ES = 0: el vector está en 00000h-003FFh
mov es, ax
mov word ptr es:[10h], 1024h    ; IP del tipo 4
mov word ptr es:[12h], 4000h    ; CS del tipo 4
sti
''', 'asm'))
raw(table(['Ejercicio', 'Tipos', 'Posición en el vector', 'CS:IP elegido', 'Comprobación'], [
    ['1B', '4', '10h y 12h', '4000h:1024h', '40000h + 1024h = 41024h'],
    ['3C', '9', '24h y 26h', '3340h:000Ah', '33400h + 000Ah = 3340Ah'],
    ['4C', '13 y 14', '34h/36h y 38h/3Ah', '5590h:0000h y 5590h:070Ch', '55900h y 55900h + 070Ch = 5600Ch'],
    ['5b', '15 y 16', '3Ch/3Eh y 40h/42h', '5500h:OFFSET_FLANCO y 5500h:OFFSET_TIMER', 'los dos CS valen 5500h; los IP son los desplazamientos de las rutinas dentro de ese segmento'],
], 'small'))
raw(box('key', 'Ejercicio 4C: «el mismo CS en las dos posiciones»', '<p>Las rutinas están en 55900h y 5600Ch. Con CS = 5590h el primer IP vale 0000h y el segundo 070Ch. Sirve cualquier CS entre 4601h y 5590h: por debajo de 4601h el segundo IP no entraría en 16 bits y por encima de 5590h el primero sería negativo.</p>'))
h3('Variables con db, dw y dup (ejercicio 0.2)')
raw(table(['C', 'Assembler', 'Bytes', 'Desplazamiento'], [
    ['<code>char car;</code>', '<code>car DB 0</code>', '1', '0'],
    ['<code>short num;</code>', '<code>num DW 0</code>', '2', '1'],
    ['<code>char nombre[24];</code>', '<code>nombre DB 24 DUP(0)</code>', '24', '3'],
    ['<code>fecha fechas[100];</code> con <code>fecha</code> = año (2) + mes (1) + día (1)', '<code>fechas DB 400 DUP(0)</code>', '4 × 100 = 400', '27'],
], 'small'))
raw(table(['Campo de fechas[i]', 'Desplazamiento desde fechas', 'Tamaño'], [
    ['año', '4 × i', '2 bytes (palabra)'], ['mes', '4 × i + 2', '1 byte'], ['día', '4 × i + 3', '1 byte'],
], 'small'))
p('Para <code>fechas[90]</code> el desplazamiento es 4 × 90 = 360, por eso se escribe en <code>fechas+360</code>, <code>fechas+362</code> y <code>fechas+363</code>.')
raw(code('''cargarFechas proc
    push ax
    push bx
    push cx
    mov bx, offset fechas       ; BX recorre el arreglo, 4 bytes por fecha
    mov cx, 10                  ; 10 fechas
    mov al, 1                   ; día 1
_otra:
    mov word ptr [bx], 2026     ; año
    mov byte ptr [bx+2], 1      ; mes = enero
    mov [bx+3], al              ; día
    inc al
    add bx, 4                   ; siguiente fecha
    loop _otra
    mov word ptr [fechas+360], 2026   ; fechas[90] = 2026-09-25
    mov byte ptr [fechas+362], 9
    mov byte ptr [fechas+363], 25
    pop cx
    pop bx
    pop ax
    ret
cargarFechas endp
''', 'asm'))
p('Según el ensamblador, la dirección de una etiqueta se escribe <code>offset fechas</code> o solo <code>fechas</code>. Resultado comprobado: fechas[0] = 2026-01-01, fechas[1] = 2026-01-02, fechas[9] = 2026-01-10, fechas[10] queda en 0 y fechas[90] = 2026-09-25.')
h3('Receptor de mensajes STX canal texto ETX (ejercicio 2)')
raw(table(['Estado', 'Llega…', 'Qué hace', 'Pasa a'], [
    ['NO_MSG', 'STX', 'empieza un mensaje', 'ESP_CANAL'], ['NO_MSG', 'otra cosa', 'nada', 'NO_MSG'],
    ['ESP_CANAL', 'canal 1 a 10', 'el mensaje es de interés', 'EN_MSG'], ['ESP_CANAL', 'canal 0 u otro valor', 'se ignora todo el mensaje', 'NO_MSG'],
    ['EN_MSG', 'ETX', 'fin del mensaje', 'NO_MSG'], ['EN_MSG', 'carácter de texto', 'se guarda en la cola circular', 'EN_MSG'],
], 'small'))
raw(code('''#define NO_MSG 0
#define ESP_CANAL 1
#define EN_MSG 2
// No dedicada: las variables son globales, no registros de la CPU.
int estado = NO_MSG;
char cola[1024]; int fin = 0;

void nuevoChar() {
    char c = in(MENSAJE);
    if (estado == NO_MSG) {
        if (c == STX) estado = ESP_CANAL;
    } else if (estado == ESP_CANAL) {
        if (c >= 1 && c <= 10) estado = EN_MSG;   // el canal 0 se descarta
        else estado = NO_MSG;
    } else {                                      // EN_MSG
        if (c == ETX) estado = NO_MSG;
        else { cola[fin] = c; fin = (fin + 1) % 1024; }
    }
}
''', 'c'))
traza(['Carácter', 'Estado antes', 'Estado después', 'Cola'], [
    ['STX', 'NO_MSG', 'ESP_CANAL', '—'], ['3', 'ESP_CANAL', 'EN_MSG', '—'], ['H', 'EN_MSG', 'EN_MSG', 'H'], ['i', 'EN_MSG', 'EN_MSG', 'H i'],
    ['ETX', 'EN_MSG', 'NO_MSG', 'H i'], ['STX', 'NO_MSG', 'ESP_CANAL', 'H i'], ['0', 'ESP_CANAL', 'NO_MSG (canal 0)', 'H i'],
    ['x', 'NO_MSG', 'NO_MSG', 'H i (no se guarda)'], ['ETX', 'NO_MSG', 'NO_MSG', 'H i'],
], 'Dos mensajes seguidos: el de canal 3 se guarda y el de canal 0 no.')
h3('Errores en las soluciones de estudiantes (no oficiales)')
raw(table(['Dónde', 'Qué dice la solución', 'Qué corresponde'], [
    ['Ej. 1B, instalación', '«La posición 4 del vector es 0x16», con IP en 16h y CS en 18h.', 'Cada entrada ocupa 4 bytes: 4 × 4 = 10h. IP en 10h y CS en 12h.'],
    ['Ej. 3C, instalación', 'IP en <code>es:[0x36]</code> y CS en <code>es:[0x38]</code> para el tipo 9.', '4 × 9 = 24h: IP en 24h y CS en 26h. Además falta <code>word ptr</code> en esos <code>mov</code>.'],
    ['Teclado con buffer', '<code>(in(ESTADO_TECLADO) &amp; 0x80) == 1</code>', 'Con la máscara 0x80 el resultado es 0 o 80h, nunca 1. Hay que comparar contra 0.'],
    ['Bomba (C)', '<code>in(BOMBA) &amp; 0x01 != 1</code>', 'Precedencia: <code>!=</code> va antes que <code>&amp;</code>. Con paréntesis: <code>(in(BOMBA) &amp; 0x01) != 1</code>. Ver capítulo 48.'],
    ['Lámpara de 45 s', '<code>if (estado = ENCENDIDA)</code> y <code>if (seg = 0)</code>', 'Es una asignación, no una comparación: va <code>==</code>.'],
    ['Rutinas con disable()/enable()', 'Cada rutina empieza con <code>disable()</code> y termina con <code>enable()</code>.', 'En el 8086 la entrada ya pone IF en 0 y el IRET lo restaura: no hace falta salvo que el enunciado lo pida.'],
    ['Receptor (assembler)', '<code>cmp al, 0</code> seguido de <code>JL</code> para validar el canal.', '<code>JL</code> salta si es menor que 0, y el canal 0 pasa y se guardaría. Hay que descartarlo: canal 1 a 10.'],
], 'small'))
