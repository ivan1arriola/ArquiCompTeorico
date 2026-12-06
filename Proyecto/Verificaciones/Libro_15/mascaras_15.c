/* Verificación del método de máscaras del capítulo 15 (libro único).
   Simula un puerto de estado de solo lectura y un puerto de control de solo escritura. */
#include <stdio.h>
#include <assert.h>
typedef unsigned char byte;
static byte reg_estado = 0;          /* lo escribe el "controlador" */
static byte reg_control_real = 0;    /* lo ve el periférico */
#define ESTADO  0x40
#define CONTROL 0x41
byte in(int dir) { if (dir == ESTADO) return reg_estado | 0x80 /* bit 7 indefinido */; return 0x5A; /* control: lectura impredecible */ }
void out(int dir, byte v) { if (dir == CONTROL) reg_control_real = v; }

/* --- Código tal como aparece en el libro --- */
#define LISTO 0x04            /* bit 2 del registro de estado */
#define MOTOR 0x20            /* bit 5 del registro de control */
#define SIRENA 0x80           /* bit 7 del registro de control */
byte copia_control = 0;       /* el registro de control es de solo escritura: se guarda una copia */
int dispositivo_listo(void) { return (in(ESTADO) & LISTO) != 0; }
void prender(byte bits) { copia_control = copia_control | bits;  out(CONTROL, copia_control); }
void apagar(byte bits)  { copia_control = copia_control & ~bits; out(CONTROL, copia_control); }
/* -------------------------------------------- */

int main(void) {
    reg_estado = 0x00; assert(!dispositivo_listo());      /* el bit 7 indefinido no confunde */
    reg_estado = 0x04; assert(dispositivo_listo());
    prender(MOTOR);  assert(reg_control_real == 0x20);
    prender(SIRENA); assert(reg_control_real == 0xA0);
    apagar(MOTOR);   assert(reg_control_real == 0x80);
    /* el error típico: leer el registro de solo escritura para modificarlo */
    out(CONTROL, in(CONTROL) | MOTOR); assert(reg_control_real != 0xA0);
    puts("Capítulo 15, máscaras: OK");
    return 0;
}
