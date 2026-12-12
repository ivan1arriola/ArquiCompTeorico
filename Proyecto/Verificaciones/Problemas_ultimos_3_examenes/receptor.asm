mensaje        DB 16 DUP(0)              ; char mensaje[16]
bytesRecibidos DB 0                      ; char bytesRecibidos = 0
tics           DW 0                      ; short tics = 0

main PROC
     CLI                                 ; disable(): no interrumpir a medio instalar
     XOR  BX, BX
     MOV  ES, BX                         ; ES = 0000h: segmento del vector
     MOV  WORD PTR ES:[32], OFFSET tiempo     ; entrada 8: 8*4 = 32 (desplazamiento)
     MOV  WORD PTR ES:[34], SEGMENT tiempo    ;            32+2 = 34 (segmento)
     MOV  WORD PTR ES:[160], OFFSET nuevoByte ; entrada 40: 40*4 = 160
     MOV  WORD PTR ES:[162], SEGMENT nuevoByte
     STI                                 ; enable()
     RET                                 ; no dedicada: vuelve al sistema
main ENDP

tiempo PROC FAR
     INC  WORD PTR CS:[tics]             ; tics++
     CMP  WORD PTR CS:[tics], 20
     JLE  finTiempo
     MOV  WORD PTR CS:[tics], 20         ; saturar en 20 para que no desborde
finTiempo:
     IRET
tiempo ENDP

nuevoByte PROC FAR
     PUSH AX                             ; salvar lo que se usa (no dedicada)
     PUSH BX
     PUSH DX
     MOV  DX, MENSAJE_ENTRADA
     IN   AL, DX                         ; byte = IN(MENSAJE_ENTRADA)
     CMP  BYTE PTR CS:[bytesRecibidos], 0
     JE   guardar                        ; primer byte del mensaje: se acepta
     CMP  WORD PTR CS:[tics], 20
     JL   guardar                        ; llegó a tiempo
     MOV  BYTE PTR CS:[bytesRecibidos], 0 ; tarde: se descarta todo
     JMP  finNuevoByte
guardar:
     XOR  BX, BX
     MOV  BL, CS:[bytesRecibidos]        ; BX = índice
     MOV  CS:[mensaje + BX], AL          ; mensaje[bytesRecibidos] = byte
     INC  BYTE PTR CS:[bytesRecibidos]
     CMP  BYTE PTR CS:[bytesRecibidos], 16
     JNE  finNuevoByte
     MOV  BYTE PTR CS:[bytesRecibidos], 0 ; mensaje completo: reiniciar
     XOR  BX, BX                         ; i = 0
     MOV  DX, MENSAJE_SALIDA
copiar:
     MOV  AL, CS:[mensaje + BX]
     OUT  DX, AL                         ; OUT(MENSAJE_SALIDA + i, mensaje[i])
     INC  DX
     INC  BX
     CMP  BX, 16
     JNE  copiar
finNuevoByte:
     MOV  WORD PTR CS:[tics], 0          ; el plazo se mide desde este byte
     POP  DX                             ; orden inverso a los PUSH
     POP  BX
     POP  AX
     IRET
nuevoByte ENDP
