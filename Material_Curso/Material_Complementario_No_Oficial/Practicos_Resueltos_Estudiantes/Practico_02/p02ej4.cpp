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

int extraerBits(int palabra, int bitAlto, int bitBajo) {
    if ((32 > bitAlto - bitBajo) && (bitBajo <= bitAlto) && (bitBajo >= 0) && (bitAlto >= 0) && (bitBajo <= 31) && (bitAlto <= 31)) { 
        int msk = ((1 << (bitAlto - bitBajo + 1)) - 1);

        palabra = palabra >> bitBajo;

        return (palabra & msk);
    }
    cerr << "Error: Los rangos introducidos no son validos." << endl;
    return 0x00;
}

int main() {
    int palabra = 0b00000000000000000000000111001101;
    int bitBajo = 2;
    int bitAlto = 6;
    printBinary(&palabra, sizeof(palabra));

    int tira = extraerBits(palabra, bitAlto, bitBajo);
    printBinary(&tira, sizeof(tira));
}