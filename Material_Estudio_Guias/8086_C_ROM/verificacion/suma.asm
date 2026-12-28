start:
  mov bx, 0xBEEF
  mov ax, N_VALOR
  push ax
  call suma
  add sp, 2
  hlt
suma:
  push bp
  mov bp, sp
  push bx
  mov ax, [bp+4]
  cmp ax, 0
  jne recursivo
  jmp fin
recursivo:
  mov bx, ax
  dec ax
  push ax
  call suma
  add sp, 2
  add ax, bx
fin:
  pop bx
  pop bp
  ret
