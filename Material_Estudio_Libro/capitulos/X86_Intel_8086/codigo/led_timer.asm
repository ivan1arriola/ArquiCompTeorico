; 8086, sintaxis estilo MASM. Adaptación propia del ejercicio de clase.
; No es un ejecutable autónomo: ES_LED debe definirse, el entorno debe
; instalar y mantener residente el manejador y atender el PIC si corresponde.
cantTics db 0
estadoLED db 0
TIMER proc far
    push ax
    push dx
    inc byte ptr cs:[cantTics]
    cmp byte ptr cs:[cantTics],18
    jne fin
    mov byte ptr cs:[cantTics],0
    xor byte ptr cs:[estadoLED],1
    mov al,cs:[estadoLED]
    mov dx,ES_LED
    out dx,al
fin:
    pop dx
    pop ax
    iret
TIMER endp
