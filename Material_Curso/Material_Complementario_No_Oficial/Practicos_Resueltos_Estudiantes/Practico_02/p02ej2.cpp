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

bool isValidSum(unsigned char num) {
    return (num >= 0x00 && num <= 0x99);
}

short sumaBCD(char num1, char num2) {
    if (!isValidSum(num1) || !isValidSum(num2)) {
        cerr << "Error: Los números deben estar en el rango 00 a 99 en formato BCD empaquetado." << endl;
        return 0x00;
    }

    unsigned char primerNum1 = (num1 & 0xF0) >> 4;
    unsigned char segundoNum1 = (num1 & 0x0F);
    unsigned char primerNum2 = (num2 & 0xF0) >> 4;
    unsigned char segundoNum2 = (num2 & 0x0F);

    unsigned char mayorPeso = primerNum1 + primerNum2;
    unsigned char menorPeso = segundoNum1 + segundoNum2;

    if (menorPeso > 9) {
        menorPeso += 6;
        mayorPeso += 1;
    }

    if (mayorPeso > 9) {
        mayorPeso += 6;
    }

    return (mayorPeso << 4) | menorPeso;
}

int main() {
    unsigned char a = 0x25; // Representa 25 en BCD empaquetado
    unsigned char b = 0x94; // Representa 94 en BCD empaquetado
    short res = sumaBCD(a, b);
    
    cout << "Resultado en BCD empaquetado: 0x" << std::hex << static_cast<int>(res) << endl;
    printBinary(&res, sizeof(res));
    
    return 0;
}