PROC imgListaToArreglo
    PUSH BP
    MOV  BP, SP                   ; [BP+4] = imgArr, [BP+6] = imgLista
    PUSH AX                       ; preservar todos los registros que se usan
    PUSH BX
    PUSH CX
    PUSH DX
    PUSH SI
    PUSH DI
    MOV  SI, [BP + 6]             ; SI = imgLista
    MOV  DI, [BP + 4]             ; DI = imgArr
    MOV  CH, ES:[SI]              ; CH = largo = imgLista->largo
    MOV  CL, ES:[SI + 1]          ; CL = ancho = imgLista->ancho
    MOV  AL, CL
    MUL  CH                       ; AX = ancho * largo (cantidad de píxeles)
    XOR  DX, DX                   ; DX = i = 0
for:
    CMP  DX, AX                   ; i < largo * ancho ?
    JGE  finfor
    MOV  BX, DX                   ; BX = i
    ADD  BX, BX                   ; BX = 2i
    ADD  BX, DX                   ; BX = 3i (cada píxel ocupa 3 bytes)
    MOV  BYTE PTR ES:[DI + BX + 2], 255   ; pixeles[i].r = 255 (el arreglo empieza en DI+2)
    MOV  BYTE PTR ES:[DI + BX + 3], 255   ; pixeles[i].g = 255
    MOV  BYTE PTR ES:[DI + BX + 4], 255   ; pixeles[i].b = 255
    INC  DX                       ; i++
    JMP  for
finfor:
    MOV  BX, ES:[SI + 2]          ; BX = pixel = imgLista->pixeles
while:
    CMP  BX, 0                    ; pixel != NULL ?
    JE   fin                      ; si es NULL, se termina
    MOV  AL, ES:[BX + 3]          ; AL = col = pixel->columna
    MOV  DL, ES:[BX + 4]          ; DL = fila = pixel->fila
    XOR  DH, DH                   ; DX = fila (16 bits)
    MUL  CH                       ; AX = col * largo
    ADD  AX, DX                   ; AX = indice = col * largo + fila
    MOV  SI, AX                   ; SI = indice (imgLista ya no hace falta)
    ADD  SI, SI                   ; SI = 2 * indice
    ADD  SI, AX                   ; SI = 3 * indice
    ADD  SI, DI                   ; SI = DI + 3 * indice
    MOV  DL, ES:[BX]              ; DL = pixel->px.r
    MOV  ES:[SI + 2], DL          ; pixeles[indice].r = DL
    MOV  DL, ES:[BX + 1]          ; DL = pixel->px.g
    MOV  ES:[SI + 3], DL          ; pixeles[indice].g = DL
    MOV  DL, ES:[BX + 2]          ; DL = pixel->px.b
    MOV  ES:[SI + 4], DL          ; pixeles[indice].b = DL
    MOV  BX, ES:[BX + 5]          ; pixel = pixel->sig
    JMP  while
fin:
    MOV  BX, [BP + 2]             ; BX = IP de retorno
    MOV  [BP + 6], BX             ; se copia encima de imgLista (el parámetro más profundo)
    POP  DI                       ; restaurar en orden inverso (BX recupera su valor acá)
    POP  SI
    POP  DX
    POP  CX
    POP  BX
    POP  AX
    POP  BP
    ADD  SP, 4                    ; saltear el IP viejo y imgArr
    RET                           ; desapila el IP copiado: los parámetros quedan retirados
ENDP
