/* Carga de la ROM de 4G x 5: dirección = a (bits 31..16) concatenado con b (bits 15..0) */
unsigned char ROM[4294967296ULL];      /* 2^32 palabras; se usan los 5 bits bajos de cada una */

void cargaROM() {
    for (unsigned long a = 0; a < 65536; a++) {        /* primera tira  */
        for (unsigned long b = 0; b < 65536; b++) {    /* segunda tira  */
            unsigned short x = a ^ b;                  /* 1 donde los bits difieren */
            unsigned char dist = 0;
            while (x != 0) {                           /* contar los unos de x */
                dist += x & 1;
                x = x >> 1;
            }
            ROM[(a << 16) | b] = dist;
        }
    }
}
