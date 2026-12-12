cumpleDef:
 PUSH BP
 MOV BP, SP
 PUSH BX
 MOV BX, [BP + 4]
 CMP WORD PTR ES:[BX + 4], 0
 JNE hijosNoNull
 CMP WORD PTR ES:[BX + 2], 0
 JNE hijosNoNull
 MOV AL, 1
 JMP fin
hijosNoNull:
 CMP WORD PTR ES:[BX + 4], 0
 JE noCumpleDef
 CMP WORD PTR ES:[BX + 2], 0
 JE noCumpleDef
 PUSH WORD PTR ES:[BX + 4]
 CALL cumpleDef
 POP AX
 CMP AL, 0
 JE fin
 PUSH WORD PTR ES:[BX + 2]
 CALL cumpleDef
 POP AX
 JMP fin
noCumpleDef:
 MOV AL, 0
fin:
 MOV [BP + 4], AX
 POP BX
 POP BP
 RET
