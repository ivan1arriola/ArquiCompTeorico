import sys, re, random; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from asm8086 import *; from unicorn import *; from unicorn.x86_const import *
src=open(sys.argv[1]).read()
src=re.sub(r'(\w+)\s+DB\s+16\s+DUP\(0\)',r'\1: times 16 db 0',src,flags=re.I)
src=re.sub(r'^(\w+)\s+D([BW])\s+0',lambda m:m.group(1)+': d'+m.group(2).lower()+' 0',src,flags=re.M|re.I)
src=re.sub(r'(ES:\[\d+\]),\s*SEGMENT\s+\w+',r'\1, CS',src)
src=re.sub(r'OFFSET\s+','',src)
src=re.sub(r'^\s*(\w+)\s+PROC.*$',r'\1:',src,flags=re.M|re.I)
nas=a_nasm(src).replace('word [es:34], CS','word [es:34], cs')
nas=re.sub(r'(mov\s+word \[es:\d+\]),\s*cs',lambda m: m.group(0),nas,flags=re.I)
# 8086 no permite MOV mem, CS: lo hacemos via AX en la prueba
nas=re.sub(r'MOV\s+word \[es:(\d+)\], cs',r'push ax\nmov ax, cs\nmov word [es:\1], ax\npop ax',nas,flags=re.I)
def escenario(eventos):
    drv=['call main']+[('int 8' if e=='t' else 'int 40') for e,_ in eventos]+['hlt']
    code='MENSAJE_ENTRADA equ 0x60\nMENSAJE_SALIDA equ 0x70\njmp inicio\n'+nas+'\ninicio:\n'+'\n'.join(drv)
    enc=ensamblar(code,0)
    mu=Uc(UC_ARCH_X86,UC_MODE_16); mu.mem_map(0,0x100000); mu.mem_write(0x10000,enc)
    mu.reg_write(UC_X86_REG_CS,0x1000); mu.reg_write(UC_X86_REG_SS,0x3000); mu.reg_write(UC_X86_REG_SP,0xFFF0)
    cola=[v for e,v in eventos if e=='b']; salidas=[]
    def hin(uc,port,size,ud): return cola.pop(0)
    def hout(uc,port,size,val,ud): salidas.append((port,val))
    mu.hook_add(UC_HOOK_INSN,hin,None,1,0,UC_X86_INS_IN); mu.hook_add(UC_HOOK_INSN,hout,None,1,0,UC_X86_INS_OUT)
    def hint(uc,intno,ud):
        sp=uc.reg_read(UC_X86_REG_SP); ss=uc.reg_read(UC_X86_REG_SS)
        fl=uc.reg_read(UC_X86_REG_FLAGS)&0xFFFF; cs=uc.reg_read(UC_X86_REG_CS); ip=uc.reg_read(UC_X86_REG_IP)
        for v in (fl,cs,ip):
            sp=(sp-2)&0xFFFF; uc.mem_write(ss*16+sp,v.to_bytes(2,'little'))
        uc.reg_write(UC_X86_REG_SP,sp)
        off=int.from_bytes(uc.mem_read(intno*4,2),'little'); seg=int.from_bytes(uc.mem_read(intno*4+2,2),'little')
        uc.reg_write(UC_X86_REG_FLAGS,fl&~0x200)
        uc.reg_write(UC_X86_REG_CS,seg); uc.reg_write(UC_X86_REG_IP,off)
    mu.hook_add(UC_HOOK_INTR,hint)
    # empezar en 'inicio': buscar la dirección via símbolo -> recompilar con map es complejo; usamos jmp inicial
    mu.emu_start(0x10000,0x10000+len(enc),count=10**6)
    return salidas
def modelo(eventos):
    msg=[];n=0;tics=0;out=[]
    for e,v in eventos:
        if e=='t': tics=min(tics+1,20)
        else:
            if n>0 and tics>=20: n=0;msg=[]
            else:
                msg.append(v);n+=1
                if n==16: out+= [(0x70+i,b) for i,b in enumerate(msg)]; n=0;msg=[]
            tics=0
    return out
for t in range(100):
    ev=[]
    for k in range(random.randint(10,60)):
        ev += [('t',0)]*random.choice([0,1,5,19,20,21,25])
        ev.append(('b',random.randint(0,255)))
    assert escenario(ev)==modelo(ev),t
print('receptor 8086: 100 escenarios OK')
