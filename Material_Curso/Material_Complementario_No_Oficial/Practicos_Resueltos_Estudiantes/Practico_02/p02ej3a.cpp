#include <iostream>
#include <bitset>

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

short toVAYS(short num) {
    short S = (num & 0x8000) >> 15;
    short VA = (num & 0x7FFF);

    if (S == 1) {
        VA = ~VA;
    }

    return (S << 15 | VA);
}

int main() {
    short num = 0xFFFC;
    printBinary(&num, sizeof(num));
    short num2 = toVAYS(num);
    printBinary(&num2, sizeof(num2));
}