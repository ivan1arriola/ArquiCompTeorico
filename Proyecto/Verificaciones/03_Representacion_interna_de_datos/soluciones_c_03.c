/* Soluciones propias (tipo c) de los ejercicios en C del módulo 03 que no tienen solución en los archivos:
 * Práctico 2 (Material_Curso/Temario/03_Representacion_interna_de_datos/Practico02.pdf), Ej. 2 a 9, y
 * Taller 2 2026 (2026-Taller02-punto-flotante-y-programas.pdf), Ej. 2 a y b.
 * Supuestos de la letra del Práctico 2: char 8 bits, short 16, int 32, long 64. Se compila con gcc -fsigned-char.
 * El main prueba cada función contra una referencia calculada de otra forma (fuerza bruta o aritmética entera)
 * e imprime una línea "OK ..." o "FALLA ..." por prueba. verif_03.py lo compila, lo ejecuta y cuenta. */
#include <stdio.h>
#include <string.h>

/* ---------- Práctico 2, Ej. 2: suma de dos BCD empaquetados de 2 dígitos ---------- */
short sumaBCD(char num1, char num2) {
    unsigned char a = (unsigned char)num1, b = (unsigned char)num2;   /* se trabaja sin signo: son tiras de bits */
    int u = (a & 0x0F) + (b & 0x0F);                                  /* suma de las unidades (0..18) */
    int acarreo = 0;
    if (u > 9) { u -= 10; acarreo = 1; }                               /* acarreo decimal hacia las decenas */
    int d = (a >> 4) + (b >> 4) + acarreo;                             /* suma de las decenas (0..19) */
    int c = 0;
    if (d > 9) { d -= 10; c = 1; }                                     /* acarreo decimal hacia las centenas */
    return (short)((c << 8) | (d << 4) | u);                           /* resultado: 3 dígitos BCD */
}

/* ---------- Práctico 2, Ej. 3 a: complemento a 1 a magnitud (valor absoluto) y signo, 16 bits ---------- */
short ca1AVas(short x) {
    unsigned short u = (unsigned short)x;
    if ((u & 0x8000) == 0) return x;                                   /* positivo: la tira es la misma */
    return (short)(0x8000 | (~u & 0x7FFF));                            /* negativo: signo 1 y magnitud = tira invertida */
}

/* ---------- Práctico 2, Ej. 3 b: complemento a 2 a desplazamiento con D = 128, 16 bits ----------
 * El desplazamiento con D = 128 en 16 bits representa de -128 a 65535 - 128 = 65407.
 * Los valores de complemento a 2 menores que -128 no son representables: la letra no dice qué devolver,
 * así que la función devuelve -1 (0xFFFF no es la codificación de ningún valor alcanzable desde Ca2,
 * porque el máximo de Ca2, 32767, se codifica 32767 + 128 = 0x807F). */
int ca2ADesp128(short x) {
    if (x < -128) return -1;                                           /* no representable */
    return (x + 128) & 0xFFFF;                                         /* N + D */
}

/* ---------- Práctico 2, Ej. 4: extraer los bits bitAlto..bitBajo ---------- */
int extraerBits(int palabra, int bitAlto, int bitBajo) {
    unsigned int p = (unsigned int)palabra;                            /* sin signo: >> mete ceros */
    int ancho = bitAlto - bitBajo + 1;
    unsigned int mascara = (ancho >= 32) ? 0xFFFFFFFFu : ((1u << ancho) - 1);
    return (int)((p >> bitBajo) & mascara);
}

/* ---------- Práctico 2, Ej. 5: paridad de una palabra de 32 bits (1 si hay un número impar de unos) ---------- */
int paridad(int palabra) {
    unsigned int p = (unsigned int)palabra;
    int par = 0;
    for (int i = 0; i < 32; i++) par ^= (p >> i) & 1;                  /* xor de todos los bits */
    return par;
}

/* ---------- Práctico 2, Ej. 6: suma Ca2 de 16 bits con banderas Z, V, C en 19 bits ---------- */
int sumaFlags(short a, short b) {
    unsigned int ua = (unsigned short)a, ub = (unsigned short)b;
    unsigned int s = ua + ub;                                          /* hasta 17 bits */
    unsigned int r = s & 0xFFFF;                                       /* resultado de 16 bits */
    int C = (s >> 16) & 1;                                             /* acarreo saliente del bit 15 */
    int sa = ua >> 15, sb = ub >> 15, sr = r >> 15;
    int V = (sa == sb) && (sr != sa);                                  /* mismos signos y resultado de otro signo */
    int Z = (r == 0);
    return (int)((r << 3) | (C << 2) | (V << 1) | Z);
}

/* ---------- Práctico 2, Ej. 7: rotar un short ---------- */
short rotar(short numero, int cantidad, char sentido) {
    unsigned short u = (unsigned short)numero;
    int k = cantidad % 16;                                             /* 16 rotaciones dejan la tira igual */
    if (k < 0) k += 16;
    if (k == 0) return numero;
    if (sentido == 0) u = (unsigned short)((u >> k) | (u << (16 - k)));   /* derecha */
    else              u = (unsigned short)((u << k) | (u >> (16 - k)));   /* izquierda */
    return (short)u;
}

/* ---------- Práctico 2, Ej. 8: media precisión (1/5/10) a simple (1/8/23) ---------- */
int mediaASimple(short num) {
    unsigned int u = (unsigned short)num;
    unsigned int s = u >> 15, E = (u >> 10) & 0x1F, F = u & 0x3FF;
    if (E == 0x1F) return (int)((s << 31) | (0xFFu << 23) | (F << 13));   /* infinito o NaN */
    if (E == 0) {
        if (F == 0) return (int)(s << 31);                             /* cero con su signo */
        int e = -14;                                                   /* desnormalizado: 0,F × 2^-14 */
        while ((F & 0x400) == 0) { F <<= 1; e--; }                     /* normalizar: buscar el primer 1 */
        F &= 0x3FF;                                                    /* sacar el 1 que queda implícito */
        return (int)((s << 31) | ((unsigned)(e + 127) << 23) | (F << 13));
    }
    return (int)((s << 31) | ((E - 15 + 127) << 23) | (F << 13));     /* normalizado: cambiar el desplazamiento */
}

/* ---------- Práctico 2, Ej. 9: producto de dos simples normalizados sin float (mantisa cortada) ---------- */
int multiplicarPuntoFlotante(int num1, int num2) {
    unsigned int a = (unsigned int)num1, b = (unsigned int)num2;
    unsigned int s = (a >> 31) ^ (b >> 31);                            /* signo: xor */
    int e = (int)((a >> 23) & 0xFF) - 127 + (int)((b >> 23) & 0xFF) - 127;   /* exponentes reales sumados */
    unsigned long ma = (a & 0x7FFFFF) | 0x800000;                      /* 1,F de 24 bits */
    unsigned long mb = (b & 0x7FFFFF) | 0x800000;
    unsigned long p = ma * mb;                                         /* producto de 48 bits: 1,x o 1x,x con 46 decimales */
    if (p & (1ul << 47)) { p >>= 1; e++; }                             /* si quedó 1x,xxx se corre una posición */
    unsigned int F = (unsigned int)((p >> 23) & 0x7FFFFF);             /* 23 bits de fracción, se cortan los demás */
    if (e > 127) return (int)((s << 31) | (0xFFu << 23));              /* overflow: infinito */
    if (e < -126) return (int)(s << 31);                               /* underflow: se da cero (simplificación) */
    return (int)((s << 31) | ((unsigned)(e + 127) << 23) | F);
}

/* ---------- Taller 2, Ej. 2 a: de 8 a 16 bits ---------- */
short ca2_8a16(char x) { return (short)x; }                           /* extensión de signo (char con signo) */
short vas_8a16(char x) {
    unsigned char u = (unsigned char)x;
    return (short)(((u & 0x80) << 8) | (u & 0x7F));                    /* signo al bit 15, magnitud igual */
}

/* ---------- Taller 2, Ej. 2 b: checksum con n = 8 y n = 4 ---------- */
/* n = 8: cada char es una tira; el checksum es el complemento a 2 (mod 256) de la suma. */
void codificar8(char *mensaje, int largo) {
    unsigned int suma = 0;
    for (int i = 0; i < largo - 1; i++) suma += (unsigned char)mensaje[i];
    mensaje[largo - 1] = (char)((256 - (suma % 256)) % 256);
}
char decodificar8(char *mensaje, int largo) {
    unsigned int suma = 0;
    for (int i = 0; i < largo; i++) suma += (unsigned char)mensaje[i];
    return (suma % 256) != 0;
}
/* n = 4: cada char aporta dos tiras de 4 bits; el checksum (4 bits) va en el nibble bajo de la última posición. */
void codificar4(char *mensaje, int largo) {
    unsigned int suma = 0;
    for (int i = 0; i < largo - 1; i++) {
        unsigned char c = (unsigned char)mensaje[i];
        suma += (c >> 4) + (c & 0x0F);
    }
    mensaje[largo - 1] = (char)((16 - (suma % 16)) % 16);
}
char decodificar4(char *mensaje, int largo) {
    unsigned int suma = 0;
    for (int i = 0; i < largo; i++) {
        unsigned char c = (unsigned char)mensaje[i];
        suma += (c >> 4) + (c & 0x0F);
    }
    return (suma % 16) != 0;
}

/* ====================== pruebas ====================== */
static int ok = 0, fallas = 0;
static void chk(const char *n, long obt, long esp) {
    if (obt == esp) { ok++; printf("OK    %s\n", n); }
    else { fallas++; printf("FALLA %s: obtenido %lX esperado %lX\n", n, obt, esp); }
}
static int bcd(int v) { return ((v / 100) << 8) | (((v / 10) % 10) << 4) | (v % 10); }
static unsigned int lcg = 12345u;
static unsigned int rnd(void) { lcg = lcg * 1103515245u + 12345u; return lcg; }

int main(void) {
    int bien;
    /* Ej. 2: todos los pares 0..99 */
    bien = 1;
    for (int x = 0; x < 100; x++) for (int y = 0; y < 100; y++)
        if ((unsigned short)sumaBCD((char)bcd(x), (char)bcd(y)) != bcd(x + y)) bien = 0;
    chk("P2 Ej. 2: sumaBCD en los 10 000 pares de 0..99", bien, 1);
    chk("P2 Ej. 2: 99 + 99 = 0x198", (unsigned short)sumaBCD((char)0x99, (char)0x99), 0x198);
    /* Ej. 3 a: todos los Ca1 de 16 bits */
    bien = 1;
    for (int t = 0; t < 65536; t++) {
        int v = (t & 0x8000) ? -(int)(~t & 0x7FFF) : t;                /* valor en Ca1 */
        int esp = (t == 0xFFFF) ? 0x8000 : ((v < 0 ? 0x8000 : 0) | (v < 0 ? -v : v));
        if ((unsigned short)ca1AVas((short)t) != esp) bien = 0;
    }
    chk("P2 Ej. 3 a: Ca1 -> VAS en las 65 536 tiras", bien, 1);
    /* Ej. 3 b */
    bien = 1;
    for (int v = -32768; v < 32768; v++) {
        int esp = (v < -128) ? -1 : v + 128;
        if (ca2ADesp128((short)v) != esp) bien = 0;
    }
    chk("P2 Ej. 3 b: Ca2 -> desplazamiento 128 en los 65 536 valores", bien, 1);
    /* Ej. 4 */
    chk("P2 Ej. 4: ejemplo de la letra (bits 6..2 de 000111001101)", extraerBits(0x1CD, 6, 2), 0x13);
    chk("P2 Ej. 4: bits 31..28 de 0xF0000000", extraerBits((int)0xF0000000u, 31, 28), 0xF);
    chk("P2 Ej. 4: bits 31..0", extraerBits(-1, 31, 0), -1);
    bien = 1;
    for (int k = 0; k < 2000; k++) {
        unsigned int w = rnd(); int lo = rnd() % 32, hi = lo + rnd() % (32 - lo);
        unsigned int esp = 0;
        for (int i = hi; i >= lo; i--) esp = (esp << 1) | ((w >> i) & 1);   /* bit a bit */
        if ((unsigned int)extraerBits((int)w, hi, lo) != esp) bien = 0;
    }
    chk("P2 Ej. 4: 2000 casos al azar contra extracción bit a bit", bien, 1);
    /* Ej. 5 */
    bien = 1;
    for (int k = 0; k < 2000; k++) {
        unsigned int w = rnd(); int c = 0;
        for (int i = 0; i < 32; i++) c += (w >> i) & 1;
        if (paridad((int)w) != (c % 2)) bien = 0;
    }
    chk("P2 Ej. 5: paridad en 2000 palabras al azar", bien, 1);
    /* Ej. 6: banderas contra la definición con enteros */
    bien = 1;
    for (int k = 0; k < 20000; k++) {
        short a = (short)rnd(), b = (short)rnd();
        if (k == 0) { a = 0; b = 0; } if (k == 1) { a = 0x7FFF; b = 1; } if (k == 2) { a = (short)0x8000; b = (short)0xFFFF; }
        int real = a + b; int r = real & 0xFFFF;
        int V = (real > 32767 || real < -32768);
        int C = ((unsigned short)a + (unsigned short)b) > 0xFFFF;
        int Z = (r == 0);
        if (sumaFlags(a, b) != ((r << 3) | (C << 2) | (V << 1) | Z)) bien = 0;
    }
    chk("P2 Ej. 6: 20 000 sumas (incluye 0+0, 7FFF+1, 8000+FFFF)", bien, 1);
    chk("P2 Ej. 6: 0x2977 + 0x5689 (Práctico 1 Ej. 6 a)", sumaFlags(0x2977, 0x5689), (0x8000 << 3) | 2);
    /* Ej. 7 */
    chk("P2 Ej. 7: 0x8001 rotado 1 a la izquierda", (unsigned short)rotar((short)0x8001, 1, 1), 0x0003);
    chk("P2 Ej. 7: 0x8001 rotado 1 a la derecha", (unsigned short)rotar((short)0x8001, 1, 0), 0xC000);
    bien = 1;
    for (int k = 0; k < 2000; k++) {
        unsigned short x = (unsigned short)rnd(); int n = rnd() % 40; char sen = (char)(rnd() % 2);
        unsigned short y = x;
        for (int i = 0; i < n; i++) y = sen ? (unsigned short)((y << 1) | (y >> 15)) : (unsigned short)((y >> 1) | ((y & 1) << 15));
        if ((unsigned short)rotar((short)x, n, sen) != y) bien = 0;
    }
    chk("P2 Ej. 7: 2000 casos contra rotación de a un bit", bien, 1);
    /* Ej. 8: las 65 536 tiras contra la conversión del compilador (_Float16 -> float, exacta) */
    bien = 1;
    for (int t = 0; t < 65536; t++) {
        unsigned short h = (unsigned short)t; _Float16 f16; float f32; unsigned int esp;
        memcpy(&f16, &h, 2); f32 = (float)f16; memcpy(&esp, &f32, 4);
        unsigned int obt = (unsigned int)mediaASimple((short)h);
        if (((h >> 10) & 0x1F) == 0x1F && (h & 0x3FF)) {               /* NaN: alcanza con que sea NaN del mismo signo */
            if ((obt & 0x7F800000u) != 0x7F800000u || (obt & 0x7FFFFF) == 0 || (obt >> 31) != (esp >> 31)) bien = 0;
        } else if (obt != esp) bien = 0;
    }
    chk("P2 Ej. 8: las 65 536 tiras de media contra la conversión exacta del compilador", bien, 1);
    /* Ej. 9: productos normales, contra el producto exacto cortado a 23 bits */
    bien = 1; int probados = 0;
    for (int k = 0; k < 20000; k++) {
        unsigned int a = (rnd() & 0x807FFFFFu) | ((60u + rnd() % 136) << 23);
        unsigned int b = (rnd() & 0x807FFFFFu) | ((60u + rnd() % 136) << 23);
        /* referencia independiente: el producto en double es exacto (48 bits significativos <= 53);
           se corta su fracción de 52 bits a 23 y se rearma el float */
        float fa, fb; memcpy(&fa, &a, 4); memcpy(&fb, &b, 4);
        double pd = (double)fa * (double)fb; unsigned long bits; memcpy(&bits, &pd, 8);
        int e = (int)((bits >> 52) & 0x7FF) - 1023;
        if (e < -126 || e > 127) continue;
        unsigned int esp = (unsigned int)((bits >> 63) << 31) | ((unsigned)(e + 127) << 23) | (unsigned int)((bits >> 29) & 0x7FFFFF);
        probados++;
        if ((unsigned int)multiplicarPuntoFlotante((int)a, (int)b) != esp) bien = 0;
    }
    chk("P2 Ej. 9: productos al azar contra el producto exacto en double cortado a 23 bits", bien && probados > 10000, 1);
    {   /* Taller 2 Ej. 1 b: 10,5625 × -17,125 = -180,8828125 = C334E200 (exacto, cortar no cambia nada) */
        chk("P2 Ej. 9: 41290000 × C1890000 = C334E200", (unsigned int)multiplicarPuntoFlotante(0x41290000, (int)0xC1890000u), 0xC334E200u);
        /* contra la multiplicación float cuando el producto exacto entra en 24 bits */
        float x = 1.5f, y = -2.75f, z = x * y; unsigned int ix, iy, iz; memcpy(&ix, &x, 4); memcpy(&iy, &y, 4); memcpy(&iz, &z, 4);
        chk("P2 Ej. 9: 1,5 × -2,75 coincide con float", (unsigned int)multiplicarPuntoFlotante((int)ix, (int)iy), iz);
    }
    /* Taller 2, Ej. 2 a */
    bien = 1;
    for (int t = 0; t < 256; t++) {
        signed char c = (signed char)t; int v = c;
        if ((unsigned short)ca2_8a16(c) != (unsigned short)(short)v) bien = 0;
        int mag = t & 0x7F, sg = t >> 7;
        if ((unsigned short)vas_8a16((char)t) != (unsigned short)((sg << 15) | mag)) bien = 0;
    }
    chk("T2 Ej. 2 a: Ca2 y VAS de 8 a 16 bits en las 256 tiras", bien, 1);
    chk("T2 Ej. 2 a: -3 en VAS (10000011) -> 1000000000000011", (unsigned short)vas_8a16((char)0x83), 0x8003);
    chk("T2 Ej. 2 a: -3 en Ca2 (11111101) -> FFFD", (unsigned short)ca2_8a16((char)0xFD), 0xFFFD);
    /* Taller 2, Ej. 2 b */
    {
        char m[6] = {'H', 'o', 'l', 'a', '!', 0};
        codificar8(m, 6); chk("T2 Ej. 2 b n=8: mensaje codificado se decodifica sin error", decodificar8(m, 6), 0);
        m[1] ^= 0x04; chk("T2 Ej. 2 b n=8: un bit cambiado se detecta", decodificar8(m, 6), 1); m[1] ^= 0x04;
        char m4[6] = {'H', 'o', 'l', 'a', '!', 0};
        codificar4(m4, 6); chk("T2 Ej. 2 b n=4: mensaje codificado se decodifica sin error", decodificar4(m4, 6), 0);
        m4[2] ^= 0x10; chk("T2 Ej. 2 b n=4: un bit cambiado se detecta", decodificar4(m4, 6), 1);
        bien = 1;
        for (int k = 0; k < 2000; k++) {
            char z[9]; for (int i = 0; i < 8; i++) z[i] = (char)rnd(); z[8] = 0;
            codificar8(z, 9); if (decodificar8(z, 9) != 0) bien = 0;
            int pos = rnd() % 8, bit = rnd() % 8; z[pos] ^= (char)(1 << bit); if (decodificar8(z, 9) != 1) bien = 0;
            codificar4(z, 9); if (decodificar4(z, 9) != 0) bien = 0;
            z[pos] ^= (char)(1 << bit); if (decodificar4(z, 9) != 1) bien = 0;
        }
        chk("T2 Ej. 2 b: 2000 mensajes al azar, sin error y con 1 bit cambiado (n = 8 y n = 4)", bien, 1);
    }
    printf("%d OK, %d fallas\n", ok, fallas);
    return fallas != 0;
}
