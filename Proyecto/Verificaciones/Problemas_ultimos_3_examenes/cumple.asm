cumpleDef:
     PUSH BP                     ; marco: BP apunta a la base de este llamado
     MOV  BP, SP                 ; [BP+2] = IP de retorno, [BP+4] = arb
     PUSH BX                     ; BX se usa para recorrer el nodo
     MOV  BX, [BP+4]             ; BX = arb (desplazamiento respecto de ES)
     MOV  AX, ES:[BX+4]          ; AX = arb->izq
     OR   AX, ES:[BX+2]          ; AX = izq | der (0 solo si los dos son NULL)
     JNZ  tieneHijos
     MOV  AL, 1                  ; hoja: return true
     JMP  fin
tieneHijos:
     CMP  WORD PTR ES:[BX+4], 0  ; izq == NULL ?
     JE   noCumple               ; un solo hijo -> false
     CMP  WORD PTR ES:[BX+2], 0  ; der == NULL ?
     JE   noCumple
     PUSH WORD PTR ES:[BX+4]     ; parámetro: arb->izq
     CALL cumpleDef
     POP  AX                     ; AL = cumpleDef(izq)
     CMP  AL, 0
     JE   fin                    ; corto circuito de &&: si izq falla, false
     PUSH WORD PTR ES:[BX+2]     ; parámetro: arb->der
     CALL cumpleDef
     POP  AX                     ; AL = cumpleDef(der) es el resultado
     JMP  fin
noCumple:
     MOV  AL, 0                  ; return false
fin:
     MOV  [BP+4], AX             ; el resultado reemplaza al parámetro
     POP  BX
     POP  BP
     RET                         ; el llamador hace POP del resultado
