imgListaToArreglo:
     PUSH BP
     MOV  BP, SP                  ; [BP+4] = imgArr, [BP+6] = imgLista
     PUSH AX                      ; preservar todos los registros que se usan
     PUSH BX
     PUSH CX
     PUSH DX
     PUSH SI
     PUSH DI
     MOV  DI, [BP+4]              ; DI = imgArr
     MOV  SI, [BP+6]              ; SI = imgLista
     MOV  CL, ES:[SI]             ; CL = largo
     MOV  AL, ES:[SI+1]           ; AL = ancho
     MUL  CL                      ; AX = largo * ancho (cantidad de píxeles)
     MOV  DX, AX                  ; DX = contador del primer for
     MOV  BX, DI
     ADD  BX, 2                   ; BX = &imgArr->pixeles[0]
     CMP  DX, 0
     JE   finBlanco               ; imagen vacía: no hay nada que pintar
blanco:
     MOV  BYTE PTR ES:[BX], 255   ; pixeles[i].r = 255
     MOV  BYTE PTR ES:[BX+1], 255 ; pixeles[i].g = 255
     MOV  BYTE PTR ES:[BX+2], 255 ; pixeles[i].b = 255
     ADD  BX, 3                   ; siguiente píxel (3 bytes)
     DEC  DX
     JNZ  blanco
finBlanco:
     MOV  BX, ES:[SI+2]           ; BX = pixel = imgLista->pixeles
     XOR  DH, DH                  ; DX se usa como byte sin signo (DL)
recorrer:
     CMP  BX, 0                   ; while (pixel != NULL)
     JE   finLista
     MOV  AL, ES:[BX+3]           ; AL = pixel->columna
     MUL  CL                      ; AX = col * largo
     MOV  DL, ES:[BX+4]           ; DX = pixel->fila
     ADD  AX, DX                  ; AX = indice = col * largo + fila
     MOV  SI, AX
     SHL  SI, 1
     ADD  SI, AX                  ; SI = indice * 3
     ADD  SI, DI                  ; SI = &imgArr->pixeles[indice] - 2
     MOV  AL, ES:[BX]             ; copiar r
     MOV  ES:[SI+2], AL
     MOV  AL, ES:[BX+1]           ; copiar g
     MOV  ES:[SI+3], AL
     MOV  AL, ES:[BX+2]           ; copiar b
     MOV  ES:[SI+4], AL
     MOV  BX, ES:[BX+5]           ; pixel = pixel->sig
     JMP  recorrer
finLista:
     MOV  BX, [BP+2]              ; BX = IP de retorno (RET n no está en la cartilla)
     MOV  [BP+6], BX              ; se copia encima del parámetro más profundo
     POP  DI                      ; restaurar en orden inverso
     POP  SI
     POP  DX
     POP  CX
     POP  BX
     POP  AX
     POP  BP
     ADD  SP, 4                   ; saltear el IP viejo y el otro parámetro
     RET                          ; vuelve y quedan retirados los 2 parámetros (4 bytes)
