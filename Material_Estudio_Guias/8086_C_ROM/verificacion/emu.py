"""Ejecuta fragmentos 8086 (modo real 16 bits) con unicorn+keystone y muestra registros y flags.
Uso: python3 emu.py  (corre la lista EJEMPLOS)"""
from unicorn import Uc, UC_ARCH_X86, UC_MODE_16
from unicorn.x86_const import *
from keystone import Ks, KS_ARCH_X86, KS_MODE_16

REGS = {"AX": UC_X86_REG_AX, "BX": UC_X86_REG_BX, "CX": UC_X86_REG_CX, "DX": UC_X86_REG_DX,
        "SI": UC_X86_REG_SI, "DI": UC_X86_REG_DI, "BP": UC_X86_REG_BP, "SP": UC_X86_REG_SP,
        "DS": UC_X86_REG_DS, "ES": UC_X86_REG_ES, "SS": UC_X86_REG_SS}
FL = [("CF", 0), ("PF", 2), ("AF", 4), ("ZF", 6), ("SF", 7), ("TF", 8), ("IF", 9), ("OF", 11)]
CODE = 0x1000


def run(asm, init=None, mem=None, show=("AX",), dump=None):
    ks = Ks(KS_ARCH_X86, KS_MODE_16)
    enc, _ = ks.asm(asm, CODE)
    mu = Uc(UC_ARCH_X86, UC_MODE_16)
    mu.mem_map(0, 0x110000)
    mu.mem_write(CODE, bytes(enc))
    mu.reg_write(UC_X86_REG_SP, 0x0100)
    mu.reg_write(UC_X86_REG_SS, 0x2000)
    mu.reg_write(UC_X86_REG_DS, 0x3000)
    mu.reg_write(UC_X86_REG_ES, 0x3000)
    mu.reg_write(UC_X86_REG_EFLAGS, 0x0002)
    for k, v in (init or {}).items():
        if k == "FLAGS":
            mu.reg_write(UC_X86_REG_EFLAGS, v)
        else:
            mu.reg_write(REGS[k], v)
    for addr, data in (mem or {}).items():
        mu.mem_write(addr, bytes(data))
    mu.emu_start(CODE, CODE + len(enc))
    out = {r: hex(mu.reg_read(REGS[r])) for r in show}
    f = mu.reg_read(UC_X86_REG_EFLAGS)
    flags = " ".join(f"{n}={(f >> b) & 1}" for n, b in FL)
    res = f"{out}  {flags}"
    if dump:
        a, n = dump
        res += "  mem[%s]=%s" % (hex(a), mu.mem_read(a, n).hex(" "))
    return res


if __name__ == "__main__":
    import sys
    exec(open(sys.argv[1]).read())
