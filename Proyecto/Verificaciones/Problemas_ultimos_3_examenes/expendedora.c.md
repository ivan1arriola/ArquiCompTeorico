```c
#define LIBRE    0
#define COBRANDO 1
#define ENTREGA  2
#define GUARDAR  0                     // bit 0 de CTRL_MONEDA
#define DEVOLVER 1
#define T_5MIN   300                   // ticks de 1 s
#define T_5SEG   5

unsigned char estado = LIBRE;
unsigned char saldo;                   // monto restante (el display es de 8 bits)
unsigned char producto;
unsigned short ticks;

void main() {
    disable();
    OUT(DISPLAY, 0);
    OUT(CTRL_CILINDRO, 0);             // todos los cilindros detenidos
    // instalar confirmar(), cancelar(), moneda() y reloj()
    enable();
    // si la máquina fuera dedicada: while (1);
}

void interrupt confirmar() {
    if (estado == LIBRE) {             // en otro estado se ignora
        producto = IN(PRODUCTO);       // válido ahora; se borra al leerlo
        saldo = COSTO_PROD;
        OUT(DISPLAY, saldo);
        ticks = 0;
        estado = COBRANDO;
    }
}

void interrupt cancelar() {
    if (estado == COBRANDO) {
        OUT(CTRL_MONEDA, DEVOLVER);    // devuelve todo lo ingresado
        OUT(DISPLAY, 0);
        estado = LIBRE;
    }
}

void interrupt moneda() {
    unsigned char valor = IN(VALOR_MONEDA);
    if (estado == COBRANDO) {
        ticks = 0;                     // los 5 min son "sin recibir monedas"
        if (valor >= saldo) {          // alcanza o supera: sin cambio
            saldo = 0;
            OUT(DISPLAY, 0);
            OUT(CTRL_MONEDA, GUARDAR); // a la caja permanente
            OUT(CTRL_CILINDRO, producto);
            estado = ENTREGA;          // ticks ya vale 0
        } else {
            saldo = saldo - valor;
            OUT(DISPLAY, saldo);
        }
    } else {
        OUT(CTRL_MONEDA, DEVOLVER);    // fuera de la etapa de pago
    }
}

void interrupt reloj() {
    if (estado == LIBRE) return;       // nada que medir
    ticks++;
    if (estado == COBRANDO && ticks >= T_5MIN) {
        OUT(CTRL_MONEDA, GUARDAR);     // las monedas pasan a la caja
        OUT(DISPLAY, 0);
        estado = LIBRE;
    } else if (estado == ENTREGA && ticks >= T_5SEG) {
        OUT(CTRL_CILINDRO, 0);
        estado = LIBRE;
    }
}
```
