# Verificación de máscaras

Se comprobaron en JavaScript todos los 65.536 valores de un registro de 16 bits y, para cada uno, las 128 sustituciones posibles del campo 8..2: 8.388.608 casos. Se conservan los bits exteriores y se recupera el valor escrito. Resultado: correcto. Ejemplo 0xA5B4: extracción 109; sustitución por 0x12: 0xA448. También se comprobó que 0x7FFF selecciona los 15 bits bajos y 0xEFFF no.

El archivo C reproduce las propiedades con assert. No se ha ejecutado el compilador C en esta sesión.
