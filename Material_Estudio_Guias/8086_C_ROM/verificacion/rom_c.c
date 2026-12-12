#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
/* --- Julio 2025, Problema 1: opuesto de t en 4 representaciones (14 bits) --- */
unsigned short ROM_J[1 << 16];
void cargarRomJulio(void) {
    unsigned short desp = 1 << 13;                       /* d = 2^13 */
    for (long i = 0; i < (1L << 16); i++) {              /* 2^16 direcciones */
        unsigned short num = i & 0x3FFF;                 /* bits 13..0: el número */
        unsigned char rep = (i >> 14) & 0x3;             /* bits 15..14: representación */
        switch (rep) {
        case 0: ROM_J[i] = num ^ 0x2000; break;          /* VA y signo: invertir el bit de signo */
        case 1: ROM_J[i] = (~num) & 0x3FFF; break;       /* complemento a 1 */
        case 2: ROM_J[i] = (-num) & 0x3FFF; break;       /* complemento a 2 */
        case 3: ROM_J[i] = (2 * desp - num) & 0x3FFF; break; /* desplazamiento */
        }
    }
}
/* decodificadores para chequear */
int dec(int rep, int x) {
    switch (rep) {
    case 0: return (x & 0x2000) ? -(x & 0x1FFF) : (x & 0x1FFF);
    case 1: return (x & 0x2000) ? -((~x) & 0x3FFF) : x;
    case 2: return (x & 0x2000) ? x - 0x4000 : x;
    default: return x - 0x2000;
    }
}
/* --- Diciembre 2025, Problema 1: distancia de Hamming entre dos tiras de 16 bits --- */
unsigned char hamming(uint64_t i) {
    unsigned short num1 = i & 0xFFFF, num2 = (i >> 16) & 0xFFFF;
    unsigned short x = num1 ^ num2; unsigned char c = 0;
    for (int n = 0; n < 16; n++) if (x & (1u << n)) c++;
    return c;
}
/* --- Ejemplo propio: suma o resta módulo 16 elegida por el bit 8 --- */
unsigned char ROM_E[1 << 9];
void cargarRomEjemplo(void) {
    for (int i = 0; i < (1 << 9); i++) {
        unsigned char a  = i & 0xF;            /* bits 3..0 */
        unsigned char b  = (i >> 4) & 0xF;     /* bits 7..4 */
        unsigned char op = (i >> 8) & 1;       /* bit 8 */
        ROM_E[i] = op ? (a + b) & 0xF : (a - b) & 0xF;
    }
}
int main(void) {
    cargarRomJulio();
    int errores = 0;
    for (int rep = 0; rep < 4; rep++)
        for (int x = 0; x < 0x4000; x++) {
            int t = dec(rep, x), tp = dec(rep, ROM_J[(rep << 14) | x]);
            int rango_ok = !(rep == 2 && t == -8192) && !(rep == 3 && t == -8192);
            if (rango_ok && t + tp != 0) { if (errores < 5) printf("rep %d x %x t %d tp %d\n", rep, x, t, tp); errores++; }
        }
    printf("julio: errores = %d\n", errores);
    /* oficial caso 3 sin máscara: num=0 da 0x4000 */
    short desp = 1 << 13; short num = 0; printf("oficial caso 3 con num=0: %#x (no entra en 14 bits)\n", (unsigned short)(desp - (num - desp)));
    printf("hamming(0x0000FFFF)=%d hamming(0x12341234)=%d hamming(0xFFFF0000)=%d hamming(0x00010003)=%d\n",
           hamming(0x0000FFFFULL), hamming(0x12341234ULL), hamming(0xFFFF0000ULL), hamming(0x00010003ULL));
    cargarRomEjemplo();
    printf("ejemplo: [0x1_3_5]=%d (3+5)  [0x0_3_5]=%d (5-3)  [0x0_5_3]=%d (3-5 mod 16)\n", ROM_E[0x135], ROM_E[0x035], ROM_E[0x053]);
    long tam = 1 << 31; printf("1 << 31 en int: %ld ; 1UL << 32 = %lu\n", tam, 1UL << 32);
    return 0;
}
