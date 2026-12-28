ES_LED equ 0x40
main:
  cli
  xor ax, ax
  mov es, ax
  mov word [es:32], timer
  mov word [es:34], cs
  mov byte [cs:led], 0
  mov dx, ES_LED
  mov al, 0
  out dx, al
  sti
  mov cx, 40          ; simulación: 40 tics del timer
lazo:
  pushf
  cli
  call far [es:32]
  loop lazo
  hlt
timer:
  push ax
  push dx
  inc byte [cs:tics]
  cmp byte [cs:tics], 18
  jne fin
  mov byte [cs:tics], 0
  xor byte [cs:led], 1
  mov al, [cs:led]
  mov dx, ES_LED
  out dx, al
fin:
  pop dx
  pop ax
  iret
tics db 0
led  db 0
