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

int main() {
    char a = -3;
char b = 0x80;
short res = a + b;

    printBinary(&a, sizeof(a));
    printBinary(&b, sizeof(b));
    printBinary(&res, sizeof(res));
}