/* Ejemplo propio de máscaras. Ejecutar: cc -std=c11 -Wall -Wextra -Werror mascaras.c -o mascaras && ./mascaras */
#include <stdint.h>
#include <assert.h>
int main(void) {
    const uint16_t mask = 0x01FCu;
    for (uint32_t x=0; x<=UINT16_MAX; ++x) {
        uint16_t value=(uint16_t)x;
        assert(((value & mask)>>2) == ((value>>2)&0x7Fu));
        for (uint16_t field=0; field<128; ++field) {
            uint16_t result=(uint16_t)((value & (uint16_t)~mask) | (field<<2));
            assert((result & (uint16_t)~mask)==(value & (uint16_t)~mask));
            assert(((result & mask)>>2)==field);
        }
    }
    assert(((0xA5B4u & mask)>>2)==109);
    assert(((0xA5B4u & ~mask) | (0x12u<<2))==0xA448u);
    return 0;
}
