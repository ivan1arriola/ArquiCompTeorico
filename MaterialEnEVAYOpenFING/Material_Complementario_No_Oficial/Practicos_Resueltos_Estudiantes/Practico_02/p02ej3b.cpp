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

short toDESP(short num) {
    short S = (num & 0x8000) >> 15;
    
    short res = num;

    if (S == 1) {
        res = -(~num + 1);
    }

    return res + 128; 
}

int main() {
    short num = 0xFFFD;
    cout << "-3 en Comp. a 2: " << endl;
    printBinary(&num, sizeof(num));
    short num2 = toDESP(num);
    cout << "-3 en Desplazamiento (D = 128): " << endl;
    printBinary(&num2, sizeof(num2));
}