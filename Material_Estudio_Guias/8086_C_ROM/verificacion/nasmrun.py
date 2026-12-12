"""Ensambla con nasm (bits 16) y ejecuta en unicorn. Uso: python3 nasmrun.py archivo.asm [AX=..]"""
import subprocess, sys, tempfile, os
from unicorn import *
from unicorn.x86_const import *
def run(src, regs=None, mem=None, ss=0x2000, sp=0x0100, ds=0x3000):
    d = tempfile.mkdtemp(); a = os.path.join(d, "p.asm"); b = os.path.join(d, "p.bin")
    open(a, "w").write("bits 16\norg 0\n" + src)
    subprocess.run(["nasm", "-f", "bin", a, "-o", b], check=True)
    code = open(b, "rb").read()
    mu = Uc(UC_ARCH_X86, UC_MODE_16); mu.mem_map(0, 0x110000)
    CSB = 0x10000  # CS = 0x1000
    mu.mem_write(CSB, code)
    mu.reg_write(UC_X86_REG_CS, 0x1000); mu.reg_write(UC_X86_REG_SS, ss); mu.reg_write(UC_X86_REG_SP, sp)
    mu.reg_write(UC_X86_REG_DS, ds); mu.reg_write(UC_X86_REG_ES, ds)
    for k, v in (regs or {}).items(): mu.reg_write(getattr(sys.modules['unicorn.x86_const'], "UC_X86_REG_" + k), v)
    for ad, by in (mem or {}).items(): mu.mem_write(ad, bytes(by))
    st = {"min_sp": sp}
    def hk(uc, addr, size, ud):
        st["min_sp"] = min(st["min_sp"], uc.reg_read(UC_X86_REG_SP))
        if bytes(uc.mem_read(addr, 1)) == b"\xf4": uc.emu_stop()
    mu.hook_add(UC_HOOK_CODE, hk)
    mu.emu_start(CSB, CSB + len(code), count=200000)
    return mu, st
