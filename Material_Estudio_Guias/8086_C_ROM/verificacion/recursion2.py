from nasmrun import *
src = open("suma.asm").read()
for n in (0, 1, 5):
    mu, st = run(src.replace("N_VALOR", str(n)))
    print("n =", n, "AX =", mu.reg_read(UC_X86_REG_AX), "BX =", hex(mu.reg_read(UC_X86_REG_BX)), "consumo (desde antes de push n) =", 0x100 - st["min_sp"], "bytes ; SP final", hex(mu.reg_read(UC_X86_REG_SP)))
