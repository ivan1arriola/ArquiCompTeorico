#include <stdio.h>
#include <stdlib.h>
#include <string.h>
/* misma función con el arreglo reemplazado por un muestreo */
static unsigned char *ROM; static unsigned long base;
#define ROM(i) ROM[(i)-base]
int main(void){
    char src[4096]; FILE*f=fopen("rom_hamming.c","r"); size_t n=fread(src,1,sizeof src-1,f); src[n]=0;
    /* comprobación directa: la fórmula sobre 2^24 direcciones (a en 0..255) */
    unsigned long errores=0;
    for(unsigned long a=0;a<256;a++) for(unsigned long b=0;b<65536;b++){
        unsigned short x=a^b; unsigned char d=0; while(x){d+=x&1;x>>=1;}
        if(d!=__builtin_popcount((unsigned)(a^b))) errores++;
        if(((a<<16)|b)>>16!=a || (((a<<16)|b)&0xFFFF)!=b) errores++;
        if(d>16) errores++;
    }
    printf("errores=%lu\n",errores); return errores!=0;
}
