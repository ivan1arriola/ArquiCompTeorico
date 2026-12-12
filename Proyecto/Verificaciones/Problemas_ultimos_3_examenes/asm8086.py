"""Traduce el assembler del curso (estilo MASM) a NASM y lo ensambla. Uso como módulo."""
import re, subprocess, tempfile, os
def a_nasm(src):
    out=[]
    for l in src.split('\n'):
        l=re.sub(r';.*','',l).rstrip()
        if re.match(r'^\s*(PROC|ENDP|\w+\s+PROC|\w+\s+ENDP)\b',l,re.I): continue
        l=re.sub(r'\b(WORD|BYTE)\s+PTR\s+(ES|CS|DS|SS):\[',lambda m:m.group(1).lower()+' ['+m.group(2).lower()+':',l,flags=re.I)
        l=re.sub(r'\b(WORD|BYTE)\s+PTR\s+\[',lambda m:m.group(1).lower()+' [',l,flags=re.I)
        l=re.sub(r'\b(ES|CS|DS|SS):\[',lambda m:'['+m.group(1).lower()+':',l,flags=re.I)
        out.append(l)
    return '\n'.join(out)
def ensamblar(src, org):
    d=tempfile.mkdtemp(); f=os.path.join(d,'a.asm')
    open(f,'w').write('bits 16\norg %d\n'%org+src)
    subprocess.run(['nasm','-f','bin','-o',f+'.bin',f],check=True)
    return open(f+'.bin','rb').read()
