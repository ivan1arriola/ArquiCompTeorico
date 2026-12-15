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
