"""Genera les icones PNG de la PWA sense dependències (només la biblioteca estàndard).

Ús:  python tools/make_icons.py
El dibuix (xarxa, pilota, pala) cap dins la "zona segura" del 80% central,
així la mateixa icona serveix com a 'any' i com a 'maskable'.
"""
import struct
import zlib
from pathlib import Path

# Rectangles blancs sobre fons negre, en una graella de 512x512: (x, y, amplada, alçada)
SHAPES = [(120 + i * 48, 146, 30, 10) for i in range(6)]  # xarxa discontínua
SHAPES += [
    (296, 226, 40, 40),    # pilota
    (166, 340, 180, 30),   # pala
]


def render(size, zoom=1.0):
    # zoom < 1 encongeix el dibuix cap al centre (per a la zona segura de les icones adaptatives d'Android)
    k = size / 512 * zoom
    off = 256 - 256 / zoom
    rows = []
    for y in range(size):
        row = bytearray(b"\x00")  # filtre PNG "none"
        for x in range(size):
            gx, gy = x / k + off, y / k + off
            on = any(sx <= gx < sx + sw and sy <= gy < sy + sh for sx, sy, sw, sh in SHAPES)
            row += b"\xff\xff\xff" if on else b"\x00\x00\x00"
        rows.append(bytes(row))
    return b"".join(rows)


def png(size, zoom=1.0):
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))
    ihdr = struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)  # RGB 8 bits
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(render(size, zoom), 9)) + chunk(b"IEND", b""))


# Android: icona clàssica de 48dp i primer pla adaptatiu de 108dp per densitat
ANDROID = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}

if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    out = root / "icons"
    out.mkdir(exist_ok=True)
    for s in (192, 512):
        (out / f"icon-{s}.png").write_bytes(png(s))
        print("ok", out / f"icon-{s}.png")

    res = root / "android" / "app" / "src" / "main" / "res"
    if res.exists():
        for name, d in ANDROID.items():
            folder = res / f"mipmap-{name}"
            legacy = png(round(48 * d))
            (folder / "ic_launcher.png").write_bytes(legacy)
            (folder / "ic_launcher_round.png").write_bytes(legacy)
            # el dibuix ha de cabre al cercle segur de 66dp dels 108dp
            (folder / "ic_launcher_foreground.png").write_bytes(png(round(108 * d), zoom=0.82))
        print("ok", res, "(icones Android)")
