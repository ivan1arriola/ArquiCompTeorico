import sys, random; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from asm8086 import *; from unicorn import *; from unicorn.x86_const import *
src=open(sys.argv[1]).read()
code="push word 0x4000\npush word 0x0100\ncall imgListaToArreglo\nhlt\n"+src
enc=ensamblar(a_nasm(code),0x1000)
fallos=0
for t in range(200):
    largo=random.randint(1,12); ancho=random.randint(1,12)
    mem=bytearray(0x10000)
    # imgArr en 0x0100 con basura, imgLista en 0x4000
    mem[0x100]=largo; mem[0x101]=ancho
    for k in range(3*largo*ancho): mem[0x102+k]=random.randint(0,255)
    mem[0x4000]=largo; mem[0x4001]=ancho
    # nodos en 0x5000..
    usados=random.sample([(c,f) for c in range(256) for f in range(256) if c*largo+f<largo*ancho], k=min(random.randint(0,15), largo*ancho))
    prev=0x4002; off=0x5000; esperado=[(255,255,255)]*(largo*ancho)
    for (c,f) in usados:
        px=(random.randint(0,255),random.randint(0,255),random.randint(0,255))
        mem[off:off+3]=bytes(px); mem[off+3]=c; mem[off+4]=f; mem[off+5:off+7]=b'\0\0'
        mem[prev:prev+2]=off.to_bytes(2,'little'); prev=off+5
        esperado[c*largo+f]=px; off+=7
    if not usados: mem[0x4002:0x4004]=b'\0\0'
    mu=Uc(UC_ARCH_X86,UC_MODE_16); mu.mem_map(0,0x100000)
    mu.mem_write(0x1000,enc); mu.mem_write(0x20000,bytes(mem))
    regs={UC_X86_REG_AX:0x1111,UC_X86_REG_BX:0x2222,UC_X86_REG_CX:0x3333,UC_X86_REG_DX:0x4444,UC_X86_REG_SI:0x5555,UC_X86_REG_DI:0x6666,UC_X86_REG_BP:0x7777}
    for r,v in regs.items(): mu.reg_write(r,v)
    mu.reg_write(UC_X86_REG_ES,0x2000); mu.reg_write(UC_X86_REG_SS,0x3000); mu.reg_write(UC_X86_REG_SP,0x8000)
    try: mu.emu_start(0x1000,0x1000+len(enc),count=200000)
    except UcError as e: fallos+=1; continue
    m=mu.mem_read(0x20000,0x10000)
    got=[tuple(m[0x102+3*i:0x105+3*i]) for i in range(largo*ancho)]
    ok = got==esperado and all(mu.reg_read(r)==v for r,v in regs.items()) and mu.reg_read(UC_X86_REG_SP)==0x8000
    if not ok: fallos+=1
print("casos:",200,"fallos:",fallos)
