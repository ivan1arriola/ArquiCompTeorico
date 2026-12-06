/* Verificación de las soluciones en C del documento V6 01 (E/S e interrupciones).
 * Cada solución se compila tal como aparece en el documento (salvo los stubs de E/S)
 * y se ejecuta contra una secuencia de eventos simulados.  gcc -Wall -o verif verif_01.c */
#include <stdio.h>
#include <string.h>
#include <assert.h>

/* ---------- Simulación de puertos ---------- */
static int ultimo_out[1024];           /* último valor escrito en cada puerto */
static int cant_out[1024];             /* cantidad de escrituras por puerto   */
static int entrada[1024];              /* valor disponible para in()          */
static void reset_puertos(void){ memset(ultimo_out,0,sizeof ultimo_out); memset(cant_out,0,sizeof cant_out); }
static void out(int dir, int dato){ ultimo_out[dir] = dato & 0xFF; cant_out[dir]++; }
static int in(int dir){ return entrada[dir]; }
static void enable(void){}  static void disable(void){}
#define interrupt                       /* palabra del pseudo-C del curso */
#define OUT out
#define IN in

/* ================= Ejercicio 1: Examen 11/02/2026, Problema 1 ================= */
#define MENSAJE_ENTRADA 10
#define MENSAJE_SALIDA 100
char mensaje[16]; char bytesRecibidos = 0; short tics = 0;
void interrupt tiempo(void){ tics++; if (tics > 20) tics = 20; }
void interrupt nuevoByte(void){
  char byte = IN(MENSAJE_ENTRADA);
  if (bytesRecibidos > 0 && tics >= 20) {
    bytesRecibidos = 0;                      /* llegó tarde: se descarta todo, incluido este byte */
  } else {
    mensaje[(int)bytesRecibidos] = byte;
    bytesRecibidos++;
    if (bytesRecibidos == 16) {
      bytesRecibidos = 0;
      for (short i = 0; i < 16; i++) OUT(MENSAJE_SALIDA + i, mensaje[i]);
    }
  }
  tics = 0;
}
static void llega(int b, int ms_antes){ for(int k=0;k<ms_antes;k++) tiempo(); entrada[MENSAJE_ENTRADA]=b; nuevoByte(); }
static void prueba1(void){
  reset_puertos(); bytesRecibidos=0; tics=0;
  for(int i=0;i<16;i++) llega(0x40+i, 5);                 /* mensaje completo a tiempo */
  for(int i=0;i<16;i++){ assert(cant_out[MENSAJE_SALIDA+i]==1); assert(ultimo_out[MENSAJE_SALIDA+i]==0x40+i); }
  reset_puertos();
  for(int i=0;i<8;i++) llega(0x10+i, 3);                  /* 8 bytes ... */
  llega(0x99, 25);                                         /* ... y uno tarde: se descarta */
  for(int i=0;i<16;i++) assert(cant_out[MENSAJE_SALIDA+i]==0);
  for(int i=0;i<16;i++) llega(0x60+i, 19);                /* mensaje nuevo, 19 ms entre bytes */
  for(int i=0;i<16;i++) assert(ultimo_out[MENSAJE_SALIDA+i]==0x60+i);
  reset_puertos();
  llega(0x01, 1000);                                       /* primer byte tras mucho silencio: se acepta */
  for(int i=1;i<16;i++) llega(0x01+i, 2);
  assert(ultimo_out[MENSAJE_SALIDA+15]==0x10);
  printf("Ejercicio 1 (feb. 2026, P1): OK\n");
}

/* ================= Ejercicio 2: Examen 23/07/2026, Problema 1 ================= */
#define VALOR_MONEDA 20
#define PRODUCTO 21
#define CTRL_CILINDRO 22
#define CTRL_MONEDA 23
#define DISPLAY 24
#define COSTO_PROD 50
#define LIBRE 0
#define COBRANDO 1
#define ENTREGA 2
#define GUARDAR 0
#define DEVOLVER 1
#define T_5MIN 300
#define T_5SEG 5
unsigned char estado = LIBRE, saldo = 0, producto = 0; unsigned short ticks = 0;
void interrupt confirmar(void){
  if (estado == LIBRE) {
    producto = IN(PRODUCTO);
    saldo = COSTO_PROD;
    OUT(DISPLAY, saldo);
    ticks = 0;
    estado = COBRANDO;
  }
}
void interrupt cancelar(void){
  if (estado == COBRANDO) {
    OUT(CTRL_MONEDA, DEVOLVER);
    OUT(DISPLAY, 0);
    estado = LIBRE;
  }
}
void interrupt moneda(void){
  unsigned char valor = IN(VALOR_MONEDA);
  if (estado == COBRANDO) {
    ticks = 0;
    if (valor >= saldo) {                  /* alcanza o supera: no hay cambio */
      saldo = 0;
      OUT(DISPLAY, 0);
      OUT(CTRL_MONEDA, GUARDAR);
      OUT(CTRL_CILINDRO, producto);
      estado = ENTREGA;
    } else {
      saldo = saldo - valor;
      OUT(DISPLAY, saldo);
    }
  } else {
    OUT(CTRL_MONEDA, DEVOLVER);            /* fuera de la etapa de pago */
  }
}
void interrupt reloj(void){
  if (estado == LIBRE) return;
  ticks++;
  if (estado == COBRANDO && ticks >= T_5MIN) {
    OUT(CTRL_MONEDA, GUARDAR);             /* las monedas pasan a la caja */
    OUT(DISPLAY, 0);
    estado = LIBRE;
  } else if (estado == ENTREGA && ticks >= T_5SEG) {
    OUT(CTRL_CILINDRO, 0);
    estado = LIBRE;
  }
}
static void segundos(int s){ for(int k=0;k<s;k++) reloj(); }
static void prueba2(void){
  reset_puertos(); estado=LIBRE;
  entrada[VALOR_MONEDA]=10; moneda(); assert(ultimo_out[CTRL_MONEDA]==DEVOLVER);       /* moneda en LIBRE */
  entrada[PRODUCTO]=7; confirmar(); assert(estado==COBRANDO && ultimo_out[DISPLAY]==50);
  entrada[VALOR_MONEDA]=20; moneda(); assert(ultimo_out[DISPLAY]==30);
  segundos(200); entrada[VALOR_MONEDA]=10; moneda(); assert(ultimo_out[DISPLAY]==20 && estado==COBRANDO); /* reinicia el plazo */
  segundos(250); assert(estado==COBRANDO);
  entrada[VALOR_MONEDA]=50; moneda();                                                    /* supera: compra */
  assert(estado==ENTREGA && ultimo_out[CTRL_CILINDRO]==7 && ultimo_out[CTRL_MONEDA]==GUARDAR && ultimo_out[DISPLAY]==0);
  segundos(4); assert(estado==ENTREGA); segundos(1); assert(estado==LIBRE && ultimo_out[CTRL_CILINDRO]==0);
  entrada[PRODUCTO]=3; confirmar(); entrada[VALOR_MONEDA]=10; moneda(); cancelar();
  assert(estado==LIBRE && ultimo_out[CTRL_MONEDA]==DEVOLVER && ultimo_out[DISPLAY]==0);
  confirmar(); moneda(); segundos(299); assert(estado==COBRANDO); segundos(1);           /* 5 min sin monedas */
  assert(estado==LIBRE && ultimo_out[CTRL_MONEDA]==GUARDAR);
  printf("Ejercicio 2 (jul. 2026, P1): OK\n");
}

/* ================= Ejercicio 3: Examen 23/07/2025, Problema 2 ================= */
#define BALANZA 30
#define PESO_NETO 40
#define ESPERO_STX 1
#define ESPERO_ESTADO 2
#define ESPERO_PESO 3
#define ESPERO_TARA 4
#define ESPERO_ETX 5
#define STX 0x02
#define ETX 0x03
#define ERROR_ESTADO 0x0E                  /* bits e1, e2 y e3 */
unsigned char estadoRx = ESPERO_STX, byteEstado, cant; char peso[5], tara[5];
static const char seg7[10]={0x3F,0x06,0x5B,0x4F,0x66,0x6D,0x7D,0x07,0x7F,0x6F};
char digito7Segmentos(int d){ return seg7[d]; }
static int esDigito(char c){ return c >= '0' && c <= '9'; }
static int valor(char v[5]){ int x = 0; for (int i = 4; i >= 0; i--) x = x*10 + (v[i]-'0'); return x; }
void interrupt datoBalanza(void){
  unsigned char b = IN(BALANZA);
  switch (estadoRx) {
    case ESPERO_STX:    if (b == STX) estadoRx = ESPERO_ESTADO; break;
    case ESPERO_ESTADO: byteEstado = b; cant = 0; estadoRx = ESPERO_PESO; break;
    case ESPERO_PESO:   peso[cant++] = b; if (cant == 5) { cant = 0; estadoRx = ESPERO_TARA; } break;
    case ESPERO_TARA:   tara[cant++] = b; if (cant == 5) estadoRx = ESPERO_ETX; break;
    case ESPERO_ETX:
      estadoRx = ESPERO_STX;
      if (b != ETX || (byteEstado & ERROR_ESTADO)) break;          /* formato o lectura errónea */
      for (int i = 0; i < 5; i++) if (!esDigito(peso[i]) || !esDigito(tara[i])) return;
      int neto = valor(peso) - valor(tara);
      for (int i = 0; i < 5; i++) {                                 /* i = 0: dígito menos significativo */
        int encendido = (neto != 0 || i == 0);
        int d = neto % 10; neto = neto / 10;
        OUT(PESO_NETO + i, encendido ? (0x80 | digito7Segmentos(d)) : 0);
      }
      break;
  }
}
static void enviar(const char *msg, int n){ for(int i=0;i<n;i++){ entrada[BALANZA]=(unsigned char)msg[i]; datoBalanza(); } }
static void prueba3(void){
  reset_puertos(); for(int n=0;n<5;n++) out(PESO_NETO+n,0);        /* main: displays apagados */
  /* peso 01234 y tara 00880 enviados con el dígito más significativo al final */
  char m1[]={STX,0x00,'4','3','2','1','0','0','8','8','0','0',ETX};
  enviar(m1,13);                                                    /* neto 354 */
  assert(ultimo_out[PESO_NETO+0]==(0x80|seg7[4]) && ultimo_out[PESO_NETO+1]==(0x80|seg7[5]) && ultimo_out[PESO_NETO+2]==(0x80|seg7[3]));
  assert(ultimo_out[PESO_NETO+3]==0 && ultimo_out[PESO_NETO+4]==0);
  char m2[]={STX,0x08,'0','0','0','0','9','0','0','0','0','0',ETX}; /* e3 = movimiento: se ignora */
  enviar(m2,13); assert(ultimo_out[PESO_NETO+0]==(0x80|seg7[4]));
  char m3[]={STX,0x00,'5','0','0','0','0','5','0','0','0','0',0x07}; /* sin ETX: se descarta */
  enviar(m3,13); assert(ultimo_out[PESO_NETO+0]==(0x80|seg7[4]));
  char m4[]={STX,0x00,'7','0','0','0','0','7','0','0','0','0',ETX}; /* neto 0: un único 0 */
  enviar(m4,13); assert(ultimo_out[PESO_NETO+0]==(0x80|seg7[0]) && ultimo_out[PESO_NETO+1]==0);
  char m5[]={STX,0x01,'9','9','9','9','9','1','0','0','0','0',ETX}; /* e0 no se usa: válido */
  enviar(m5,13);                                                    /* 99999-1 = 99998 */
  assert(ultimo_out[PESO_NETO+0]==(0x80|seg7[8]) && ultimo_out[PESO_NETO+4]==(0x80|seg7[9]));
  printf("Ejercicio 3 (jul. 2025, P2): OK\n");
}

int main(void){ prueba1(); prueba2(); prueba3(); puts("Todas las verificaciones pasaron."); return 0; }
