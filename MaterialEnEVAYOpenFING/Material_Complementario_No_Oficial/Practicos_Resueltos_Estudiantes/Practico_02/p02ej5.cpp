#include <iostream>
#include <bitset>

using namespace std;

void printBinary(void *num, size_t size) {
    unsigned char *bytePtr = (unsigned char*)num;
    for (size_t i = size; i > 0; --i) {
        unsigned char byte = bytePtr[i - 1];
        for (int j = 7; j >= 0; --j) {
            putchar((byte & (1 << j)) ? '1' : '0');
        }
    }
    putchar('\n');
}

int paridadPalabra(int palabra) {    
    int res = (palabra & 1);

    palabra >>= 1;

    for (int i = 0; i < 31; i+= 1) {
        if (res == (palabra & 1))
            res = 0;
        else
            res = 1;
        palabra >>= 1;
    }

    return res;
}

int main() {
    int palabra = 0b111;
    int P = paridadPalabra(palabra);
    cout << "El bit de paridad (para paridad par) vale: " << P << endl;
    cout << "El bit de paridad (para paridad impar) vale: " << !P << endl;
}