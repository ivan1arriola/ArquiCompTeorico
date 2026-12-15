"""Prueba de modelo de estados, no emulación del 8086."""

def main():
    count = 0
    led = 0
    changes = []
    for tick in range(1, 361):
        count += 1
        if count == 18:
            count = 0
            led ^= 1
            changes.append(tick)
        assert count == tick % 18
        assert led == (tick // 18) % 2
    assert changes == list(range(18, 361, 18))
    for n in range(256):
        assert 4*n+3 <= 1023
    print("360 ticks, 20 conmutaciones; 256 vectores dentro de la IVT")

if __name__ == "__main__":
    main()
