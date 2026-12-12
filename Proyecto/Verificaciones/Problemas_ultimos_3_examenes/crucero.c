/* ---- Solución: velocidad crucero (examen 15/12/2025, Problema 2) ---- */
#define ACTIVAR   0x01                 /* bit 0 de CRUCERO: control activo     */
#define ACELERAR  0x02                 /* bit 1 de CRUCERO: 1 acelera, 0 frena */
#define ALARMA    0x80                 /* bit 7 de CRUCERO: alarma encendida   */
#define DIST_SEG  30                   /* distancia segura (m)                 */
#define DIST_MIN  3                    /* distancia mínima (m)                 */
#define K_VEL     144000UL             /* 2 m a 20 kHz: v[km/h] = 144000 / tics */

unsigned char velObjetivo = 0;         /* km/h; 0 = crucero apagado */
unsigned char activo = 0;              /* 1 si el crucero está activo */
unsigned char alarma = 0;              /* 1 si la alarma está encendida */
unsigned short velocidad = 0;          /* velocidad medida (km/h) */
unsigned long tics = 0;                /* tics de 50 us desde la última vuelta */

void interrupt tiempo() {              /* 20 kHz */
    if (tics < K_VEL) tics++;          /* saturar: a menos de 1 km/h la rueda casi no gira */
    else velocidad = 0;                /* sin vueltas por más de 7,2 s: auto detenido */
}

void interrupt vuelta() {              /* la rueda avanzó 2 m */
    if (tics > 0) velocidad = K_VEL / tics;
    tics = 0;
}

void interrupt seteoVel() {
    unsigned char v = in(VEL_OBJ);     /* leer siempre: el valor se pierde al leerlo */
    if (alarma) return;                /* con la alarma encendida se ignora */
    velObjetivo = v;
    activo = (v != 0);                 /* 0 desactiva el crucero */
}

void main() {
    disable();
    /* instalar tiempo(), vuelta() y seteoVel() en el vector de interrupciones */
    out(CRUCERO, 0);                   /* todo apagado */
    enable();
    while (1) {                        /* máquina dedicada */
        unsigned char r = in(RADAR);
        unsigned char valida = r & 0x01;
        unsigned char dist = r >> 1;   /* bits 7..1: distancia en metros */
        unsigned short objetivo;
        unsigned char salida;

        if (valida && dist < DIST_MIN) {          /* demasiado cerca */
            activo = 0;
            alarma = 1;
        } else if (alarma && (!valida || dist >= DIST_SEG)) {
            alarma = 0;                           /* ya no hay auto a menos de 30 m */
        }

        objetivo = velObjetivo;
        if (valida && dist < DIST_SEG)            /* auto cerca: bajar el objetivo */
            objetivo = (unsigned short)velObjetivo * dist / DIST_SEG;

        salida = alarma ? ALARMA : 0;
        if (activo) {
            salida |= ACTIVAR;
            if (velocidad < objetivo) salida |= ACELERAR;   /* si no, desacelera */
        }
        out(CRUCERO, salida);
    }
}
