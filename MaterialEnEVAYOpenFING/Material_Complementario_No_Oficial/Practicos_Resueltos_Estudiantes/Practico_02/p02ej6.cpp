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

int sumaConFormato(short num1, short num2) {
    int sum = num1 + num2;
    short ssum = num1 + num2;
    int Z = 0, C = 0, V = 0;

    if (ssum == 0)
        Z = 1;
    
    if (((num1 * num2 > 0) && (ssum < 0)) || ((num1 < 0) && (num2 < 0) && (ssum > 0)))
        V = 1;
    
    if (((sum >> 16) == 1))
        C = 1;
    
    return (ssum << 3) | (C << 2) | (V << 1) | Z;
}

int main() {
    short num1 = 25;
    short num2 = 114;
    int sum = sumaConFormato(num1, num2);
    printBinary(&sum, sizeof(sum));
}