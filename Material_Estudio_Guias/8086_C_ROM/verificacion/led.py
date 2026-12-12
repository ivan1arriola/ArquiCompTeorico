from nasmrun import *
import nasmrun
outs=[]
orig=nasmrun.Uc.emu_start
def emu_start(self,*a,**k):
    def h(uc, port, size, value, ud):
        outs.append((port, value))
    self.hook_add(UC_HOOK_INSN, h, None, 1, 0, UC_X86_INS_OUT)
    return orig(self,*a,**k)
nasmrun.Uc.emu_start=emu_start
mu, st = run(open("led.asm").read(), regs={"AX":0x1111,"DX":0x2222})
print(outs, "AX",hex(mu.reg_read(UC_X86_REG_AX)), "min stack used", 0x100-st["min_sp"])
