#include <stdio.h>
#include <assert.h>
#define interrupt
static unsigned char puerto_radar, puerto_vel, puerto_crucero;
enum {RADAR, VEL_OBJ, CRUCERO};
static unsigned char in(int p){ return p==RADAR?puerto_radar:puerto_vel; }
static void out(int p,unsigned char v){ if(p==CRUCERO) puerto_crucero=v; }
static void disable(void){} static void enable(void){}
#define main main_original
#define while(x) for(int _k=0;_k<1;_k++)
#include "crucero.c"
#undef while
#undef main
static void paso(void){ main_original(); }
static void andar(double kmh, double segundos){ /* simula tics y vueltas a velocidad constante */
    double t_vuelta = 2.0/(kmh/3.6); long tv = (long)(t_vuelta*20000+0.5); long total=(long)(segundos*20000);
    for(long i=1;i<=total;i++){ tiempo(); if(i%tv==0) vuelta(); }
}
int main(void){
    puerto_radar=0; paso(); assert(puerto_crucero==0);
    puerto_vel=100; seteoVel(); assert(activo&&velObjetivo==100);
    andar(80,1); assert(velocidad>=79&&velocidad<=81);
    paso(); assert(puerto_crucero==(ACTIVAR|ACELERAR));       /* 80 < 100: acelera */
    andar(110,1); paso(); assert(puerto_crucero==ACTIVAR);   /* 110 > 100: frena */
    puerto_radar=(15<<1)|1; andar(60,1); paso();              /* auto a 15 m: objetivo 50 */
    assert(puerto_crucero==ACTIVAR);
    andar(40,1); paso(); assert(puerto_crucero==(ACTIVAR|ACELERAR));
    puerto_radar=(2<<1)|1; paso(); assert(puerto_crucero==ALARMA && !activo); /* < 3 m */
    puerto_vel=90; seteoVel(); assert(!activo && velObjetivo==100);           /* ignorado */
    puerto_radar=(20<<1)|1; paso(); assert(puerto_crucero==ALARMA);           /* sigue < 30 */
    puerto_radar=(40<<1)|1; paso(); assert(puerto_crucero==0 && !alarma);
    puerto_vel=90; seteoVel(); paso(); assert(activo && (puerto_crucero&ACTIVAR));
    puerto_vel=0; seteoVel(); paso(); assert(!activo && puerto_crucero==0);
    for(long i=0;i<200000;i++) tiempo(); assert(velocidad==0 && tics==K_VEL); /* detenido */
    puts("crucero: todas las pruebas OK"); return 0;
}
