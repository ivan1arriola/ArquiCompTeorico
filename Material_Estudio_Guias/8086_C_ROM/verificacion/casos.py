casos = [
 ("ADD 8 none", "add al, bl", {"AX": 0x10, "BX": 0x20}, ("AX",)),
 ("ADD 8 CF", "add al, bl", {"AX": 0xFF, "BX": 0x01}, ("AX",)),
 ("ADD 8 OF", "add al, bl", {"AX": 0x50, "BX": 0x50}, ("AX",)),
 ("ADD 8 CF OF", "add al, bl", {"AX": 0x80, "BX": 0x80}, ("AX",)),
 ("ADD 16", "add ax, bx", {"AX": 0x1234, "BX": 0x0F0F}, ("AX",)),
 ("ADC 32", "add ax, cx\nadc dx, bx", {"AX": 0xFFFF, "DX": 0x0001, "CX": 0x0001, "BX": 0x0000}, ("AX", "DX")),
 ("SUB borrow", "sub al, bl", {"AX": 0x03, "BX": 0x05}, ("AX",)),
 ("SUB OF", "sub al, bl", {"AX": 0x80, "BX": 0x01}, ("AX",)),
 ("SBB", "sub ax, cx\nsbb dx, bx", {"AX": 0x0000, "DX": 0x0002, "CX": 0x0001, "BX": 0x0001}, ("AX", "DX")),
 ("MUL 8", "mul bl", {"AX": 0x0010, "BX": 0x0020}, ("AX",)),
 ("MUL 8 small", "mul bl", {"AX": 0x0003, "BX": 0x0004}, ("AX",)),
 ("MUL 16", "mul bx", {"AX": 0x1000, "BX": 0x0030, "DX": 0x5555}, ("AX", "DX")),
 ("DIV 8", "div bl", {"AX": 0x0064, "BX": 0x0007}, ("AX",)),
 ("DIV 16", "div cx", {"AX": 0x06A9, "DX": 0, "CX": 6}, ("AX", "DX")),
 ("NEG", "neg al", {"AX": 0x05}, ("AX",)),
 ("NEG 0", "neg al", {"AX": 0x00}, ("AX",)),
 ("CBW neg", "cbw", {"AX": 0x00F6}, ("AX",)),
 ("CBW pos", "cbw", {"AX": 0xAB76}, ("AX",)),
 ("INC FF", "stc\ninc al", {"AX": 0xFF}, ("AX",)),
 ("DEC 0", "dec ax", {"AX": 0x0000}, ("AX",)),
 ("AND", "and al, 0x0F", {"AX": 0xB6}, ("AX",)),
 ("OR", "or al, 0x81", {"AX": 0x30}, ("AX",)),
 ("XOR", "xor al, 0xFF", {"AX": 0x5A}, ("AX",)),
 ("XOR self", "xor ax, ax", {"AX": 0x1234}, ("AX",)),
 ("NOT", "not al", {"AX": 0x5A}, ("AX",)),
 ("CMP unsigned/signed", "cmp al, bl", {"AX": 0xFF, "BX": 0x01}, ("AX",)),
 ("CMP equal", "cmp al, bl", {"AX": 0x07, "BX": 0x07}, ("AX",)),
 ("SHL 1", "shl al, 1", {"AX": 0x96}, ("AX",)),
 ("SHL CL", "shl al, cl", {"AX": 0x03, "CX": 3}, ("AX",)),
 ("SHR 1", "shr al, 1", {"AX": 0x96}, ("AX",)),
 ("SAR 1", "sar al, 1", {"AX": 0x96}, ("AX",)),
 ("SAR 1 pos", "sar al, 1", {"AX": 0x16}, ("AX",)),
 ("ROL 1", "rol al, 1", {"AX": 0x96}, ("AX",)),
 ("ROR 1", "ror al, 1", {"AX": 0x96}, ("AX",)),
 ("ROR CL 4", "ror al, cl", {"AX": 0x96, "CX": 4}, ("AX",)),
]
for name, asm, init, show in casos:
    print(f"{name:22s} {asm.replace(chr(10), ' ; '):24s} {run(asm, init, show=show)}")

# stack / call frame
print(run("push ax\npush bx\npop cx", {"AX": 0x1111, "BX": 0x2222}, show=("CX", "SP"), dump=(0x20000 + 0xFC, 4)))
print(run("mov ax, 0x1234\nmov word ptr es:[0x1000], ax", show=("AX",), dump=(0x31000, 2)))
