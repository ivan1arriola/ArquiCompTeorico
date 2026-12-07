import re
MES={'01':'ene.','02':'feb.','03':'mar.','07':'jul.','12':'dic.'}
def origen(f):
    b=f.split('/')[-1].replace('.pdf','').strip()
    m=re.search(r'(20\d\d)(\d{2})(\d{2})?',b)
    if 'SimEx' in b: return 'Simulacro de examen feb. 2021'
    if b.startswith(('solEx','letEx')) and m: return f"Examen {MES.get(m.group(2),m.group(2))} {m.group(1)}"
    if 'SegundoParcial' in b or 'Segundo Parcial' in b:
        y=re.search(r'20\d\d',b).group(0); return f"2.º parcial {y}"
    if 'PrimerParcial' in b:
        y=re.search(r'20\d\d',b).group(0); return f"1.er parcial {y}"
    if b.startswith('solParcial') or b.startswith('letraParcial'):
        return 'Parcial '+re.search(r'20\d\d',b).group(0)
    if 'Taller_Prep' in b:
        return ('Taller de preparación del 1.er parcial 2024' if 'Primer' in b else 'Taller de preparación del 2.º parcial 2024')
    if 'simulacro_primer' in b: return 'Simulacro del 1.er parcial 2024'
    if 'parcialPrueba' in b: return 'Parcial de prueba (sin año)'
    return b
