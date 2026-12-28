import re,glob,os,sys
SRC=sys.argv[1]; OUT=sys.argv[2]
TEMAS=[("T01","Numeración y representación de datos","Notas 01 y 03"),
("T02","Códigos y detección y corrección de errores","Nota 02"),
("T03","Álgebra de Boole y circuitos combinatorios","Notas 04 y 05"),
("T04","Memorias ROM y RAM","Notas 06 y 09"),
("T05","Flip-flops, máquinas de estado y circuitos secuenciales","Notas 07, 08, 10 y 11"),
("T06","Von Neumann, organización de la CPU, RISC y CISC","Notas 12, 13 y 14"),
("T07","Intel 8086","Notas 8086"),
("T08","Entrada/salida e interrupciones","Notas 15 y 16"),
("T09","Pipeline","Nota 18"),
("T10","Jerarquía de memoria y caché","Nota 19")]
def clave(h):
    m=re.search(r'Examen (?:(\d\d)/)?(\d\d)/(\d{4})',h); return (int(m.group(3)),int(m.group(2)),int(m.group(1) or 0),h)
out=[]
for cod,nom,nota in TEMAS:
    s=open(os.path.join(SRC,cod+'.md')).read()
    ents=['### '+e.strip()+'\n' for e in re.split(r'^### ',s,flags=re.M) if e.strip()]
    ents.sort(key=lambda e:clave(e.split('\n')[0]))
    out.append(f"## {nom}\n\n*{nota} · {len(ents)} preguntas*\n\n"+'\n'.join(ents))
open(OUT,'w').write('\n'.join(out))
