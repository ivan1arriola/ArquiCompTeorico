import re, csv, sys
sys.path.insert(0,'Herramientas/libro'); from origen import origen
v6=open('Material_Estudio_V6/01_ES_e_Interrupciones/01_ES_e_Interrupciones.md').read().split('\n')
def tramo(a,b):  # líneas 1-indexadas inclusive
    t='\n'.join(v6[a-1:b])
    return re.sub(r'^(#{1,3}) ', lambda m:'#'+m.group(1)+' ', t, flags=re.M)
x86=tramo(147,205).replace('## El 8086 en los problemas de E/S','## Interrupciones en el 8086',1)
metodo=tramo(207,231).replace('## Método paso a paso','## Método',1)
ejer=tramo(232,626).replace('## Problemas de examen resueltos','## Ejercicios resueltos: problemas',1)
prac=tramo(627,651)
prac=prac.replace('| Exámenes 2020–2024 con E/S: feb. y jul. 2020; simulacro, feb., mar., jul. y dic. 2021; feb. y jul. 2022; feb., jul. y dic. 2023; feb. 2024 | `Pruebas_anteriores/…/20AA/` | oficial, en cada PDF |\n','')
nota=open('/tmp/n16_a.md').read()
# preguntas resueltas
preg='''
## Ejercicios resueltos: preguntas

### Ejercicio 16.A — Parcial 2019, Pregunta 3

::: consigna
Describa los pasos que realiza una CPU 8086 al recibir un pedido de interrupción.
:::

::: {.solucion etiqueta="Solución oficial"}
Un microprocesador 8086, al recibir un pedido de atención a la interrupción, realiza los siguientes pasos (en caso que las interrupciones estén habilitadas):

- Termina de ejecutar la instrucción actual (en realidad verifica la existencia del pedido al final de un ciclo de instrucción y antes de comenzar el siguiente).
- Obtiene el identificador de la interrupción suministrado por el dispositivo/controlador de interrupciones en el bus de datos, mediante la activación la señal INTA y realizando una lectura (el dispositivo/controlador de interrupciones coloca el identificador en el bus de datos en respuesta al INTA).
- Preserva las banderas del procesador y la dirección de la próxima instrucción a ejecutarse, salvando en el stack el valor actual de los registros FLAGS, CS e IP (en ese orden).
- Enmascara las interrupciones.
- Accede al vector de interrupciones utilizando el identificador como índice (realiza accesos a memoria, en las direcciones id_interrupt * 4 y id_interrupt * 4 + 2) para obtener el desplazamiento y segmento de la dirección de la primera instrucción de la rutina de servicio de la interrupción.
- Realiza un jump far a la dirección obtenida en el vector de interrupciones.
:::

La misma pregunta, con pocas variantes, aparece en el Examen de diciembre de 2011 (P2), marzo de 2015 (P1), diciembre de 2017 (P1), diciembre de 2023 (P2), el Parcial 2011 (P5 a), el 2.º parcial 2022 (P4) y el 2.º parcial 2026 (P4 b).

### Ejercicio 16.B — Parcial 2018, Pregunta 3

::: consigna
En una máquina 8086, en la dirección de memoria de 20 bits 0xA12C7 se encuentra la rutina que atiende la interrupción de identificador 16. Indique las direcciones de memoria relevantes del vector de interrupciones. Especifique el contenido que deben tener las direcciones de memoria para que el vector de interrupciones esté configurado correctamente.
:::

::: {.solucion etiqueta="Solución oficial"}
La dirección donde se encuentra la rutina se almacena en el vector de interrupciones en 4 bytes. La dirección más baja corresponde al desplazamiento de la rutina, mientras que la más alta corresponde al segmento. Como cada posición del vector ocupa 4 bytes, la interrupción de identificador 16 comienza en la dirección 64 = 0x40. Luego, la dirección absoluta 0xA12C7 se puede escribir como `0xA000:[0x12C7]`. Por lo tanto, en el vector de interrupciones se verá lo siguiente:

| Dirección | Contenido | Significado |
|---|---|---|
| 0x40 | C7 | parte baja del desplazamiento |
| 0x41 | 12 | parte alta del desplazamiento |
| 0x42 | 00 | parte baja del segmento |
| 0x43 | A0 | parte alta del segmento |
:::

**Comprobación:** 0xA000 × 16 + 0x12C7 = 0xA0000 + 0x12C7 = 0xA12C7, y 16 × 4 = 64 = 0x40. El par segmento:desplazamiento no es único (por ejemplo, 0xA12C:0x0007 también sirve); cualquier par que dé 0xA12C7 es correcto. Las palabras se guardan con el byte menos significativo primero (*little endian*).

### Ejercicio 16.C — Examen de febrero de 2024, Pregunta 4

::: consigna
Describa el potencial problema que aparece cuando se conectan varias señales de solicitud de interrupción de controladores de E/S a una misma entrada de pedido de interrupción de la CPU que detecta por flanco.
:::

::: {.solucion etiqueta="Solución oficial"}
Cuando tenemos varios controladores conectados en "paralelo" (mediante un OR cableado) a una entrada de pedido de interrupción que detecta por flanco el problema que aparece es que hay pedidos que no van a ser detectados y si no se elabora una estrategia apropiada en la rutina de atención a la interrupción se corre el riesgo de dejar bloqueado el sistema de detección.

Esto ocurre porque el controlador de E/S que solicita una interrupción subirá su salida de pedido de 0 a 1, y suponiendo que en ese momento no hay ningún otro controlador solicitando se generará un flanco en la entrada de pedido de interrupción y el pedido será detectado. Pero si otro controlador sube su salida para solicitar interrupción antes que el primero haya sido atendido (y por consiguiente bajado su salida a 0), al ser un OR entre las señales de pedido, la entrada de pedido de interrupción seguirá en 1 y ningún flanco habrá sido generado y por tanto para la CPU el segundo pedido no existe.

Si se abandonara la rutina de atención enseguida de atender al primero que solicitó, el segundo seguiría manteniendo en 1 la entrada de pedido y por tanto bloqueando la detección de todo nuevo pedido, ya que no se detectarían flancos.
:::

Para sumar puntos se puede agregar la solución vista en clase: recorrer los controladores hasta dar una vuelta completa sin encontrar pedidos (16.6.2).
'''
# catálogo
filas=[]
for r in csv.DictReader(open('Proyecto/Catalogo/catalogo.tsv'),delimiter='\t'):
    caps=r['capitulos'].split(',')
    if '16' not in caps or 'DUP' in caps: continue
    t=r['arranque'].lower(); it=r['item']
    if it.startswith('Pregunta'):
        if 'vector' in t: sec='16.5 y 8086 (vector); ej. 16.B'
        elif 'flanco' in t: sec='16.4 y 16.6.2; ej. 16.C'
        elif 'identific' in t or 'determinar' in t or 'controlador está realizando' in t: sec='16.6'
        elif 'aislado' in t: sec='cap. 15 (a) y 16.2 (b)'
        elif 'assembler' in t: sec='8086 (vector) y capítulo X86'
        else: sec='16.5 y 8086; ej. 16.A'
    else:
        if 'dma' in t: sec='capítulo X86 (DMA) y Método'
        elif 'diseñar un controlador de interrupciones' in t or 'controlador de interrupciones enmascarables' in t: sec='16.6, 16.7 y capítulo 11 (diseño secuencial)'
        else: sec='Método y problemas resueltos'
    desc=re.sub(r'\s+',' ',r['arranque'])[:95].rstrip()+'…'
    import os as _o
    _l=origen(r['archivo']); _y=re.search(r'(20\d\d)',_l)
    _ms=['ene','feb','mar','abr','may','jun','jul','ago','set','sep','oct','nov','dic']
    _m=next((i for i,x in enumerate(_ms) if x+'.' in _l),10)
    k=(_y.group(1) if _y else '0')+'%02d'%_m
    filas.append((k, origen(r['archivo']), it, desc.replace('|','/'), sec))
filas=[f[1:] for f in sorted(filas,key=lambda f:f[0])]
tabla='| Origen | Ítem | Arranque de la letra | Dónde está el método |\n|--------|------|----------------------------|-----------|\n'+'\n'.join('| %s | %s | %s | %s |'%f for f in filas)
cat=f'''
## Del catálogo

Todas las preguntas y problemas del tema en el catálogo de parciales y exámenes (`Material_Curso/Pruebas_anteriores/`), {len(filas)} en total. Las soluciones oficiales están en el mismo PDF de cada evaluación.

{tabla}

: Preguntas y problemas de interrupciones y E/S con interrupciones en el catálogo.
'''
cab=f'''# Capítulo 16 · Interrupciones {{#cap-16}}

## En el examen

Es el tema con más peso en los problemas: en los seis exámenes más recientes (dic. 2024 a jul. 2026), **5 de los 12 problemas** fueron de E/S con interrupciones, y en todo el catálogo hay **{sum(1 for f in filas if not f[1].startswith('Pregunta'))} problemas y {sum(1 for f in filas if f[1].startswith('Pregunta'))} preguntas** del tema (tabla completa en "Del catálogo", al final del capítulo). El problema típico describe un dispositivo con puertos de solo lectura o solo escritura, una o más interrupciones (a veces un timer) y pide programar todas las rutinas en C y, a veces, compilarlas a 8086. Para aprobar hay que tener bien un problema entero y dos preguntas, así que este es el candidato natural a "problema seguro".

**Objetivos de aprendizaje 2026** (E/S [Uso] e Interrupciones [Evaluación]): *describir y comparar los distintos mecanismos de identificación de interrupciones* [Comprender]; *explicar las diferencias entre las técnicas de interacción con la E/S de polling e interrupciones* [Analizar]; *programar rutinas de atención a la interrupción e integrarlas de manera de resolver problemas que impliquen dispositivos de E/S e interacciones con el mundo físico* [Crear]. En "Arquitectura de estudio": *describir el mecanismo de atención a la interrupción en la arquitectura presentada en el curso* [Recordar] y *compilar programas a lenguaje ensamblador… incluyendo el manejo de la entrada/salida y las interrupciones* [Aplicar].

::: clave
**La idea en una frase.** Un problema de E/S se resuelve como una **máquina de estados**: las variables globales guardan el estado, cada rutina de interrupción es un evento que lo cambia, y las salidas se escriben con `out` en los puertos.
:::

## La Nota 16 completa

Lo que sigue es el texto íntegro de las *Notas de Teórico: Interrupciones* (archivo `Notas_16_Interrupciones_2026_v4.6.pdf`; la portada dice versión 4.4 – 2026), con sus figuras. Los recuadros intercalados son aportes que no están en la Nota.

'''
nota=re.sub(r'^(#{2,4}) ', lambda m:'#'+m.group(1)+' ', nota, flags=re.M)
res=tramo(653,664).replace('## Resumen de una página','## Resumen del capítulo',1)
fuentes=tramo(666,684).replace('## Fuentes','## Fuentes del capítulo',1)
fuentes+='''
- **Nota completa:** *Notas de Teórico: Interrupciones* (`Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/Notas_16_Interrupciones_2026_v4.6.pdf`), con figuras recortadas del PDF.
- **Clases (OpenFING):** Teórico 2022, clases 17 y 18 (`Material_Curso/OpenFING/Teorico_2022/2022_clase_17_interrupciones_1.md`, `2022_clase_18_interrupciones_2.md`); Teórico 2014, clase 18 (`Teorico_2014/2014_clase_18_interrupciones_2.md`); Práctico 2020, Prácticos 9 y 10. Marcas de tiempo en cada recuadro.
- **Libros:** Stallings, 8.ª ed., sec. 7.3–7.4, p. 225–233; Mano, 3.ª ed., sec. 11-5, p. 409–410; CS:APP, 3.ª ed., sec. 8.1.2, p. 762 (páginas impresas).
- **Preguntas resueltas:** `solParcial2019.pdf` (P3), `solParcial2018.pdf` (P3), `solExAC202402.pdf` (P4), con sus soluciones oficiales.
'''
out=cab+nota.strip()+'\n\n'+x86+'\n\n'+metodo+'\n\n'+ejer+'\n\n'+preg+'\n\n'+prac+'\n\n'+cat+'\n\n'+res+'\n\n'+fuentes+'\n'
open('Material_Estudio_Libro/capitulos/16_Interrupciones.md','w').write(out)
print(len(filas), 'filas')
