"""
Gera ícones PNG para a PWA usando apenas a biblioteca padrão do Python.
Execute: python generate_icons.py
"""
import struct, zlib, math

def make_png(size):
    # Fundo verde #1a6b3a, píula branca centralizada
    bg = (26, 107, 58)
    fg = (255, 255, 255)

    rows = []
    cx, cy = size // 2, size // 2
    r_outer = int(size * 0.32)
    r_inner = int(size * 0.16)
    pill_w = int(size * 0.42)
    pill_h = int(size * 0.18)
    cross = int(size * 0.08)

    for y in range(size):
        row = bytearray()
        for x in range(size):
            # Círculo de fundo com cantos arredondados (máscara circular)
            dx, dy = x - cx, y - cy
            dist = math.sqrt(dx*dx + dy*dy)
            if dist > cx * 0.92:
                row += bytes([0, 0, 0, 0])  # transparente fora do círculo
                continue

            # Desenha cruz de farmácia
            in_h = abs(dy) < cross and abs(dx) < pill_w * 0.5
            in_v = abs(dx) < cross and abs(dy) < pill_h * 1.2
            if in_h or in_v:
                row += bytes([*fg, 255])
            else:
                row += bytes([*bg, 255])
        rows.append(b'\x00' + bytes(row))

    raw = b''.join(rows)
    compressed = zlib.compress(raw)

    def chunk(tag, data):
        c = struct.pack('>I', len(data)) + tag + data
        return c + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)

    ihdr = struct.pack('>IIBBBBB', size, size, 8, 6, 0, 0, 0)
    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', ihdr)
    png += chunk(b'IDAT', compressed)
    png += chunk(b'IEND', b'')
    return png

for size, name in [(192, 'icon-192.png'), (512, 'icon-512.png'), (180, 'apple-touch-icon.png')]:
    dest = f'public/icons/{name}' if size != 180 else f'public/{name}'
    with open(dest, 'wb') as f:
        f.write(make_png(size))
    print(f'Gerado: {dest}')
