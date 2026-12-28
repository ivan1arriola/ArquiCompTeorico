import sys
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from asm8086 import *; from unicorn import *; from unicorn.x86_const import *
import re
src='\n'.join(re.sub(r';.*','',l) for l in open(sys.argv[1]).read().split('\n'))
code="mov ax,0x2000\nmov es,ax\npush si\ncall cumpleDef\npop cx\nhlt\n"+src
enc=ensamblar(a_nasm(code),0x1000)
def correr(nodos,raiz):
    mu=Uc(UC_ARCH_X86,UC_MODE_16); mu.mem_map(0,0x100000)
    mu.mem_write(0x1000,bytes(enc))
    for off,(num,der,izq) in nodos.items():
        mu.mem_write(0x20000+off,num.to_bytes(2,'little')+der.to_bytes(2,'little')+izq.to_bytes(2,'little'))
    mu.reg_write(UC_X86_REG_SS,0x3000); mu.reg_write(UC_X86_REG_SP,0x8000); mu.reg_write(UC_X86_REG_SI,raiz)
    mu.reg_write(UC_X86_REG_BX,0x1234)
    minsp=[0x8000]
    def h(uc,addr,size,ud):
        sp=uc.reg_read(UC_X86_REG_SP); minsp[0]=min(minsp[0],sp)
    mu.hook_add(UC_HOOK_CODE,h)
    mu.emu_start(0x1000,0x1000+len(enc),count=100000)
    correr.consumo=0x8000-2-minsp[0]   # sin contar el PUSH del parámetro del llamador... se ajusta abajo
    correr.minsp=minsp[0]
    return mu.reg_read(UC_X86_REG_CL), mu.reg_read(UC_X86_REG_SP), mu.reg_read(UC_X86_REG_BX)
def ref(nodos,r):
    n,d,i=nodos[r]
    if not i and not d: return 1
    if i and d: return ref(nodos,i) and ref(nodos,d)
    return 0
import random
ok=0
for t in range(300):
    # árbol aleatorio
    nodos={}; cnt=[0]
    def nuevo(prof):
        off=0x10+6*cnt[0]; cnt[0]+=1; nodos[off]=None
        r=random.random()
        d=i=0
        if prof<6:
            if r<0.4: d=nuevo(prof+1); i=nuevo(prof+1)
            elif r<0.5: d=nuevo(prof+1)
            elif r<0.6: i=nuevo(prof+1)
        nodos[off]=(prof,d,i); return off
    raiz=nuevo(0)
    cl,sp,bx=correr(nodos,raiz)
    assert cl==ref(nodos,raiz) and sp==0x8000 and bx==0x1234,(t,cl,sp,bx)
    ok+=1
# peor caso de stack: "peine" de N=2M+1 nodos
for M in range(0,8):
    nodos={}; off=0x10
    prev=None
    # construir de abajo hacia arriba
    hoja=off; nodos[hoja]=(0,0,0); off+=6
    actual=hoja
    for k in range(M):
        h=off; nodos[h]=(0,0,0); off+=6
        p=off; nodos[p]=(0,h,actual); off+=6
        actual=p
    N=2*M+1
    cl,sp,bx=correr(nodos,actual)
    consumo=0x8000-correr.minsp   # bytes de stack usados desde antes del PUSH del parámetro
    print('N=%d resultado=%d consumo=%d formula 4(N+1)=%d'%(N,cl,consumo,4*(N+1)))
print("pruebas aleatorias OK:",ok)
